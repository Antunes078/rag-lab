"""Testes offline das funções Lambda do RAG de Auditoria Regulatória.

Não utiliza AWS, boto3 real, internet ou chave Gemini válida. O módulo boto3,
S3, DynamoDB e as chamadas de embedding/geração do Gemini são simulados.

Execução, na raiz do repositório:
    python3 tests/test_offline.py
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import os
import re
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
LAMBDA_DIR = ROOT / "lambda"
sys.path.insert(0, str(LAMBDA_DIR))
sys.dont_write_bytecode = True

# As variáveis são valores fictícios. As chamadas externas são substituídas
# abaixo; nenhuma chave real é necessária ou utilizada.
os.environ.update(
    {
        "GEMINI_API_KEY": "offline-test-key",
        "GEMINI_MODEL": "offline-test-model",
        "EMBED_MODEL": "offline-test-embedding",
        "BUCKET": "offline-test-bucket",
        "TOP_K": "4",
        "MAX_OUTPUT_TOKEN": "1024",
        "LOG_TABLE": "offline-test-log",
    }
)

STORE: dict[str, bytes] = {}
LOG: list[dict] = []


class NoSuchKey(Exception):
    """Exceção compatível com s3.exceptions.NoSuchKey."""


class FakeS3:
    class exceptions:
        NoSuchKey = NoSuchKey

    def get_paginator(self, operation_name: str):
        if operation_name != "list_objects_v2":
            raise AssertionError(f"Paginador inesperado: {operation_name}")

        def paginate(Bucket: str, Prefix: str):
            contents = []
            for key in sorted(STORE):
                if key.startswith(Prefix):
                    body = STORE[key]
                    contents.append(
                        {
                            "Key": key,
                            "Size": len(body),
                            "ETag": f'"{hashlib.md5(body).hexdigest()}"',
                        }
                    )
            return [{"Contents": contents}]

        return types.SimpleNamespace(paginate=paginate)

    def get_object(self, Bucket: str, Key: str):
        if Key not in STORE:
            raise NoSuchKey(Key)
        return {"Body": io.BytesIO(STORE[Key])}

    def put_object(self, Bucket: str, Key: str, Body: bytes):
        if isinstance(Body, str):
            Body = Body.encode("utf-8")
        STORE[Key] = bytes(Body)
        return {"ETag": f'"{hashlib.md5(STORE[Key]).hexdigest()}"'}


class FakeTable:
    def put_item(self, Item: dict):
        LOG.append(dict(Item))
        return {"ResponseMetadata": {"HTTPStatusCode": 200}}


FAKE_S3 = FakeS3()
FAKE_TABLE = FakeTable()
fake_boto3 = types.ModuleType("boto3")
fake_boto3.client = lambda service, **kwargs: FAKE_S3
fake_boto3.resource = lambda service, **kwargs: types.SimpleNamespace(
    Table=lambda _name: FAKE_TABLE
)
sys.modules["boto3"] = fake_boto3

# Importar somente depois de instalar os doubles e as variáveis fictícias.
import common  # noqa: E402
import ask  # noqa: E402
import ingest  # noqa: E402


def deterministic_embed(texts: list[str], task: str) -> list[list[float]]:
    """Embedding determinístico simples para testar o fluxo sem Gemini."""
    vectors = []
    for text in texts:
        vector = [0.0] * 768
        for token in re.findall(r"[\wÀ-ÿ]+", text.casefold()):
            idx = int(hashlib.md5(token.encode("utf-8")).hexdigest(), 16) % 768
            vector[idx] += 1.0
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        vectors.append([value / norm for value in vector])
    return vectors


def deterministic_generate(system: str, prompt: str, max_tokens: int):
    return (
        "Resposta simulada com referência [docs/normativo.md#1]",
        {"tokens_in": 12, "tokens_out": 8},
    )


def post(question: str):
    response = ask.handler(
        {"body": json.dumps({"question": question}, ensure_ascii=False)}, None
    )
    return response["statusCode"], json.loads(response["body"])


def seed_index(
    source: str = "docs/normativo.md#1",
    text: str = "A organização deve manter controles de segurança cibernética.",
):
    vector = deterministic_embed([text], "RETRIEVAL_DOCUMENT")[0]
    STORE["index.json"] = json.dumps(
        {"chunks": [{"source": source, "text": text, "vec": vector}]},
        ensure_ascii=False,
    ).encode("utf-8")
    ask._index = None


class OfflineTests(unittest.TestCase):
    def setUp(self):
        STORE.clear()
        LOG.clear()
        ask._index = None
        self.embed_patch = mock.patch.object(
            common, "embed", side_effect=deterministic_embed
        )
        self.generate_patch = mock.patch.object(
            common, "generate", side_effect=deterministic_generate
        )
        self.embed_patch.start()
        self.generate_patch.start()

    def tearDown(self):
        self.generate_patch.stop()
        self.embed_patch.stop()

    # ------------------------------------------------------------------
    # Segmentação semântica: Markdown, listas normativas, tamanho e overlap
    # ------------------------------------------------------------------

    def test_01_split_texto_vazio_retorna_lista_vazia(self):
        self.assertEqual(ingest.split(""), [])
        self.assertEqual(ingest.split("  \n\n  "), [])

    def test_02_split_preserva_paragrafos_e_conteudo_markdown(self):
        texto = (
            "## Objetivo\nO controle deve ser documentado.\n\n"
            "### Evidências\n- política aprovada\n- registro de execução"
        )
        partes = ingest.split(texto)
        reunido = "\n\n".join(partes)
        self.assertIn("## Objetivo", reunido)
        self.assertIn("### Evidências", reunido)
        self.assertIn("- política aprovada", reunido)
        self.assertIn("- registro de execução", reunido)

    def test_03_preserva_os_dez_principios_do_artigo_6(self):
        texto = """## Princípios do tratamento — Art. 6º
