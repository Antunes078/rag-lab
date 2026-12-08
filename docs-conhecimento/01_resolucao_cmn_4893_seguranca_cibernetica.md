# Resolução CMN nº 4.893/2021 — Segurança cibernética, serviços em nuvem e controles de auditoria

**Documento da base de conhecimento — Case de Assistente de Auditoria Regulatória**  
**Norma principal:** Resolução CMN nº 4.893, de 26 de fevereiro de 2021.  
**Alterações consideradas:** Resolução CMN nº 5.117/2024 e Resolução CMN nº 5.274, de 18 de dezembro de 2025.  
**Versão de referência:** texto vigente compilado indicado pelo Banco Central do Brasil como atualizado em 19/12/2025.  
**Data de preparação deste resumo:** 08/12/2026.

> Este documento é um resumo temático para recuperação de informação em um protótipo RAG. Não substitui a leitura do texto normativo oficial, a avaliação da aplicabilidade à instituição ou a análise jurídica e regulatória especializada.

## 1. Objetivo e contexto de aplicação

A Resolução CMN nº 4.893/2021 dispõe sobre dois temas centrais para instituições autorizadas a funcionar pelo Banco Central do Brasil (BCB):

1. a política de segurança cibernética; e
2. os requisitos para a contratação de serviços relevantes de processamento e armazenamento de dados e de computação em nuvem, no Brasil ou no exterior.

A norma conecta governança, gestão de riscos, segurança da informação, gestão de terceiros, resposta a incidentes, continuidade de negócios e mecanismos de acompanhamento e controle.

Para auditoria interna, a Resolução pode ser utilizada como referência para compreender requisitos normativos e estruturar perguntas de auditoria sobre políticas, processos, controles, contratos, registros, testes e evidências.

## 2. Âmbito de aplicação — Art. 1º

A Resolução se aplica às instituições autorizadas a funcionar pelo BCB, observadas as exceções previstas no próprio art. 1º e a regulamentação específica aplicável a cada categoria institucional.

O texto compilado prevê que a Resolução não se aplica às administradoras de consórcio, instituições de pagamento, sociedades corretoras de títulos e valores mobiliários, sociedades distribuidoras de títulos e valores mobiliários e sociedades corretoras de câmbio, que devem observar a regulamentação emanada do BCB no exercício de suas atribuições legais.

**Ponto de atenção:** antes de concluir que um requisito da Resolução é aplicável a uma entidade, confirme sua natureza jurídica, autorização de funcionamento, enquadramento e eventual regra específica. A simples atuação no mercado financeiro não basta para concluir a aplicabilidade integral desta Resolução.

## 3. Política de segurança cibernética — Arts. 2º e 3º

### 3.1 Diretrizes e proporcionalidade — Art. 2º

A instituição deve implementar e manter política de segurança cibernética formulada com princípios e diretrizes que busquem assegurar a **confidencialidade, integridade e disponibilidade** dos dados e dos sistemas de informação utilizados.

A política deve ser compatível com:

- porte, perfil de risco e modelo de negócio da instituição;
- natureza das operações e complexidade de produtos, serviços, atividades e processos; e
- sensibilidade dos dados e informações sob responsabilidade da instituição.

A Resolução admite uma política única para conglomerado prudencial ou sistema cooperativo de crédito. Quando a instituição utiliza essa faculdade e não estabelece política própria, a opção deve ser formalizada em reunião do conselho de administração ou, na sua inexistência, da diretoria.

### 3.2 Conteúdo mínimo da política — Art. 3º, caput

A política deve contemplar, no mínimo:

1. objetivos de segurança cibernética;
2. procedimentos e controles para reduzir vulnerabilidades e atender aos objetivos de segurança;
3. controles específicos para proteger informações sensíveis, incluindo rastreabilidade;
4. registro, análise de causa e impacto e controle dos efeitos de incidentes relevantes;
5. diretrizes para cenários de incidentes em testes de continuidade, controles aplicáveis a prestadores de serviços, classificação de dados e parâmetros de relevância de incidentes;
6. mecanismos de disseminação da cultura de segurança cibernética, incluindo capacitação e avaliação periódica de pessoal, orientação a clientes e usuários e comprometimento da alta administração; e
7. iniciativas de compartilhamento de informações sobre incidentes relevantes com as demais instituições abrangidas pela Resolução.

