"""Genera outputs/sample_queries.json con 3+ consultas de ejemplo."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from logger import get_logger
from query import query_pipeline

log = get_logger(__name__)

# Adaptá estas preguntas a tu faq_document.txt
QUESTIONS = [
    "¿Cuál es la política de vacaciones?",
    "¿Cómo puedo reportar un problema técnico?",
    "¿Qué beneficios tiene la empresa para empleados remotos?",
]


def main():
    """Ejecuta preguntas de ejemplo y guarda los resultados en JSON."""
    results = []
    for q in QUESTIONS:
        log.info("Procesando: %s", q)
        result = query_pipeline(q)
        results.append(result)

    output_dir = Path(__file__).resolve().parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "sample_queries.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    log.info("%d consultas guardadas en %s", len(results), output_path)


if __name__ == "__main__":
    main()
