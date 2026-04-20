"""
Pipeline de consultas RAG + Agente Evaluador.

Esto usa RAG porque:

    - Primero recuperamos chunks relevantes del documento.
    - Luego generamos la response usando esos chunks como contexto.
    - Esto evita alucinaciones: el LLM responde basándose en hechos reales.
    - El conocimiento se actualiza re-indexando el documento, sin entrenar.
"""

import os
import json
import sys
from pathlib import Path
from typing import Any
from dotenv import load_dotenv
from openai import AuthenticationError, OpenAI
import chromadb

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from constants import (
    COLLECTION_FAQ_CHUNKS,
    DEFAULT_EMBEDDING_MODEL,
    DEFAULT_LLM_MODEL,
    DEFAULT_TOP_K,
)
from logger import get_logger, console

load_dotenv(ROOT / ".env")
log = get_logger(__name__)

CHROMA_DIR = ROOT / "chroma_db"
OUTPUT_DIR = ROOT / "outputs"

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
LLM_MODEL = os.getenv("LLM_MODEL", DEFAULT_LLM_MODEL)
TOP_K = DEFAULT_TOP_K
_CHROMA_CLIENT: Any | None = None
_CHROMA_COLLECTION: Any | None = None
_OPENAI_CLIENT: OpenAI | None = None
INVALID_API_KEYS = {"", "your-key-here", "your-key*here", "changeme"}


def has_valid_openai_key() -> bool:
    """Valida que OPENAI_API_KEY exista y no sea placeholder."""
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if key and key.lower() not in INVALID_API_KEYS:
        return True

    log.error("OPENAI_API_KEY no está configurada correctamente.")
    log.error("Copiá .env.example a .env y reemplazá OPENAI_API_KEY con una key real.")
    log.error('Luego ejecutá: python src/query.py "Tu pregunta"')
    return False


def get_openai_client() -> OpenAI | None:
    """Inicializa cliente OpenAI solo si hay credenciales válidas."""
    global _OPENAI_CLIENT

    if not has_valid_openai_key():
        return None

    if _OPENAI_CLIENT is None:
        _OPENAI_CLIENT = OpenAI()
    return _OPENAI_CLIENT


def get_chroma_collection() -> Any | None:
    "Inicializa y reutiliza cliente/colección de Chroma."
    global _CHROMA_CLIENT, _CHROMA_COLLECTION

    if _CHROMA_COLLECTION is not None:
        return _CHROMA_COLLECTION

    try:
        if _CHROMA_CLIENT is None:
            _CHROMA_CLIENT = chromadb.PersistentClient(path=str(CHROMA_DIR))
        _CHROMA_COLLECTION = _CHROMA_CLIENT.get_or_create_collection(
            COLLECTION_FAQ_CHUNKS,
        )
    except Exception:
        log.exception("No se pudo inicializar ChromaDB en %s", CHROMA_DIR)
        return None

    return _CHROMA_COLLECTION


def embed_query(question: str) -> list[float]:
    "Convierte la pregunta en embedding"
    client = get_openai_client()
    if client is None:
        return []

    try:
        response = client.embeddings.create(
            input=question,
            model=EMBEDDING_MODEL,
        )
    except AuthenticationError:
        log.error("OpenAI rechazó la autenticación (401). Revisá OPENAI_API_KEY en .env.")
        return []

    return response.data[0].embedding


def search_similar_chunks(query_embedding: list[float], k: int = TOP_K) -> list[dict]:
    "Busca chunks similares a la consulta"
    collection = get_chroma_collection()
    if collection is None:
        return []

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=["distances", "documents"],
    )

    chunks = []

    for i in range(len(results["ids"][0])):
        chunks.append({
            "id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "similarity": round(1 - results["distances"][0][i], 4),
        })

    return chunks


def build_context(chunks: list[dict]) -> str:
    "Construye el contexto a partir de los chunks"
    context_parts = []
    for i, chunk in enumerate(chunks, start=1):
        context_parts.append(f"# {i}\n{chunk['text']}")

    return "\n\n".join(context_parts)


def generate_response(context: str, question: str) -> str | None:
    """Genera la respuesta a la pregunta usando el LLM"""
    client = get_openai_client()
    if client is None:
        return None

    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Eres un asistente de IA que responde preguntas SOLO con el contexto proporcionado. Si no hay suficiente contexto, responde con 'No puedo responder esa pregunta.'",
                },
                {
                    "role": "user",
                    "content": f"Contexto: {context}\n\nPregunta: {question}"
                }
            ]
        )
    except AuthenticationError:
        log.error("OpenAI rechazó la autenticación (401). Revisá OPENAI_API_KEY en .env.")
        return None

    return response.choices[0].message.content


