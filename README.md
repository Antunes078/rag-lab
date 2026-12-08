# Assistente de Auditoria Regulatória — RAG com AWS e Gemini

Projeto acadêmico do MBA FIAP — Cloud & Cognitive Environments. A solução implementa um fluxo de Retrieval-Augmented Generation (RAG) para apoiar atividades de Auditoria Interna, Riscos, Compliance e Segurança da Informação, com base em documentos normativos selecionados.

> **Status do ambiente:** a implantação acadêmica foi encerrada em 08/12/2026, após a coleta das evidências. Os recursos AWS gerenciados pelo Terraform, o bucket S3 e a chave Gemini utilizada no laboratório foram removidos/revogados. O repositório contém o código e as instruções para uma nova implantação, que exige uma nova chave Gemini e um novo ambiente AWS Academy ativo.

## 1. Objetivo e escopo

O protótipo permite consultar uma base documental e obter respostas contextualizadas, acompanhadas das referências dos trechos recuperados. O escopo funcional desta versão está limitado a:

- **Resolução CMN nº 4.893/2021**, considerando o texto compilado utilizado no projeto e as alterações identificadas, inclusive a Resolução CMN nº 5.274/2025;
- **Lei nº 13.709/2018 (LGPD)**, conforme o documento de referência disponibilizado na pasta `docs-conhecimento/`.

O sistema é uma ferramenta de apoio à pesquisa e à auditoria. Não substitui análise jurídica, não determina automaticamente a aplicabilidade de uma norma e não declara conformidade ou desconformidade de uma instituição. Uma conclusão de auditoria depende do contexto, dos controles efetivamente implementados e de evidências verificáveis.

Não foram incluídos na base do caso documentos internos, dados reais de clientes, colaboradores ou achados de auditoria. A pasta `docs-conhecimento/` contém os dois documentos destinados à ingestão. Os diretórios de exemplo herdados do repositório-base não fazem parte do corpus deste caso.

## 2. Arquitetura

```text
Usuário / cliente HTTP
        |
        | POST /ask { "question": "..." }
        v
Amazon API Gateway HTTP API
        |
        v
AWS Lambda — rag-lab-ask (Python 3.12)
        |                         \
        | lê índice S3              \ grava registro
        v                            v
Amazon S3: index.json          Amazon DynamoDB
        |
        | trechos recuperados
        v
Google Gemini
  - embeddings da consulta
  - geração da resposta
        |
        v
Resposta com fontes + uso de tokens
```

A ingestão é executada separadamente pela função `rag-lab-ingest`:

```text
S3: docs/*.md, *.txt (e *.pdf, se utilizado)
        |
        v
Lambda — rag-lab-ingest
        |
        +--> segmentação do conteúdo
        +--> Gemini Embeddings
        |
        v
S3: index.json
```

### Componentes e responsabilidades

| Componente | Responsabilidade |
|---|---|
| Amazon API Gateway HTTP API | Expõe a rota `POST /ask`. |
| AWS Lambda `rag-lab-ask` | Recupera os trechos mais próximos, chama o modelo generativo e registra a consulta. |
| AWS Lambda `rag-lab-ingest` | Lê os documentos no prefixo `docs/`, segmenta o conteúdo, gera embeddings e grava `index.json`. |
| Amazon S3 | Armazena os documentos e o índice vetorial. O bucket é criado pela AWS CLI; o Terraform o consulta como fonte de dados. |
| Amazon DynamoDB | Registra identificador, horário, pergunta, fontes, tokens, latência e status da consulta. |
| Amazon CloudWatch Logs | Armazena os logs das funções Lambda. A retenção configurada no laboratório foi de 7 dias. |
| Google Gemini | Gera embeddings e respostas com base no contexto recuperado. |
| Terraform | Provisiona e remove os recursos AWS gerenciados pelo projeto. |

### Parâmetros usados na implantação acadêmica

| Parâmetro | Valor utilizado |
|---|---|
| Região AWS | `us-east-1` (N. Virginia) |
| Runtime Lambda | Python 3.12 |
| Modelo generativo | `gemini-3.5-flash-lite` |
| Modelo de embeddings | `gemini-embedding-001` |
| Dimensão dos embeddings | 768 |
| `TOP_K` | 4 trechos |
| `MAX_OUTPUT_TOKEN` | 1.024 tokens |
| Memória das Lambdas | 512 MB |
| Timeout da Lambda de consulta | 30 segundos |
| Timeout da Lambda de ingestão | 120 segundos |
| Retenção dos grupos de logs | 7 dias |
| Limite configurado na HTTP API | 2 requisições/segundo; burst de 5 |

