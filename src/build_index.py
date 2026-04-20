"""
Pipeline de indexación: documento → chunks → embeddings → ChromaDB.

Etapas:
  1. Carga del documento
  2. Segmentación en chunks (RecursiveCharacterTextSplitter)
  3. Generación de embeddings (OpenAI text-embedding-3-small)
  4. Almacenamiento en ChromaDB (persistente en disco)

Decisiones técnicas:
  - Chunking: RecursiveCharacterTextSplitter con chunk_size=400, overlap=50.
    Elegimos tamaño fijo con solapamiento porque: (a) es predecible y
    reproducible, (b) el overlap de 50 caracteres evita cortar oraciones
    a la mitad, y (c) 400 caracteres (~100 tokens) es lo suficientemente
    corto para ser específico pero largo para mantener contexto.
  - Embeddings: text-embedding-3-small (1536 dims) — buena relación
    calidad/costo para documentos en español.
"""

import os
import sys
from pathlib import Path
from typing import cast
from dotenv import load_dotenv
from chromadb.api.types import Embedding
from chromadb.errors import NotFoundError
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import AuthenticationError
import chromadb

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from constants import (
    COLLECTION_FAQ_CHUNKS,
    DEFAULT_CHUNK_OVERLAP,
    DEFAULT_CHUNK_SIZE,
    DEFAULT_EMBEDDING_MODEL,
)
from logger import get_logger, console

load_dotenv(ROOT / ".env")
log = get_logger(__name__)

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", str(DEFAULT_CHUNK_SIZE)))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", str(DEFAULT_CHUNK_OVERLAP)))

DATA_DIR = ROOT / "data"
CHROMA_DIR = ROOT / "chroma_db"
INVALID_API_KEYS = {"", "your-key-here", "your-key*here", "changeme"}


def has_valid_openai_key() -> bool:
    """Valida que OPENAI_API_KEY exista y no sea placeholder."""
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if key and key.lower() not in INVALID_API_KEYS:
        return True

    log.error("OPENAI_API_KEY no está configurada correctamente.")
    log.error("Copiá .env.example a .env y reemplazá OPENAI_API_KEY con una key real.")
    log.error("Luego ejecutá: python src/build_index.py")
    return False


def load_document(path: Path) -> str:
    """Etapa 1: Carga el documento de texto plano."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    log.info("[1/4] Cargado: %d chars, %d palabras",
             len(text), len(text.split()))
    return text


def split_text_into_chunks(text: str) -> list[dict[str, str]]:
    """Etapa 2: Segmenta el texto en chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_text(text)
    log.info("[2/4] Dividido en %d chunks", len(chunks))
    return [
        {"id": f"chunk_{i}", "text": chunk}
        for i, chunk in enumerate(chunks)
    ]


def generate_embeddings(chunks: list[dict[str, str]]) -> list[Embedding]:
    """Etapa 3: Genera embeddings con OpenAI para cada chunk."""
    embedder = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    texts = [c["text"] for c in chunks]
    try:
        embeddings = cast(list[Embedding], embedder.embed_documents(texts))
    except AuthenticationError:
        log.error("OpenAI rechazó la autenticación (401). Revisá OPENAI_API_KEY en .env.")
        raise
    log.info("[3/4] %d embeddings (%d dims)",
             len(embeddings), len(embeddings[0]))
    return embeddings


def store_in_chromadb(chunks: list[dict[str, str]], embeddings: list[Embedding]) -> None:
    """Etapa 4: Almacena chunks + embeddings en ChromaDB persistente."""
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    try:
        client.delete_collection(COLLECTION_FAQ_CHUNKS)
    except NotFoundError:
        pass

    collection = client.create_collection(
        name=COLLECTION_FAQ_CHUNKS,
        metadata={"hnsw:space": "cosine"},
    )

    collection.add(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        embeddings=embeddings,
    )
    log.info(
        "[4/4] Almacenado: %d chunks en ChromaDB (%s)",
        collection.count(),
        CHROMA_DIR,
    )


def main():
    """Ejecuta el pipeline completo de indexación."""
    if not has_valid_openai_key():
        return

    doc_path = DATA_DIR / "faq_document.md"

    if not doc_path.exists():
        log.error("No se encontró %s", doc_path)
        log.error("Creá el archivo data/faq_document.md con >1000 palabras")
        return

    text = load_document(doc_path)
    chunks = split_text_into_chunks(text)

    if len(chunks) < 20:
        log.warning(
            "Solo %d chunks. El documento necesita >1000 palabras.", len(chunks))

    embeddings = generate_embeddings(chunks)
    store_in_chromadb(chunks, embeddings)

    console.print(
        "\n[bold green]✅ Pipeline de indexación completado[/bold green]")
    console.print(f"   Documento: {doc_path.name}")
    console.print(f"   Chunks: {len(chunks)}")
    console.print(f"   ChromaDB: {CHROMA_DIR}")


if __name__ == "__main__":
    main()