1. **Finalidade:** propósitos legítimos e específicos.
2. **Adequação:** compatibilidade com as finalidades informadas.
3. **Necessidade:** limitação ao mínimo necessário.
4. **Livre acesso:** consulta facilitada e gratuita.
5. **Qualidade dos dados:** exatidão, clareza e atualização.
6. **Transparência:** informações claras e acessíveis.
7. **Segurança:** medidas técnicas e administrativas.
8. **Prevenção:** medidas para prevenir danos.
9. **Não discriminação:** vedação de tratamento discriminatório.
10. **Responsabilização e prestação de contas:** demonstração de medidas eficazes.
"""
        principios = [
            "1. **Finalidade:**", "2. **Adequação:**", "3. **Necessidade:**",
            "4. **Livre acesso:**", "5. **Qualidade dos dados:**",
            "6. **Transparência:**", "7. **Segurança:**", "8. **Prevenção:**",
            "9. **Não discriminação:**",
            "10. **Responsabilização e prestação de contas:**",
        ]
        partes = ingest.split(texto)
        self.assertTrue(
            any("Art. 6º" in parte and all(item in parte for item in principios) for parte in partes)
        )

    def test_04_preserva_as_dez_bases_legais_do_artigo_7(self):
        texto = """### Dados pessoais em geral — Art. 7º
- **I — Consentimento:** consentimento do titular.
- **II — Obrigação legal:** cumprimento de obrigação legal ou regulatória.
- **III — Políticas públicas:** execução de políticas públicas pela administração pública.
- **IV — Estudos:** realização de estudos por órgão de pesquisa.
- **V — Contrato:** execução de contrato ou procedimentos preliminares.
- **VI — Direitos:** exercício regular de direitos.
- **VII — Vida:** proteção da vida ou incolumidade física.
- **VIII — Saúde:** tutela da saúde nas condições legais.
- **IX — Legítimo interesse:** atendimento aos interesses legítimos.
- **X — Crédito:** proteção do crédito.
"""
        incisos = [f"**{item} —" for item in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]]
        partes = ingest.split(texto)
        self.assertTrue(
            any("Art. 7º" in parte and all(item in parte for item in incisos) for parte in partes)
        )

    def test_05_preserva_estrutura_do_artigo_11(self):
        texto = """### Dados pessoais sensíveis — Art. 11