Os modelos são configuráveis em `variables.tf`. A disponibilidade e os nomes dos modelos devem ser conferidos no Google AI Studio antes de uma nova implantação.

## 3. Comportamento do assistente e limites

O prompt de sistema em `lambda/ask.py` orienta o modelo a:

- responder em português do Brasil, de forma objetiva e técnica;
- utilizar exclusivamente os trechos recuperados;
- citar as referências de origem fornecidas pelo mecanismo de recuperação;
- preservar referências a artigos, parágrafos, incisos e alíneas quando disponíveis;
- diferenciar **obrigação normativa** de **possível procedimento de auditoria**;
- não inventar requisitos, prazos, exceções ou interpretações;
- não declarar conformidade/desconformidade sem contexto e evidências;
- informar quando a base não contiver informação suficiente.

O prompt reduz riscos de respostas inadequadas, mas não constitui garantia de exatidão, segurança ou aderência jurídica. As respostas devem ser revisadas por profissionais responsáveis.

## 4. Estrutura do repositório

```text
.
├── docs-conhecimento/
│   ├── 01_resolucao_cmn_4893_seguranca_cibernetica.md
│   └── 02_lgpd_lei_13709_protecao_dados.md
├── lambda/
│   ├── ask.py
│   ├── common.py
│   ├── ingest.py
│   └── agent.py              # código herdado; não é provisionado nesta arquitetura
├── tests/
│   └── test_offline.py
├── main.tf
├── variables.tf
├── outputs.tf
├── .terraform.lock.hcl
├── .gitignore
├── README.md
├── CLOUDSHELL.md
└── CUSTOS.md
```

O arquivo `lambda/agent.py` pode permanecer no repositório por herança do projeto-base, mas os recursos Terraform desta solução não provisionam endpoint `/agent` nem função Lambda de agente. A interface publicada é `POST /ask`.

## 5. Recursos Terraform

O Terraform gerencia **11 recursos**:

1. `aws_s3_bucket_public_access_block.docs`;
2. `aws_dynamodb_table.log`;
3. `aws_cloudwatch_log_group.ingest`;
4. `aws_cloudwatch_log_group.ask`;
5. `aws_lambda_function.ingest`;
6. `aws_lambda_function.ask`;
7. `aws_apigatewayv2_api.http`;
8. `aws_apigatewayv2_integration.ask`;
9. `aws_apigatewayv2_route.ask`;
10. `aws_apigatewayv2_stage.default`;
11. `aws_lambda_permission.api`.

O bucket S3 não é um recurso `resource` do Terraform: ele é criado pela AWS CLI e referenciado por `data.aws_s3_bucket.docs`. Essa adaptação foi necessária devido às restrições de política do ambiente AWS Academy. Consequentemente, `terraform destroy` não remove o bucket; a exclusão é uma etapa separada.

A role `LabRole` também é referenciada como data source, não criada pelo projeto.

## 6. Testes

A suíte `tests/test_offline.py` utiliza apenas a biblioteca padrão do Python e substitui S3, DynamoDB e chamadas ao Gemini por implementações simuladas. Não exige credenciais AWS, chave Gemini, internet ou execução de serviços em nuvem.

Na raiz do repositório, execute:

```bash
python3 tests/test_offline.py
```

A suíte contém testes de segmentação semântica, preservação de conteúdo normativo, ingestão, geração do índice, consulta, tratamento de erros e registro da consulta. Os testes offline não substituem os testes funcionais executados após a implantação real.

## 7. Implantação

As instruções completas, passo a passo, estão em [`CLOUDSHELL.md`](CLOUDSHELL.md). Em linhas gerais:

1. iniciar o AWS Academy Learner Lab e abrir o CloudShell em `us-east-1`;
2. clonar este repositório;
3. executar os testes offline;
4. criar o bucket S3 pela AWS CLI;
5. informar uma chave Gemini nova por variável de ambiente;
6. executar `terraform init`, `terraform validate`, `terraform plan` e `terraform apply`;
7. carregar os documentos de `docs-conhecimento/` no prefixo `docs/` do bucket;
8. invocar a Lambda de ingestão;
9. testar `POST /ask` e verificar o registro no DynamoDB.

