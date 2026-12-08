# Case — Assistente de Auditoria Regulatória (CMN 4.893 + LGPD)

Este pacote contém a base de conhecimento e o plano de testes para o trabalho final de Cloud & Cognitive Environments.

## Estrutura

```text
case_auditoria_regulatoria/
├── docs-conhecimento/
│   ├── 01_resolucao_cmn_4893_seguranca_cibernetica.md
│   └── 02_lgpd_lei_13709_protecao_dados.md
└── plano-testes/
    └── plano_testes_aceitacao.md
```

## O que deve ser ingerido no RAG

Enviar **somente** os dois arquivos da pasta `docs-conhecimento/`.

## O que não deve ser ingerido

Manter `plano-testes/plano_testes_aceitacao.md` fora da base. Ele contém as perguntas de aceitação, as respostas esperadas e os critérios de avaliação.

## Orientação de uso

- Os arquivos resumem dois normativos: Resolução CMN nº 4.893/2021 (considerando alterações identificadas no texto vigente compilado, inclusive a Resolução CMN nº 5.274/2025) e Lei nº 13.709/2018 (LGPD).
- As respostas do assistente devem apontar artigo, parágrafo e inciso sempre que possível.
- Sugestões de auditoria estão identificadas como possibilidades de investigação, não como transcrição de obrigação literal.
- O protótipo não deve declarar conformidade ou desconformidade de uma instituição sem examinar evidências e contexto de aplicabilidade.
- Não inserir dados reais de clientes, colaboradores, achados de auditoria, credenciais, logs internos ou outras informações não públicas nessa base acadêmica.

## Fontes oficiais

- [BCB — Resolução CMN nº 4.893/2021](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=4893&tipo=Resolu%C3%A7%C3%A3o+CMN)
- [BCB — Resolução CMN nº 5.274/2025](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=5274&tipo=Resolu%C3%A7%C3%A3o+CMN)
- [Planalto — LGPD, Lei nº 13.709/2018, texto compilado](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