Os objetivos de segurança devem contemplar a capacidade de prevenir, detectar e reduzir vulnerabilidades a incidentes cibernéticos (art. 3º, § 1º).

### 3.3 Catálogo mínimo de controles — Art. 3º, § 2º

Com a redação dada pela Resolução CMN nº 5.274/2025, os procedimentos e controles devem abranger, no mínimo, os seguintes temas:

| Inciso | Tema de controle |
|---|---|
| I | Autenticação |
| II | Mecanismos de criptografia |
| III | Prevenção e detecção de intrusão |
| IV | Prevenção de vazamentos de informações |
| V | Proteção contra softwares maliciosos |
| VI | Mecanismos de rastreabilidade |
| VII | Gestão de cópias de segurança dos dados e informações |
| VIII | Avaliação e correção de vulnerabilidades de recursos computacionais e sistemas de informação |
| IX | Controles de acesso |
| X | Definição e implementação de perfis de configuração segura de ativos de tecnologia |
| XI | Proteção da rede |
| XII | Gestão de certificados digitais |
| XIII | Requisitos de segurança para integração de sistemas por interfaces eletrônicas |
| XIV | Ações de inteligência no ambiente cibernético, incluindo monitoramento de informações de interesse na internet, Deep Web, Dark Web e grupos privados de comunicação |

O catálogo deve ser lido como um conjunto de temas mínimos, não como uma especificação técnica completa de produtos, ferramentas, parâmetros criptográficos ou configurações.

### 3.4 Desenvolvimento seguro e novas tecnologias — Art. 3º, §§ 3º e 6º

Os procedimentos e controles devem ser aplicados também:

- no desenvolvimento de sistemas de informação seguros; e
- na adoção de novas tecnologias empregadas nas atividades da instituição.

Quando a instituição adquire sistemas ou utiliza sistemas desenvolvidos por prestadores de serviços e executados em recursos computacionais da própria instituição, deve verificar, no que couber, os requisitos relacionados ao desenvolvimento seguro.

**Implicação para auditoria:** a adoção de uma nova solução tecnológica deve ser examinada sob a ótica de segurança cibernética. A Resolução não se limita à operação de sistemas já existentes.

### 3.5 Gestão de incidentes de terceiros — Art. 3º, §§ 4º e 5º

O registro, a análise de causa e impacto e o controle dos efeitos de incidentes devem abranger também informações recebidas de empresas prestadoras de serviços a terceiros.

Os procedimentos e controles exigidos dos prestadores que manuseiam informações sensíveis ou sejam relevantes para a operação devem possuir níveis de complexidade, abrangência e precisão compatíveis com os utilizados pela própria instituição.

### 3.6 Rastreabilidade, logs e retenção — Art. 3º, § 7º

Os mecanismos de rastreabilidade devem contemplar a rastreabilidade de transações e operações, incluindo, no mínimo:

- trilhas de auditoria do processamento fim a fim dos dados e informações;
- definição e geração de logs capazes de identificar falhas de processamento ou comportamentos atípicos e subsidiar análises;
- definição do tempo de retenção das informações de acordo com o tipo de processamento realizado; e
- retenção segura das trilhas de auditoria.

**Distinção importante:** o § 7º determina que a instituição defina o tempo de retenção de acordo com o tipo de processamento. O art. 23, por sua vez, estabelece que determinados documentos, registros e informações devem ficar à disposição do BCB por cinco anos. Não se deve interpretar automaticamente o prazo de cinco anos do art. 23 como prazo universal para todos os logs e todos os eventos tecnológicos.

