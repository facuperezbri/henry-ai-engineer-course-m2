# FAQ RAG Bot

Sistema de preguntas frecuentes (FAQ) basado en Retrieval-Augmented Generation (RAG).
Toma un documento de texto plano como base de conocimiento, lo segmenta en chunks,
genera embeddings con OpenAI, y responde preguntas usando contexto recuperado por
similitud vectorial. Incluye un agente evaluador que analiza la calidad de cada response.

## Setup

### Requisitos

- Python 3.11+
- Cuenta de OpenAI con API key

### Instalación

\`\`\`bash
git clone https://github.com/tu-usuario/faq-rag-bot.git
cd faq-rag-bot
uv sync
source .venv/bin/activate
\`\`\`

### Configuración

\`\`\`bash
cp .env.example .env

# Editá .env y agregá tu API key:

# OPENAI_API_KEY=sk-...

\`\`\`

## Uso

### 1. Indexar el documento

\`\`\`bash
python src/build_index.py
\`\`\`

### 2. Hacer una consulta

\`\`\`bash
python src/query.py "¿Cuál es la política de vacaciones?"
\`\`\`

### Ejemplo de salida (JSON)

\`\`\`json
{
"user_question": "¿Cuál es la política de vacaciones?",
"system_answer": "Según el documento, la política de vacaciones ...",
"chunks_related": [
{"id": "chunk_3", "text": "...", "similarity": 0.89}
],
"evaluation": {"score": 8, "reason": "Responde usando 3 chunks relevantes..."}
}
\`\`\`

## Estructura del proyecto

| Archivo                     | Descripción                                                     |
| --------------------------- | --------------------------------------------------------------- |
| data/faq_document.txt       | Documento fuente (FAQ >1000 palabras)                           |
| src/build_index.py          | Pipeline de indexación (carga → chunks → embeddings → ChromaDB) |
| src/query.py                | Pipeline de consultas RAG + agente evaluador                    |
| src/generate_samples.py     | Generador de las 3 consultas de ejemplo                         |
| outputs/sample_queries.json | Salidas de ejemplo con formato JSON                             |

## Decisiones técnicas

### Estrategia de chunking

RecursiveCharacterTextSplitter con chunk_size=400 y overlap=50.
Se eligió tamaño fijo con solapamiento porque es predecible, reproduce
results consistentes, y el overlap evita perder contexto entre chunks.

### Método de búsqueda vectorial

k-Nearest Neighbors (k-NN) con similitud coseno, implementado por ChromaDB
usando el algoritmo HNSW. Se eligió k-NN porque para colecciones de <100K
documentos ofrece results exactos con latencia baja (~ms).
