"""Ingestão (Case 1): lê docs/*.txt, *.md e *.pdf do bucket, divide em trechos,
gera os embeddings e grava o índice em index.json.

PDF (inclusive escaneado): o Gemini transcreve o texto uma única vez e a transcrição
fica em cache/ no bucket. Uma nova ingestão reaproveita o cache e não gasta tokens."""
import json
import os
import re

import boto3

import common

BUCKET = os.environ["BUCKET"]
s3 = boto3.client("s3")

CHUNK = 1800
OVERLAP = 200
MAX_PDF_BYTES = 10 * 1024 * 1024  # o Gemini aceita até 20 MB por requisição, e o base64 aumenta 33%
MAX_PDF_TOKENS = 8192             # teto da transcrição de cada PDF
MARGEM_MS = 15_000                # tempo reservado para embeddings e gravação do índice
MIN_CHAMADA_MS = 30_000           # abaixo disso, não começa outra transcrição



def _tail_context(items, max_chars, separator):
    """Retém unidades completas do final anterior como contexto sobreposto."""
    tail = []
    for item in reversed(items):
        candidate = [item] + tail
        if len(separator.join(candidate)) > max_chars:
            break
        tail = candidate
    return tail


def _split_long_line(line):
    """Divide uma linha excepcionalmente grande em limites entre palavras."""
    words = line.split()
    pieces = []
    current = []

    for word in words:
        if len(word) > CHUNK:
            if current:
                pieces.append(" ".join(current))
                current = []

            pieces.extend(
                word[i:i + CHUNK]
                for i in range(0, len(word), CHUNK)
            )
            continue

        candidate = " ".join(current + [word])

        if current and len(candidate) > CHUNK:
            pieces.append(" ".join(current))
            current = _tail_context(current, OVERLAP, " ")

            while current and len(" ".join(current + [word])) > CHUNK:
                current.pop(0)

        current.append(word)

    if current:
        pieces.append(" ".join(current))

    return pieces


def _split_oversized_block(block):
    """Divide blocos longos preferencialmente entre linhas completas."""
    if len(block) <= CHUNK:
        return [block]

    pieces = []
    current = []

    for line in block.splitlines():
        if len(line) > CHUNK:
            if current:
                pieces.append("\n".join(current))
                current = []

            pieces.extend(_split_long_line(line))
            continue

        candidate = "\n".join(current + [line])

        if current and len(candidate) > CHUNK:
            pieces.append("\n".join(current))
            current = _tail_context(current, OVERLAP, "\n")

            while current and len("\n".join(current + [line])) > CHUNK:
                current.pop(0)

        current.append(line)

    if current:
        pieces.append("\n".join(current))

    return pieces


def split(text):
    """Agrupa parágrafos e listas Markdown, preservando o contexto normativo."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()

    if not text:
        return []

    blocks = [
        block.strip()
        for block in re.split(r"\n[ \t]*\n+", text)
        if block.strip()
    ]

    chunks = []
    current = []

    for block in blocks:
        for piece in _split_oversized_block(block):
            candidate = "\n\n".join(current + [piece])

            if current and len(candidate) > CHUNK:
                chunks.append("\n\n".join(current))
                current = _tail_context(current, OVERLAP, "\n\n")

                if current and len("\n\n".join(current + [piece])) > CHUNK:
                    current = []

            current.append(piece)

    if current:
        chunks.append("\n\n".join(current))

    return chunks


def _restante_ms(context):
    return context.get_remaining_time_in_millis() if context else 10**9


def _texto_do_pdf(key, obj, context, relatorio):
    """Devolve o texto do PDF (do cache ou do Gemini), ou None se não foi possível."""
    etag = obj.get("ETag", "").strip('"')
    cache_key = f"cache/{key}.{etag}.txt"
    try:
        return s3.get_object(Bucket=BUCKET, Key=cache_key)["Body"].read().decode("utf-8")
    except s3.exceptions.NoSuchKey:
        pass

    if obj.get("Size", 0) > MAX_PDF_BYTES:
        relatorio["ignorados"].append({"arquivo": key, "motivo": "maior que 10 MB"})
        return None
    disponivel = _restante_ms(context) - MARGEM_MS
    if disponivel < MIN_CHAMADA_MS:
        relatorio["pendentes"].append(key)
        return None

    data = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read()
    try:
        texto, uso, fim = common.transcribe_pdf(data, timeout=min(90, disponivel // 1000), max_tokens=MAX_PDF_TOKENS)
    except common.GeminiError as e:
        motivo = "cota do Gemini esgotada" if e.status == 429 else f"erro do Gemini ({e.status})"
        relatorio["ignorados"].append({"arquivo": key, "motivo": motivo})
        return None

    relatorio["tokens_in"] += uso["tokens_in"]
    relatorio["tokens_out"] += uso["tokens_out"]
    if not texto.strip():
        relatorio["ignorados"].append({"arquivo": key, "motivo": "o Gemini não devolveu texto"})
        return None
    if fim == "MAX_TOKENS":
        # Texto cortado: usa o que veio, mas avisa. Não vai para o cache, para ser refeito depois.
        relatorio["truncados"].append(key)
        return texto
    s3.put_object(Bucket=BUCKET, Key=cache_key, Body=texto.encode("utf-8"))
    relatorio["transcritos"].append(key)
    return texto


def handler(event, context):
    chunks = []
    relatorio = {"transcritos": [], "truncados": [], "ignorados": [], "pendentes": [], "tokens_in": 0, "tokens_out": 0}
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET, Prefix="docs/")
    for page in pages:
        for obj in page.get("Contents", []):
            key = obj["Key"]
            nome = key.lower()
            if nome.endswith((".txt", ".md")):
                body = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read().decode("utf-8", "replace")
            elif nome.endswith(".pdf"):
                body = _texto_do_pdf(key, obj, context, relatorio)
                if body is None:
                    continue
            else:
                continue
            for n, piece in enumerate(split(body), start=1):
                chunks.append({"source": f"{key}#{n}", "text": piece})

    resumo = {k: v for k, v in relatorio.items() if v}
    if not chunks:
        return {"ok": False, "message": "nenhum .txt, .md ou .pdf utilizável em docs/", **resumo}

    vectors = common.embed([c["text"] for c in chunks], "RETRIEVAL_DOCUMENT")
    for c, v in zip(chunks, vectors):
        c["vec"] = [round(x, 5) for x in v]

    s3.put_object(Bucket=BUCKET, Key="index.json", Body=json.dumps({"chunks": chunks}).encode())
    print(json.dumps({"chunks": len(chunks), **resumo}))
    return {"ok": True, "chunks": len(chunks), **resumo}