### 3.7 Vulnerabilidades — Art. 3º, § 8º

A avaliação e correção de vulnerabilidades deve contemplar, no mínimo:

- testes e análises periódicos para detectar vulnerabilidades em sistemas de informação;
- varreduras periódicas para identificar dispositivos indevidamente conectados à rede corporativa que possam estabelecer conexões com ativos externos;
- análises periódicas de recursos tecnológicos para identificar vulnerabilidades que comprometam a segurança dos ativos;
- testes de intrusão; e
- correção tempestiva das vulnerabilidades identificadas.

### 3.8 Controles de acesso — Art. 3º, § 9º

Os controles de acesso devem incluir, no mínimo:

- mecanismos para limitar o acesso à rede corporativa a usuários credenciados e dispositivos autorizados;
- revisão periódica e tempestiva das permissões, especialmente as de colaboradores terceirizados com acesso aos recursos computacionais; e
- múltiplos fatores de autenticação para acesso à rede corporativa a partir de ambientes externos.

### 3.9 Configuração segura — Art. 3º, § 10

Os perfis de configuração segura devem prever, no mínimo:

- gestão do ciclo de vida dos recursos computacionais;
- aplicação regular de correções de segurança;
- configuração adequada dos serviços suportados pelos recursos computacionais; e
- alteração de senhas e de outros padrões que possam ser utilizados para acessos indevidos.

### 3.10 Proteção de rede — Art. 3º, § 11

Os mecanismos de proteção da rede devem contemplar, no mínimo:

- segmentação de redes, especialmente para proteger produção e recursos que suportam processos críticos;
- regras de firewall e monitoramento de conexões, para evitar tentativas de conexão com sistemas de informação provenientes de ativos externos à rede corporativa;
- critérios para estabelecimento e monitoramento de conexões com ambientes externos, especialmente à noite e em dias não úteis;
- medidas para identificar e prevenir conexões indevidas de recursos da instituição com ambientes externos;
- processos e ferramentas para identificar, analisar, tratar e controlar eventos atípicos em produção, incluindo VPN e tentativas de acesso privilegiado, especialmente à noite e em dias não úteis; e
- restrição de acesso à rede corporativa a dispositivos ou ativos de tecnologia autorizados.

### 3.11 Certificados digitais — Art. 3º, § 12

A gestão de certificados digitais deve prever, no mínimo:

- monitoramento do uso de certificados e assinaturas digitais, com mecanismos de rastreabilidade;
- guarda de informações e controles de acesso físico e lógico às chaves privadas sob responsabilidade da instituição;
- procedimentos e ferramentas para evitar o compartilhamento indevido de chaves privadas; e
- validação tempestiva de certificados revogados perante as autoridades certificadoras.

### 3.12 Requisitos adicionais para RSFN e sistemas do mercado financeiro — Art. 3º-A

O art. 3º-A, incluído pela Resolução CMN nº 5.274/2025, estabelece requisitos adicionais para instituições abrangidas que realizam comunicação eletrônica de dados na Rede do Sistema Financeiro Nacional (RSFN) ou participam de Sistemas do Mercado Financeiro (SMF).

No contexto da RSFN, o texto contempla, entre outros pontos, múltiplos fatores de autenticação para acesso administrativo aos ambientes Pix e Sistema de Transferência de Reservas (STR), isolamento dos ambientes Pix e STR, monitoramento e guarda de credenciais e certificados, validação de integridade fim a fim de transações e restrição de acesso de prestadores a determinadas chaves privadas. Para participantes de SMF, prevê controles de prevenção, detecção e resposta a fraudes.

A aplicação desses requisitos depende da efetiva conexão e participação da instituição nos ambientes indicados. O assistente não deve pressupor que toda instituição ou todo sistema utiliza RSFN, Pix, STR ou SMF.

## 4. Divulgação, plano de ação e governança — Arts. 4º a 10

### 4.1 Divulgação — Arts. 4º e 5º

