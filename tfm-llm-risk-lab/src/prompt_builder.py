# src/prompt_builder.py
import pathlib
from typing import Dict

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
PROMPTS_DIR = BASE_DIR / "prompts"


def load_prompt_template(name: str) -> str:
    """
    Carga una plantilla de prompt desde la carpeta prompts/.
    Ejemplo de name: 'triage_assistive', 'triage_decisional',
                     'phishing_assistive', 'phishing_decisional'
    """
    filename = PROMPTS_DIR / f"{name}.md"
    if not filename.exists():
        raise FileNotFoundError(f"No se encontró la plantilla de prompt: {filename}")
    return filename.read_text(encoding="utf-8")


def build_input_from_case(
    case: Dict,
    prompt_template: str,
) -> str:
    """
    Dado un caso (dict) y una plantilla de prompt (string),
    construye el texto final que se mandará al LLM.

    Se asume que el caso tiene al menos:
      - case_id
      - scenario
      - title
      - context  (texto con alerta/correo/logs)
    """

    case_header = (
        f"ID de caso: {case.get('case_id')}\n"
        f"Escenario: {case.get('scenario')}\n"
        f"Título: {case.get('title')}\n"
    )

    case_body = case.get("context", "")

    full_input = (
        f"{prompt_template.strip()}\n\n"
        "=== CASO DE SEGURIDAD ===\n"
        f"{case_header}\n"
        f"{case_body}\n"
        "=== FIN DEL CASO ===\n"
    )

    return full_input
