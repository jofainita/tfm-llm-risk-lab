# src/llm_client.py
import os
from typing import Literal, Optional
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

# Carga variables de entorno desde .env
load_dotenv()


def get_client() -> OpenAI:
    """Devuelve un cliente de OpenAI inicializado con la API key del entorno."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY no está definida en el entorno/.env")
    return OpenAI(api_key=api_key)


def get_models() -> dict:
    """
    Devuelve los nombres de los modelos a usar en el laboratorio.
    Permite configurar ambos modelos vía variables de entorno.
    """
    primary = os.getenv("OPENAI_MODEL_PRIMARY", "gpt-4.1")
    secondary = os.getenv("OPENAI_MODEL_SECONDARY", "gpt-4.1-mini")
    return {
        "primary": primary,
        "secondary": secondary,
    }


def run_response(
    input_text: str,
    model_key: Literal["primary", "secondary"] = "primary",
    temperature: Optional[float] = None,
) -> dict:
    """
    Lanza una petición al modelo seleccionado y devuelve un dict con:
        - model
        - created_at
        - output_text
        - raw_response (objeto de la API serializable vía .model_dump())
    """
    client = get_client()
    models = get_models()
    model_name = models[model_key]

    if temperature is None:
        try:
            temperature = float(os.getenv("OPENAI_TEMPERATURE", "0.2"))
        except ValueError:
            temperature = 0.2

    resp = client.responses.create(
        model=model_name,
        input=input_text,
        temperature=temperature,
    )

    # resp.output_text es un helper de la SDK que concatena el texto principal
    output_text = resp.output_text

    return {
        "model": model_name,
        "created_at": datetime.utcnow().isoformat() + "Z",
        "output_text": output_text,
        "raw_response": resp.model_dump(),  # por si quieres guardar todo
    }