A política deve ser divulgada a funcionários e prestadores de serviços, em linguagem clara e acessível e com nível de detalhamento compatível com as funções desempenhadas e a sensibilidade das informações. Também deve ser divulgado ao público um resumo com as linhas gerais da política.

### 4.2 Plano de ação e resposta a incidentes — Art. 6º

A instituição deve estabelecer plano de ação e de resposta a incidentes para implementar sua política de segurança cibernética. O plano deve abranger, no mínimo:

- ações para adequar as estruturas organizacional e operacional aos princípios e diretrizes da política;
- rotinas, procedimentos, controles e tecnologias para prevenção e resposta a incidentes; e
- área responsável pelo registro e controle dos efeitos de incidentes relevantes.

### 4.3 Responsável e relatório anual — Arts. 7º e 8º

A instituição deve designar diretor responsável pela política de segurança cibernética e pela execução do plano de ação e resposta a incidentes. O diretor pode acumular outras funções, desde que não haja conflito de interesses.

Deve ser elaborado relatório anual sobre a implementação do plano, com data-base de 31 de dezembro. Conforme o texto alterado pela Resolução CMN nº 5.274/2025, o relatório deve ser submetido ao comitê de risco, quando existente, e apresentado ao conselho de administração ou, na sua inexistência, à diretoria, até 31 de março do ano seguinte à data-base.

### 4.4 Aprovação e revisão — Arts. 9º e 10

A política de segurança cibernética e o plano de ação e resposta a incidentes devem ser aprovados pelo conselho de administração ou, na sua inexistência, pela diretoria. Ambos devem ser documentados e revisados, no mínimo, anualmente.

## 5. Contratação de processamento, armazenamento e computação em nuvem — Arts. 11 a 18

### 5.1 Integração à gestão de riscos — Art. 11

As políticas, estratégias e estruturas de gerenciamento de riscos devem contemplar a contratação de serviços relevantes de processamento e armazenamento de dados e de computação em nuvem, no País ou no exterior, considerando os critérios de decisão relacionados à terceirização.

### 5.2 Avaliação prévia do prestador — Art. 12

Antes da contratação de serviços relevantes, a instituição deve adotar procedimentos que contemplem governança e gestão proporcionais à relevância do serviço e aos riscos envolvidos, além de verificar a capacidade do prestador de assegurar:

- cumprimento da legislação e regulamentação;
- acesso da instituição aos dados e informações processados ou armazenados;
- confidencialidade, integridade, disponibilidade e recuperação dos dados;
- aderência a certificações exigidas pela instituição;
- acesso a relatórios de auditoria especializada independente sobre procedimentos e controles do prestador;
- informações e recursos de gestão para monitoramento dos serviços;
- identificação e segregação dos dados dos clientes por controles físicos ou lógicos; e
- qualidade dos controles de acesso para proteção de dados e informações dos clientes.

A avaliação da relevância deve considerar criticidade do serviço e sensibilidade dos dados. Os procedimentos e informações de verificação devem ser documentados. A instituição deve dispor de recursos e competências para gerir e monitorar os serviços contratados.

### 5.3 O que a norma considera computação em nuvem — Art. 13

A definição abrange a disponibilidade sob demanda e de maneira virtual de pelo menos um dos seguintes serviços:

1. processamento, armazenamento, infraestrutura de rede e outros recursos computacionais que permitam implantar ou executar softwares;
2. implantação ou execução de aplicações da instituição utilizando recursos computacionais do prestador; ou
3. execução, pela internet, de aplicações implantadas ou desenvolvidas pelo prestador com recursos computacionais próprios.

### 5.4 Responsabilidade da instituição — Art. 14

A contratação não afasta a responsabilidade da instituição contratante pela confiabilidade, integridade, disponibilidade, segurança e sigilo dos serviços, nem pelo cumprimento da legislação e regulamentação aplicáveis.

### 5.5 Comunicação ao BCB — Art. 15