I — O tratamento de dados pessoais sensíveis somente poderá ocorrer nas hipóteses legais.
II — O tratamento poderá ocorrer sem fornecimento de consentimento nas hipóteses legais aplicáveis:
a) cumprimento de obrigação legal ou regulatória;
b) tratamento compartilhado necessário à execução de políticas públicas;
c) realização de estudos por órgão de pesquisa;
d) exercício regular de direitos;
e) proteção da vida ou da incolumidade física;
f) tutela da saúde;
g) prevenção à fraude e segurança do titular.
§ 1º Aplica-se o disposto neste artigo às hipóteses previstas em lei.
§ 2º O tratamento deve observar os princípios e direitos previstos na LGPD.
"""
        marcadores = ["I —", "II —", "a)", "b)", "c)", "d)", "e)", "f)", "g)", "§ 1º", "§ 2º"]
        partes = ingest.split(texto)
        self.assertTrue(any(all(item in parte for item in marcadores) for parte in partes))

    def test_06_divide_bloco_grande_preservando_linhas(self):
        linhas = [f"ITEM-{i:02d}: " + ("x" * 240) for i in range(14)]
        partes = ingest.split("\n".join(linhas))
        reunido = "\n".join(partes)
        self.assertGreater(len(partes), 1)
        self.assertTrue(all(len(parte) <= ingest.CHUNK for parte in partes))
        for linha in linhas:
            self.assertIn(linha, reunido)

    def test_07_divide_linha_longa_sem_perder_palavras(self):
        palavras = [f"termo{i:04d}" for i in range(1000)]
        partes = ingest.split(" ".join(palavras))
        recuperadas = set(" ".join(partes).split())
        self.assertGreater(len(partes), 1)
        self.assertTrue(all(len(parte) <= ingest.CHUNK for parte in partes))
        self.assertTrue(set(palavras).issubset(recuperadas))

    def test_08_retem_contexto_sobreposto_entre_chunks(self):
        linhas = [f"LINHA-{i:02d}:" + ("x" * 150) for i in range(15)]
        partes = ingest.split("\n".join(linhas))
        self.assertGreater(len(partes), 1)
        repetidas = [linha for linha in linhas if sum(linha in parte for parte in partes) > 1]
        self.assertTrue(repetidas, "Era esperado contexto repetido no limite entre chunks.")

    # ------------------------------------------------------------------
    # Ingestão e geração do índice
    # ------------------------------------------------------------------

    def test_09_ingestao_sem_documentos_retorna_ok_false(self):
        resultado = ingest.handler({}, None)
        self.assertFalse(resultado["ok"])
        self.assertIn("nenhum", resultado["message"])
        self.assertNotIn("index.json", STORE)

    def test_10_ingere_markdown_e_grava_indice_json(self):
        STORE["docs/normativo.md"] = (
            "Art. 3º — A instituição deve manter controles de segurança cibernética."
        ).encode("utf-8")
        resultado = ingest.handler({}, None)
        self.assertTrue(resultado["ok"])
        self.assertGreaterEqual(resultado["chunks"], 1)
        indice = json.loads(STORE["index.json"].decode("utf-8"))
        self.assertTrue(indice["chunks"])
        self.assertEqual(indice["chunks"][0]["source"], "docs/normativo.md#1")
        self.assertEqual(len(indice["chunks"][0]["vec"]), 768)

    def test_11_ingere_arquivo_txt(self):
        STORE["docs/anotacao.txt"] = b"Registro textual de teste para ingestao."
        resultado = ingest.handler({}, None)
        self.assertTrue(resultado["ok"])
        indice = json.loads(STORE["index.json"].decode("utf-8"))
        self.assertTrue(any(c["source"].startswith("docs/anotacao.txt#") for c in indice["chunks"]))

    def test_12_ignora_objetos_fora_de_docs_e_extensoes_nao_suportadas(self):
        STORE["readme.md"] = b"Arquivo fora do prefixo docs."
        STORE["docs/metadados.json"] = b"{\"nao\": \"ingerir\"}"
        STORE["docs/normativo.md"] = b"Conteudo normativo a ingerir."
        resultado = ingest.handler({}, None)
        self.assertTrue(resultado["ok"])
        indice = json.loads(STORE["index.json"].decode("utf-8"))
        fontes = [c["source"] for c in indice["chunks"]]
        self.assertTrue(fontes)
        self.assertTrue(all(fonte.startswith("docs/normativo.md#") for fonte in fontes))

    def test_13_numera_chunks_de_um_mesmo_documento(self):
        tokens = [f"palavra{i:04d}" for i in range(1100)]
        STORE["docs/longo.md"] = (" ".join(tokens)).encode("utf-8")
        resultado = ingest.handler({}, None)
        self.assertTrue(resultado["ok"])
        indice = json.loads(STORE["index.json"].decode("utf-8"))
        fontes = [c["source"] for c in indice["chunks"]]
        self.assertGreater(len(fontes), 1)
        self.assertEqual(fontes[0], "docs/longo.md#1")
        self.assertEqual(fontes[-1], f"docs/longo.md#{len(fontes)}")

    # ------------------------------------------------------------------
    # API de consulta, erros do Gemini e persistência de log
    # ------------------------------------------------------------------

    def test_14_pergunta_vazia_retorna_http_400(self):
        status, corpo = post("   ")
        self.assertEqual(status, 400)
        self.assertIn("error", corpo)

    def test_15_corpo_json_invalido_retorna_http_500(self):
        resposta = ask.handler({"body": "{"}, None)
        self.assertEqual(resposta["statusCode"], 500)
        self.assertEqual(LOG[-1]["status"], "erro")

    def test_16_indice_ausente_retorna_http_409(self):
        status, corpo = post("Quais são os controles de segurança?")
        self.assertEqual(status, 409)
        self.assertIn("índice não existe", corpo["error"])
        self.assertTrue(LOG)

    def test_17_consulta_retorna_resposta_fontes_tokens_e_registro(self):
        seed_index()
        status, corpo = post("Quais controles de segurança cibernética devem ser mantidos?")
        self.assertEqual(status, 200)
        self.assertIn("Resposta simulada", corpo["answer"])
        self.assertEqual(corpo["sources"], ["docs/normativo.md#1"])
        self.assertEqual(corpo["tokens_in"], 12)
        self.assertEqual(corpo["tokens_out"], 8)
        self.assertTrue(corpo["request_id"])
        self.assertEqual(LOG[-1]["status"], "ok")
        self.assertIn("latency_ms", LOG[-1])

    def test_18_prompt_enviado_ao_modelo_contem_fonte_recuperada(self):
        seed_index(source="docs/02_lgpd.md#4", text="A base legal consta do artigo 7º da LGPD.")
        capturado = {}

        def gerar(system, prompt, max_tokens):
            capturado["system"] = system
            capturado["prompt"] = prompt
            capturado["max_tokens"] = max_tokens
            return "Resposta com fonte [docs/02_lgpd.md#4]", {"tokens_in": 5, "tokens_out": 4}

        with mock.patch.object(common, "generate", side_effect=gerar):
            status, corpo = post("Qual base legal consta no artigo 7º?")

        self.assertEqual(status, 200)
        self.assertIn("[docs/02_lgpd.md#4]", capturado["prompt"])
        self.assertIn("artigo 7º", capturado["prompt"])
        self.assertEqual(capturado["max_tokens"], 1024)

    def test_19_cota_gemini_esgotada_retorna_http_503(self):
        seed_index()
        with mock.patch.object(common, "generate", side_effect=common.GeminiError(429, "quota")):
            status, corpo = post("Pergunta de teste")
        self.assertEqual(status, 503)
        self.assertIn("cota", corpo["error"])
        self.assertEqual(LOG[-1]["status"], "gemini_429")

    def test_20_erro_gemini_diferente_de_cota_retorna_http_502(self):
        seed_index()
        with mock.patch.object(common, "generate", side_effect=common.GeminiError(400, "invalid key")):
            status, corpo = post("Pergunta de teste")
        self.assertEqual(status, 502)
        self.assertIn("falha ao chamar", corpo["error"])
        self.assertEqual(LOG[-1]["status"], "gemini_400")

    def test_21_erro_interno_de_consulta_retorna_http_500(self):
        seed_index()
        with mock.patch.object(common, "embed", side_effect=RuntimeError("erro simulado")):
            status, corpo = post("Pergunta de teste")
        self.assertEqual(status, 500)
        self.assertEqual(corpo["error"], "erro interno")
        self.assertEqual(LOG[-1]["status"], "erro")

    def test_22_falha_ao_gravar_log_nao_invalida_resposta(self):
        seed_index()
        with mock.patch.object(ask.table, "put_item", side_effect=RuntimeError("DynamoDB indisponível")):
            status, corpo = post("Pergunta de teste")
        self.assertEqual(status, 200)
        self.assertIn("Resposta simulada", corpo["answer"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