def evaluate_response(question: str, answer: str, chunks: list[dict]) -> dict:
    """
    Agente Evaluador: analiza la calidad de la response RAG.

    Evalúa 3 dimensiones:
      1. Relevancia de chunks: ¿los chunks se relacionan con la question?
      2. Calidad de response: ¿la response usa info de los chunks?
      3. Completitud: ¿la response cubre la question completamente?

    Retorna: {"score": 0-10, "reason": "...explicación detallada..."}
    """
    chunks_text = "\n".join(f"- {c['text'][:200]}" for c in chunks)

    client = get_openai_client()
    if client is None:
        return {"score": 0, "reason": "No se pudo inicializar OpenAI por credenciales inválidas."}

    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Sos un evaluador experto de sistemas RAG. "
                        "Evaluá la calidad de la response en 3 dimensiones:\n"
                        "1. Relevancia de chunks: ¿los fragmentos recuperados son relevantes?\n"
                        "2. Calidad de response: ¿la response usa información de los chunks?\n"
                        "3. Completitud: ¿la response cubre la question completamente?\n\n"
                        "Respondé SOLO con un JSON válido con este formato exacto:\n"
                        '{"score": <entero 0-10>, "reason": "<explicación >=50 caracteres>"}'
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Pregunta del usuario: {question}\n\n"
                        f"Chunks recuperados:\n{chunks_text}\n\n"
                        f"Respuesta generada: {answer}"
                    ),
                },
            ],
            temperature=0,
        )
    except AuthenticationError:
        return {"score": 0, "reason": "OpenAI rechazó la autenticación (401). Revisá OPENAI_API_KEY."}

    try:
        raw = response.choices[0].message.content.strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        evaluation = json.loads(raw)
        return {
            "score": int(evaluation.get("score", 0)),
            "reason": str(evaluation.get("reason", "Sin explicación")),
        }
    except (json.JSONDecodeError, ValueError):
        return {"score": 0, "reason": f"Error al parsear evaluación: {raw[:100]}"}


def query_pipeline(question: str) -> dict:
    """Pipeline: pregunta → embedding → búsqueda → respuesta → evaluación."""
    if not has_valid_openai_key():
        return {
            "user_question": question,
            "system_answer": None,
            "chunks_related": [],
            "evaluation": {
                "score": 0,
                "reason": "OPENAI_API_KEY no configurada correctamente.",
            },
        }

    query_embedding = embed_query(question)
    if not query_embedding:
        return {
            "user_question": question,
            "system_answer": None,
            "chunks_related": [],
            "evaluation": {
                "score": 0,
                "reason": "No se pudo generar embedding. Revisá OPENAI_API_KEY.",
            },
        }

    chunks = search_similar_chunks(query_embedding)
    context = build_context(chunks)
    answer = generate_response(context, question)
    if answer is None:
        return {
            "user_question": question,
            "system_answer": None,
            "chunks_related": [
                {
                    "id": c["id"],
                    "text": c["text"],
                    "similarity": c["similarity"],
                }
                for c in chunks
            ],
            "evaluation": {
                "score": 0,
                "reason": "No se pudo generar respuesta por error de autenticación/configuración.",
            },
        }

    evaluation = evaluate_response(question, answer, chunks)

    return {
        "user_question": question,
        "system_answer": answer,
        "chunks_related": [
            {
                "id": c["id"],
                "text": c["text"],
                "similarity": c["similarity"],
            }
            for c in chunks
        ],
        "evaluation": evaluation,
    }


def main():
    """Ejecuta una consulta desde la línea de comandos."""
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
    else:
        question = input("Pregunta: ").strip()
        if not question:
            log.error("Escribí una question")
            return

    console.print(f"\nProcesando: \"{question}\"\n")
    result = query_pipeline(question)

    console.print(f"[bold]Respuesta:[/bold] {result['system_answer']}\n")
    console.print(
        f"[dim]Chunks recuperados:[/dim] {len(result['chunks_related'])}")
    for c in result["chunks_related"]:
        console.print(
            f"  - [{c['id']}] (sim: {c['similarity']}) {c['text'][:80]}...")
    console.print(
        f"\n[bold]Evaluación:[/bold] {result['evaluation']['score']}/10")
    console.print(f"[dim]Razón:[/dim] {result['evaluation']['reason']}\n")

    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / "last_query.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    log.info(f"JSON guardado en: {output_path}")

    return result


if __name__ == "__main__":
    main()