A contratação de serviços relevantes de processamento, armazenamento e computação em nuvem deve ser comunicada ao BCB. A comunicação deve conter a denominação do prestador, os serviços relevantes contratados e, no caso de contratação no exterior, os países e regiões em que os serviços poderão ser prestados e os dados armazenados, processados e gerenciados.

O prazo previsto é de até **dez dias após a contratação**. Alterações contratuais que modifiquem as informações exigidas também devem ser comunicadas em até dez dias após a alteração.

### 5.6 Serviços prestados no exterior — Art. 16

A contratação de serviços relevantes no exterior deve observar, entre outros, os seguintes requisitos:

- existência de convênio para troca de informações entre o BCB e as autoridades supervisoras dos países envolvidos;
- ausência de prejuízo ao funcionamento regular da instituição e de embaraço à atuação do BCB;
- definição prévia dos países e regiões em que os serviços poderão ser prestados e os dados armazenados, processados e gerenciados; e
- alternativas para continuidade dos negócios em caso de impossibilidade de manutenção ou extinção do contrato.

Na inexistência do convênio indicado na norma, a instituição deve solicitar autorização ao BCB com antecedência mínima de sessenta dias, nas hipóteses descritas no artigo. A instituição também deve verificar se a legislação dos países e regiões envolvidos não restringe o acesso da contratante e do BCB aos dados e informações. A comprovação dos requisitos deve ser documentada.

### 5.7 Cláusulas contratuais — Art. 17

Os contratos de serviços relevantes devem prever, entre outros pontos:

- países e regiões em que os serviços podem ser prestados e os dados armazenados, processados e gerenciados;
- medidas de segurança para transmissão e armazenamento;
- segregação de dados e controles de acesso durante a vigência;
- transferência dos dados à instituição ou a novo prestador em caso de extinção do contrato e exclusão dos dados pelo prestador substituído após a transferência e confirmação de integridade e disponibilidade;
- acesso da instituição a informações, certificações, relatórios de auditoria e recursos de monitoramento;
- notificação sobre subcontratação de serviços relevantes;
- permissão de acesso do BCB aos contratos, acordos, documentos, informações, dados, processamento, cópias de segurança e códigos de acesso previstos na norma;
- adoção de medidas em decorrência de determinação do BCB; e
- informação permanente sobre limitações que possam afetar os serviços ou o cumprimento da legislação e regulamentação.

O contrato também deve contemplar os requisitos específicos previstos para eventual regime de resolução da instituição contratante.

### 5.8 Exceção — Art. 18

O art. 18 estabelece exceção à aplicação dos arts. 11 a 17 para a contratação de sistemas operados por câmaras, prestadores de serviços de compensação e liquidação ou entidades que exerçam atividades de registro ou depósito centralizado. A aplicação dessa exceção exige análise do tipo de entidade e do serviço contratado.

## 6. Continuidade de negócios, acompanhamento e auditoria — Arts. 19 a 22-B

### 6.1 Continuidade — Arts. 19 e 20

As políticas de gerenciamento de riscos devem prever tratamento de incidentes relevantes, procedimentos para interrupção de serviços contratados de processamento, armazenamento e nuvem — inclusive cenários de substituição do prestador — e restauração da operação normal.

Os procedimentos devem contemplar medidas para mitigar efeitos de incidentes e interrupções, prazos para reinício ou normalização das atividades e comunicação tempestiva ao BCB de ocorrências que configurem situação de crise, incluindo providências de retomada. Os critérios que configuram crise devem ser estabelecidos e documentados.

### 6.2 Acompanhamento, controle e auditoria interna — Art. 21

A instituição deve instituir mecanismos de acompanhamento e controle para assegurar a implementação e efetividade:

- da política de segurança cibernética;
- do plano de ação e resposta a incidentes; e
- dos requisitos para contratação de processamento, armazenamento e computação em nuvem.

Esses mecanismos devem incluir processos, testes e trilhas de auditoria, métricas e indicadores adequados e identificação e correção de deficiências. Quando aplicável, devem ser submetidos a testes periódicos pela auditoria interna, compatíveis com os controles internos da instituição.

