# src/io_utils.py
import json
import pathlib
from typing import Dict, List, Iterable

import jsonlines
import pandas as pd

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"


def ensure_dirs() -> None:
    """Crea los directorios data/ y results/ si no existen."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def load_cases_jsonl(path: pathlib.Path) -> List[Dict]:
    """
    Carga casos desde un fichero .jsonl (un objeto JSON por línea).
    Devuelve una lista de dicts.
    """
    cases: List[Dict] = []
    with jsonlines.open(path, mode="r") as reader:
        for obj in reader:
            cases.append(obj)
    return cases


def save_cases_jsonl(path: pathlib.Path, cases: Iterable[Dict]) -> None:
    """
    Guarda una lista/iterable de casos en formato JSONL.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with jsonlines.open(path, mode="w") as writer:
	    for c in cases:
	        writer.write(c)


def append_run_jsonl(path: pathlib.Path, run_record: Dict) -> None:
    """
    Añade un 'run' (ejecución) al fichero JSONL results/runs.jsonl.
    Crea el fichero si no existe.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    # Limpia objetos no serializables (por ejemplo, raw_response grande)
    serializable = json.loads(json.dumps(run_record))
    with jsonlines.open(path, mode="a") as writer:
        writer.write(serializable)


def load_runs_as_dataframe(path: pathlib.Path) -> pd.DataFrame:
    """
    Carga un JSONL de runs en un DataFrame de pandas
    (útil para el notebook de evaluación).
    """
    records: List[Dict] = []
    if not path.exists():
        return pd.DataFrame()
    with jsonlines.open(path, mode="r") as reader:
        for obj in reader:
            records.append(obj)
    return pd.DataFrame(records)
