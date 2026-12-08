# Guia de implantação e encerramento — AWS CloudShell

Este roteiro descreve como reproduzir o **Assistente de Auditoria Regulatória** no AWS Academy Learner Lab. A implantação original foi encerrada em **08/12/2026**; portanto, a execução deste guia cria uma nova infraestrutura e requer uma nova chave Gemini. A chave utilizada na implantação acadêmica anterior foi revogada.

Leia também o [`README.md`](README.md), que apresenta o objetivo, a arquitetura, os componentes e as limitações.

A metodologia de estimativa por consulta (Gemini + AWS), com premissas e tarifas de referência, está em [`CUSTOS.md`](CUSTOS.md). A projeção não representa uma fatura real e deve ser recalculada se os modelos, região ou volume de uso forem alterados.

## 1. Pré-requisitos

- AWS Academy Learner Lab ativo (`Start Lab`) e acesso ao AWS Console;
- CloudShell aberto na região **US East (N. Virginia), `us-east-1`**;
- Git, AWS CLI, Python 3 e Terraform (o Terraform pode ser instalado no passo 2, se necessário);
- nova chave da API Gemini criada no [Google AI Studio](https://aistudio.google.com/app/apikey);
- autorização para utilizar os serviços permitidos pelo laboratório.

Não compartilhe a chave Gemini, credenciais temporárias AWS, arquivos de estado Terraform ou conteúdo de logs internos.

## 2. Preparar o CloudShell

### 2.1 Verificar ferramentas e credenciais

```bash
aws --version
python3 --version
git --version
terraform version
aws sts get-caller-identity
```

Se `terraform` não estiver instalado, o exemplo abaixo instala a versão 1.16.4 no diretório pessoal. Selecione a arquitetura correspondente à máquina do CloudShell:

```bash
TFV=1.16.4
case "$(uname -m)" in
  x86_64)  ARCH=amd64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Arquitetura não suportada: $(uname -m)"; exit 1 ;;
esac

mkdir -p "$HOME/bin"
curl -fsSL -o /tmp/terraform.zip \
  "https://releases.hashicorp.com/terraform/${TFV}/terraform_${TFV}_linux_${ARCH}.zip"
unzip -oq /tmp/terraform.zip -d "$HOME/bin"
export PATH="$HOME/bin:$PATH"
terraform version
```

### 2.2 Configurar diretórios temporários do Terraform

O provider AWS pode ocupar bastante espaço. No CloudShell, mantenha os dados dos providers em `/tmp` para evitar consumir o limite do diretório pessoal. O conteúdo de `/tmp` pode desaparecer ao reiniciar a sessão; nesse caso, execute `terraform init` novamente.

```bash
export TF_DATA_DIR=/tmp/projeto-rag-auditoria-tfdata
export TF_PLUGIN_CACHE_DIR=/tmp/tfcache
mkdir -p "$TF_DATA_DIR" "$TF_PLUGIN_CACHE_DIR"
export AWS_DEFAULT_REGION=us-east-1
export AWS_PAGER=""
```

### 2.3 Conferir o perfil do laboratório

```bash
aws sts get-caller-identity
aws iam get-role --role-name LabRole --query 'Role.Arn' --output text
```

A role `LabRole` deve existir no ambiente. O Terraform a consulta como data source; o projeto não cria nem remove essa role.

## 3. Obter o código e executar os testes offline

Clone o fork do projeto:

```bash
cd "$HOME"
git clone https://github.com/Antunes078/rag-lab-auditoria-regulatoria.git
cd rag-lab-auditoria-regulatoria
```

Se o repositório já estiver no CloudShell:

```bash
cd "$HOME/rag-lab-auditoria-regulatoria"
git pull --ff-only origin main
```

Execute a suíte offline antes de criar recursos:

```bash
python3 tests/test_offline.py
```

Os testes simulam S3, DynamoDB e Gemini. Eles não fazem deploy nem consomem a chave Gemini.

## 4. Criar o bucket S3 pela AWS CLI

O bucket é uma fonte de dados no Terraform (`data.aws_s3_bucket.docs`), e não um recurso `resource`. No ambiente AWS Academy utilizado, a criação do bucket via Terraform foi bloqueada pela política do laboratório. Por isso, o bucket precisa ser criado separadamente pela AWS CLI.

```bash
ACCOUNT=$(aws sts get-caller-identity --query Account --output text)
BUCKET="rag-lab-docs-${ACCOUNT}"
echo "Bucket do projeto: ${BUCKET}"

aws s3api create-bucket --bucket "$BUCKET"
```

O comando acima pressupõe a região `us-east-1`, na qual não é necessário informar `LocationConstraint`. Se o bucket já existir, não o reutilize automaticamente: primeiro confirme que pertence à sua conta e que seu conteúdo pode ser utilizado. Não apague objetos de outros trabalhos.

O Terraform configura o bloqueio de acesso público do bucket por meio de `aws_s3_bucket_public_access_block.docs`.

## 5. Configurar a chave Gemini sem gravá-la em arquivo

O projeto utiliza a variável Terraform `gemini_api_key`, marcada como `sensitive`. Para não colocar o valor diretamente no histórico do terminal, leia a chave de forma silenciosa:

```bash
read -r -s -p "Cole a nova chave Gemini: " TF_VAR_gemini_api_key
export TF_VAR_gemini_api_key
printf '\nChave carregada na variável de ambiente.\n'
```

Não execute `echo "$TF_VAR_gemini_api_key"`, não salve o valor em `.tfvars`, `.env`, scripts ou no repositório.

> **Importante:** `sensitive = true` mascara o valor em determinadas saídas do Terraform, mas não impede que ele seja armazenado no `terraform.tfstate` e na configuração de ambiente da Lambda. Trate o state e os dados da função como informações secretas. Não os publique.

## 6. Validar e implantar a infraestrutura

```bash
terraform fmt -check -recursive
terraform init
terraform validate
terraform plan -out=/tmp/projeto-rag.tfplan
terraform show -no-color /tmp/projeto-rag.tfplan
```

Revise o plano antes de aplicar. Na configuração final deste projeto, são esperados **11 recursos gerenciados pelo Terraform**, sem endpoint `/agent` e sem recursos exclusivos de agente.

Se o plano estiver coerente com o ambiente e com o objetivo da execução, aplique:

```bash
terraform apply /tmp/projeto-rag.tfplan
```

Ao terminar, consulte os outputs:

```bash
terraform output
API_URL=$(terraform output -raw api_url)
BUCKET=$(terraform output -raw bucket)
INGEST_FUNCTION=$(terraform output -raw ingest_function)
LOG_TABLE=$(terraform output -raw log_table)
```

Não publique os arquivos `terraform.tfstate`, `terraform.tfstate.backup`, planos binários ou o valor da variável de ambiente.

## 7. Carregar os documentos e gerar o índice

Somente os dois documentos de `docs-conhecimento/` compõem a base do caso. Não envie o plano de testes, evidências ou documentos de exemplo para o prefixo de ingestão.

```bash
aws s3 cp docs-conhecimento/ "s3://${BUCKET}/docs/" \
  --recursive --exclude "*" --include "*.md"

aws s3 ls "s3://${BUCKET}/docs/"
```

Execute a Lambda de ingestão:

```bash
aws lambda invoke \
  --function-name "$INGEST_FUNCTION" \
  --cli-binary-format raw-in-base64-out \
  --payload '{}' \
  /tmp/resultado-ingestao.json

cat /tmp/resultado-ingestao.json
```

A resposta deve indicar `"ok": true` e informar a quantidade de chunks gerados. A quantidade pode variar de acordo com a versão dos documentos e a segmentação.

Confirme a criação do índice:

```bash
aws s3api list-objects-v2 \
  --bucket "$BUCKET" \
  --prefix index.json \
  --max-keys 1
```

## 8. Consultar a API

A rota da solução é `POST /ask`. Exemplo de consulta:

```bash
curl -sS -X POST "$API_URL" \
  -H 'Content-Type: application/json' \
  -d '{"question":"Quais controles mínimos de segurança cibernética são previstos no art. 3º da Resolução CMN nº 4.893/2021?"}'
```

Exemplos adicionais de perguntas alinhadas ao corpus:

```bash
curl -sS -X POST "$API_URL" \
  -H 'Content-Type: application/json' \
  -d '{"question":"Quais são as bases legais para o tratamento de dados pessoais previstas no art. 7º da LGPD?"}'

curl -sS -X POST "$API_URL" \
  -H 'Content-Type: application/json' \
  -d '{"question":"Quais hipóteses permitem o tratamento de dados pessoais sensíveis conforme o art. 11 da LGPD?"}'
```

A resposta inclui texto gerado, referências dos trechos recuperados, uso de tokens e identificador da requisição. O conteúdo pode variar entre chamadas. Confira as fontes normativas originais antes de utilizar a resposta em um trabalho de auditoria.

A API foi configurada sem autenticação (`authorization_type = NONE`). Enquanto estiver implantada, a rota será publicamente acessível. Essa configuração é exclusiva do protótipo acadêmico. Não exponha informações reais ou confidenciais.

## 9. Consultar os registros e logs

```bash
aws dynamodb scan --table-name "$LOG_TABLE"

aws logs describe-log-groups \
  --log-group-name-prefix "/aws/lambda/rag-lab-"
```

Os grupos de logs são configurados com retenção de 7 dias no projeto. Esse valor é uma configuração operacional da demonstração, não um prazo regulatório geral.

## 10. Coletar evidências

Organize as evidências fora do repositório e revise-as antes de compartilhar. Sugestões:

- saída de `terraform init`, `terraform validate` e `terraform plan`;
- resumo do `terraform apply`;
- outputs não sensíveis da infraestrutura;
- estado dos recursos Lambda;
- resultado da ingestão e metadados do `index.json`;
- exemplos de consulta com as fontes recuperadas;
- registros de testes offline e de aceitação;
- plano e resultado do encerramento.

Nunca inclua chaves, tokens, variáveis de ambiente sensíveis, `terraform.tfstate`, arquivos de plano binário ou informações reais de clientes/colaboradores.

## 11. Encerrar a infraestrutura

Após concluir e baixar as evidências, remova os recursos. Esta etapa é destrutiva.

### 11.1 Destruir os recursos Terraform

```bash
terraform plan -destroy -out=/tmp/projeto-rag-destroy.tfplan
terraform show -no-color /tmp/projeto-rag-destroy.tfplan
```

Revise a lista. Na implantação acadêmica de referência, o plano continha 11 recursos a destruir. Se a lista não corresponder aos recursos do projeto, não prossiga até entender a diferença.

```bash
terraform apply /tmp/projeto-rag-destroy.tfplan
```

O Terraform não remove o bucket, pois ele é referenciado como data source.

### 11.2 Remover o bucket e seus objetos

Confirme que o bucket é exclusivo deste projeto e que todas as evidências/documentos que precisam ser preservados já foram baixados. Em seguida:

```bash
aws s3 rb "s3://${BUCKET}" --force
```

Se a variável `BUCKET` não estiver definida em uma nova sessão, recalcule o identificador da conta e o nome do bucket antes de excluir. Não execute o comando contra um bucket que não tenha sido confirmado como pertencente a este projeto.

### 11.3 Revogar a chave Gemini

No Google AI Studio, localize a chave criada para este laboratório e exclua somente essa chave. Não exclua o projeto Google Cloud inteiro por causa desta atividade.

### 11.4 Verificar o encerramento

Confirme que os componentes do projeto deixaram de existir:

```bash
aws lambda get-function --function-name rag-lab-ask
aws lambda get-function --function-name rag-lab-ingest
aws dynamodb describe-table --table-name rag-lab-log
aws apigatewayv2 get-apis
aws logs describe-log-groups --log-group-name-prefix "/aws/lambda/rag-lab-"
aws s3api head-bucket --bucket "$BUCKET"
```

Após o encerramento, é esperado que os recursos específicos retornem `NotFound`/`ResourceNotFound` ou que a listagem não apresente os recursos. A consulta a `head-bucket` deve indicar que o bucket não existe mais (por exemplo, HTTP 404), desde que a identidade tenha permissão para consultar o serviço.

Não remova a role `LabRole`: ela é fornecida pelo AWS Academy e não pertence ao projeto.

Por fim, limpe a chave da sessão:

```bash
unset TF_VAR_gemini_api_key
```

## 12. Retomar após reiniciar o CloudShell

O diretório pessoal do CloudShell normalmente persiste entre sessões, mas `/tmp` e variáveis de ambiente podem ser perdidos. Se a implantação ainda estiver ativa e o state local estiver preservado:

```bash
cd "$HOME/rag-lab-auditoria-regulatoria"
export PATH="$HOME/bin:$PATH"
export TF_DATA_DIR=/tmp/projeto-rag-auditoria-tfdata
export TF_PLUGIN_CACHE_DIR=/tmp/tfcache
mkdir -p "$TF_DATA_DIR" "$TF_PLUGIN_CACHE_DIR"
export AWS_DEFAULT_REGION=us-east-1
export AWS_PAGER=""
terraform init
```

Se o Terraform solicitar `gemini_api_key`, obtenha uma chave válida nova e carregue-a com o procedimento da seção 5. Não recupere nem publique um segredo antigo.

**Se o `terraform.tfstate` tiver sido perdido, não execute `terraform apply` nem `terraform destroy` às cegas.** Primeiro identifique os recursos remanescentes no AWS Console/CLI e recupere ou reconstrua o estado de forma controlada. Um novo `terraform init` não recupera o state.

## 13. Problemas comuns

| Sintoma | Verificação / ação |
|---|---|
| `terraform: command not found` | Verifique `PATH` e a instalação descrita na seção 2.1. |
| `terraform init` sem espaço | Configure `TF_DATA_DIR` e `TF_PLUGIN_CACHE_DIR` em `/tmp` e rode `terraform init` novamente. |
| Provider não encontrado após nova sessão | Recrie os diretórios temporários e execute `terraform init`. |
| `AccessDenied` com `explicit deny` | Verifique o estado do Learner Lab e abra uma sessão CloudShell nova. Uma negação explícita IAM não é corrigida por `Allow` no bucket. Se persistir, acione o suporte do laboratório. |
| Bucket já existe | Confirme a titularidade e o conteúdo antes de reutilizar; não exclua dados de outro projeto. |
| `terraform plan` solicita `gemini_api_key` | Carregue `TF_VAR_gemini_api_key` conforme a seção 5. |
| API retorna HTTP 409 | O índice `index.json` ainda não foi gerado; execute a Lambda de ingestão e confira o resultado. |
| API retorna HTTP 503 | O Gemini pode ter sinalizado limite de cota (HTTP 429); confira os logs e os limites da API. |
| API retorna HTTP 502 | Verifique erros do Gemini e se os nomes dos modelos configurados estão disponíveis para a chave. |

## 14. Segurança

- Use somente documentos públicos ou autorizados para a demonstração.
- Não envie dados pessoais, dados de clientes, credenciais, achados internos ou documentos confidenciais.
- A rota `/ask` não possui autenticação na arquitetura acadêmica.
- Trate `terraform.tfstate`, planos binários e variáveis de ambiente como material sensível.
- Não publique credenciais, chaves Gemini, tokens temporários AWS ou outputs sensíveis no GitHub.
- Ao encerrar o laboratório, destrua os recursos Terraform, remova o bucket e revogue a chave Gemini.

## Estimativa de custos

A metodologia e o exemplo numérico de custo por consulta estão documentados em [`CUSTOS.md`](CUSTOS.md). A estimativa é baseada em tarifas públicas e premissas de consumo; ela não representa uma fatura real do AWS Academy ou do Google AI Studio.
