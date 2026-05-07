"""Handles the extraction phase of the ETL pipeline (Kaggle download + CSV loading)."""

import os
import shutil
import pandas as pd
import kagglehub
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

base = os.getenv("BASE_PATH")
if not base:
    raise EnvironmentError("BASE_PATH is not set. Add it to your .env file.")


class Extractor:
    """Manages data extraction from local storage and Kaggle datasets."""

    def __init__(self, path: str = "raw_data/"):
        """Sets up base_path from env and resolves the raw data directory."""
        self.base_path = Path(base)
        self.path = self.base_path / path

    def download_kaggle_data(self) -> Path:
        """Downloads the olistbr/brazilian-ecommerce dataset into self.path."""
        src_path = Path(kagglehub.dataset_download("olistbr/brazilian-ecommerce"))
        self.path.mkdir(parents=True, exist_ok=True)

        shutil.copytree(src_path, self.path, dirs_exist_ok=True)
        
        return self.path

    def load_all_files(self, path: str = None) -> list:
        """Loads all CSVs in the given directory (defaults to self.path) into a list of DataFrames."""
        target_dir = Path(path) if path else self.path

        if not target_dir.exists() or not target_dir.is_dir():
            raise NotADirectoryError(f"Invalid directory: {target_dir}")

        csv_files = list(target_dir.glob("*.csv"))

        if not csv_files:
            raise FileNotFoundError(f"No CSV files found in: {target_dir}")

        return [pd.read_csv(f) for f in csv_files]

    def load_one_file(self, file_name: str) -> pd.DataFrame:
        """Loads a single CSV by name from self.path and returns it as a DataFrame."""
        file_path = self.path / file_name

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        return pd.read_csv(file_path)