### 6.3 Compartilhamento de informações — Art. 22

A instituição deve desenvolver iniciativas para compartilhamento de informações sobre incidentes relevantes, incluindo informações recebidas de prestadores de serviços a terceiros. As informações compartilhadas devem estar disponíveis ao BCB, observados o dever de sigilo e a livre concorrência.

### 6.4 Testes de intrusão — Art. 22-A

Os testes de intrusão mencionados no art. 3º, § 8º, inciso IV, devem:

- ter periodicidade mínima anual;
- ser realizados com independência e imparcialidade por pessoa natural ou empresa especializada contratada para essa finalidade, sem impedir testes adicionais pelas equipes da instituição; e
- ter resultados documentados, especialmente vulnerabilidades identificadas e planos de ação para correção.

### 6.5 Serviços de comunicação na RSFN — Art. 22-B

O serviço prestado para comunicação eletrônica de dados na RSFN, tratado no art. 3º-A, é considerado serviço relevante para aplicação das disposições da Resolução sobre contratação de processamento, armazenamento e computação em nuvem. O artigo esclarece que isso independe da forma de conexão com a RSFN e inclui serviços de processamento de mensagens no SFN e no SPB.

## 7. Documentos à disposição do BCB — Arts. 23 e 24

O art. 23 prevê que determinados documentos, registros e informações devem ficar à disposição do BCB por **cinco anos**. Entre eles estão a política de segurança cibernética, a ata relacionada à adoção de política única quando aplicável, o plano de ação e resposta a incidentes, o relatório anual, documentação de avaliação prévia de prestadores, documentação sobre serviços no exterior, contratos de serviços relevantes e informações dos mecanismos de acompanhamento e controle. Para contratos, o prazo de cinco anos é contado a partir da extinção do contrato; para registros dos mecanismos de acompanhamento e controle, a norma estabelece o marco correspondente à implementação desses mecanismos.

O art. 24 prevê competência do BCB para estabelecer requisitos técnicos e procedimentos operacionais complementares relacionados à Resolução, incluindo requisitos de segurança para integração de sistemas por interfaces eletrônicas.

## 8. Como a norma pode orientar trabalhos de auditoria

Os pontos abaixo são **possíveis linhas de investigação de auditoria**, e não uma lista literal de evidências exigidas pela Resolução. O auditor deve definir escopo, amostra, período, critério de materialidade e procedimentos com base no risco e no processo examinado.

| Tema | Perguntas que podem orientar a auditoria | Exemplos de evidências a examinar |
|---|---|---|
| Governança da política | A política existe, é aprovada, compatível com o perfil de risco e revisada anualmente? | Política vigente, histórico de versões, atas de aprovação, registro de revisão, matriz de riscos |
| Controles cibernéticos | Os temas mínimos do art. 3º, § 2º, estão refletidos nos controles implantados? | Padrões de autenticação, criptografia, EDR/antimalware, DLP, firewall, backup, certificados, inventário de integrações |
| Logs e rastreabilidade | As operações críticas são rastreáveis de ponta a ponta? Os logs permitem investigar falhas e comportamentos atípicos? | Catálogo de logs, eventos registrados, trilhas, configurações de retenção, controles de integridade e acesso aos logs |
| Vulnerabilidades | Há avaliações periódicas, testes de intrusão e correção tempestiva? | Relatórios de varredura, pentests, backlog de vulnerabilidades, SLAs internos, evidências de correção e reteste |
| Acessos | O acesso é limitado a usuários e dispositivos autorizados e as permissões são revisadas? | Revisões de acesso, matriz de perfis, MFA, registros de terceiros, evidência de revogação |
| Configuração segura | Há perfis de configuração, gestão de ciclo de vida e correções de segurança? | Baselines, hardening, inventário de ativos, patch management, exceções aprovadas |
| Prestadores e nuvem | A avaliação prévia foi documentada? O contrato contempla os requisitos do art. 17? | Due diligence, avaliação de criticidade, contrato, certificações, relatórios independentes, plano de saída |
| Continuidade | Há cenários de interrupção, substituição de fornecedor e retomada? | BCP/DR, testes de continuidade, RTO/RPO definidos pela instituição, resultados e planos de ação |
| Supervisão | Há métricas, testes, trilhas e tratamento de deficiências? | Indicadores, atas de comitê, planos de ação, relatórios de auditoria interna e follow-up |

