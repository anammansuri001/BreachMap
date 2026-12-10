"""Shared paths and loaders."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
import os
RESULTS = Path(os.getenv("BREACHMAP_RESULTS", ROOT / "results"))
LABELS = ["Same", "Partial", "Different"]
THEMES = ["notify_regulator", "notify_individuals", "notify_controller", "security_safeguards", "records"]


def load_requirements() -> pd.DataFrame:
    df = pd.read_csv(DATA / "requirements.csv")
    missing = df[df["source_url"].isna() | (df["source_url"].str.strip() == "")]
    if len(missing):
        raise ValueError(f"Rows without an official source_url: {list(missing.req_id)}")
    bad = set(df["theme"]) - set(THEMES)
    if bad:
        raise ValueError(f"Unknown themes: {bad}")
    return df


def req_text(row) -> str:
    """Text used for embeddings and the LLM prompt."""
    return f"{row['plain_summary']} Exact text: {row['duty_text']}"