## 8. Estimativa de custo por consulta

A estimativa detalhada, com tarifas, premissas, fórmulas, cenários mensais e fontes oficiais, está em [`CUSTOS.md`](CUSTOS.md).

Como referência, adotando a tarifa paga padrão do Gemini e hipóteses explícitas de consumo — 3.000 tokens de entrada e 500 de saída na geração, 100 tokens para embedding da pergunta e uma execução Lambda de 512 MB por 3 segundos — o custo variável estimado é de aproximadamente **US$ 0,00219270 por consulta** (cerca de **US$ 2,19270 a cada 1.000 consultas**). Desse total, aproximadamente US$ 0,00216500 são referentes ao Gemini e US$ 0,00002770 à infraestrutura AWS considerada.

O valor é uma estimativa bruta de referência, antes de franquias gratuitas e créditos, e não uma cobrança medida. O custo efetivo varia conforme tokens reais de entrada/saída, duração da Lambda, tamanho do item gravado no DynamoDB, volume de logs, armazenamento, região, camada gratuita e créditos AWS Academy. As premissas devem ser substituídas por métricas reais quando disponíveis.

## 9. Limitações e riscos conhecidos

- **Autenticação da API:** a rota foi implantada com `authorization_type = NONE`, sem authorizer ou API key. O endpoint é acessível publicamente enquanto existir. Essa configuração foi uma limitação do protótipo acadêmico; não deve ser replicada em produção sem controles adicionais.
- **Dados enviados ao provedor externo:** a pergunta e os trechos recuperados são enviados à API do Gemini. Não utilizar dados pessoais reais, informações confidenciais, credenciais ou dados internos.
- **Segredo e estado Terraform:** `gemini_api_key` é marcada como `sensitive` para mascaramento em algumas saídas, mas o valor pode ser armazenado no estado Terraform e na configuração de ambiente da Lambda. O state deve ser tratado como segredo e nunca enviado ao GitHub ou ao pacote público de entrega.
- **Base documental limitada:** as respostas dependem da qualidade, atualidade e abrangência dos documentos ingeridos. Ausência de conteúdo na base não significa ausência de obrigação normativa.
- **Alucinação e interpretação:** as referências e respostas geradas devem ser conferidas nas fontes originais. O prompt é uma medida de mitigação, não uma barreira absoluta.
- **Logs:** a retenção de 7 dias foi um parâmetro operacional do laboratório, não uma afirmação de prazo regulatório geral.
- **Escopo acadêmico:** a solução não possui autenticação corporativa, gestão formal de identidade, controles de produção ou avaliação jurídica automatizada.

## 10. Evidências e resultado da implantação acadêmica

A implantação realizada em 08/12/2026 foi validada e posteriormente desprovisionada. As evidências coletadas registraram:

- `terraform apply` inicial: 11 recursos adicionados;
- ingestão dos dois documentos normativos: 40 chunks no índice;
- objeto `index.json`: 365.519 bytes na última verificação antes da exclusão;
- Lambdas `rag-lab-ask` e `rag-lab-ingest` em estado `Active`, com última atualização bem-sucedida;
- testes funcionais das perguntas de aceitação e testes offline;
- `terraform destroy`: 11 recursos destruídos;
- verificação posterior: API Gateway, Lambdas, DynamoDB e grupos de logs não encontrados;
- bucket S3 e seus três objetos removidos;
- chave Gemini usada no laboratório revogada.

Os registros detalhados foram preservados em um pacote ZIP de evidências separado do repositório. Os valores de conta, endpoint, ETags e outros identificadores operacionais foram mantidos nos registros de evidência, não são necessários para reproduzir o projeto.

## 11. Fontes normativas

- [Banco Central do Brasil — Resolução CMN nº 4.893/2021](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=4893)
- [Banco Central do Brasil — Resolução CMN nº 5.274/2025](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=5274)
- [Planalto — Lei nº 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)

---

Projeto acadêmico para fins de demonstração e aprendizagem. Não utilizar como sistema de decisão regulatória ou como substituto de assessoria jurídica, controles corporativos ou auditoria baseada em evidências.