### 8.1 Exemplos de riscos que podem ser investigados

- Política de segurança cibernética desatualizada, não aprovada ou não compatível com o perfil de risco.
- Controles mínimos não implementados ou sem evidência de efetividade.
- Logs insuficientes para reconstruir operações, ausência de retenção definida ou proteção inadequada das trilhas.
- Permissões excessivas ou não revisadas, inclusive para terceiros.
- Vulnerabilidades não avaliadas, testes de intrusão sem periodicidade mínima ou falhas não corrigidas tempestivamente.
- Avaliação insuficiente de prestador de nuvem ou contrato sem cláusulas relevantes de segurança, acesso e saída.
- Plano de continuidade que não contemple interrupção ou substituição de prestador relevante.
- Falta de acompanhamento de indicadores, testes e deficiências.

Esses exemplos são hipóteses de risco para planejamento. Não demonstram, por si só, que uma instituição específica esteja irregular.

## 9. Relação com a LGPD

A Resolução CMN nº 4.893/2021 e a Lei nº 13.709/2018 (LGPD) podem incidir sobre o mesmo processo, mas possuem objetivos e recortes distintos:

- a Resolução CMN nº 4.893/2021 estabelece requisitos de segurança cibernética, gestão de riscos e contratação de serviços relevantes de processamento, armazenamento e nuvem para as instituições abrangidas;
- a LGPD disciplina o tratamento de dados pessoais e os direitos dos titulares, incluindo princípios, bases legais, responsabilidades dos agentes de tratamento, segurança e incidentes.

O atendimento a uma norma não comprova automaticamente o atendimento à outra. A análise deve considerar os requisitos aplicáveis de ambas.

## 10. Regras de resposta do assistente RAG

Ao responder perguntas sobre esta Resolução, o assistente deve:

1. indicar artigo, parágrafo e inciso sempre que a informação estiver disponível na base;
2. separar o que é obrigação expressa da norma do que é exemplo ou sugestão de auditoria;
3. não afirmar que uma instituição está em conformidade ou desconformidade sem examinar evidências concretas e o contexto de aplicabilidade;
4. não inventar prazo de retenção de logs: o art. 3º, § 7º, determina que o prazo seja definido de acordo com o tipo de processamento;
5. não confundir o prazo de cinco anos do art. 23 com um prazo universal para todos os logs;
6. não presumir que todos os requisitos específicos de RSFN, Pix, STR ou SMF se aplicam a toda instituição;
7. indicar quando a pergunta exigir consulta a regulamentação complementar não incluída nesta base; e
8. declarar expressamente quando a informação não estiver disponível nos documentos indexados.

## 11. Fontes oficiais

- Banco Central do Brasil — [Resolução CMN nº 4.893/2021, texto vigente compilado](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=4893&tipo=Resolu%C3%A7%C3%A3o+CMN).
- Banco Central do Brasil — [Resolução CMN nº 5.274, de 18/12/2025, que altera a Resolução CMN nº 4.893/2021](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=5274&tipo=Resolu%C3%A7%C3%A3o+CMN).

**Nota de atualização:** a Resolução CMN nº 5.274/2025 determinou que instituições em funcionamento na data de sua entrada em vigor promovessem as adaptações necessárias até 1º/03/2026. Essa data já transcorreu na data de preparação deste resumo. Para uso operacional ou emissão de opinião de auditoria, confirme sempre o texto vigente e as normas complementares aplicáveis diretamente nas fontes oficiais.
