import os 
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent.parent.parent

DATABASE_URL=f"sqlite:///{BASE_DIR/'bottlecount.db'}"


STORAGE_DIR = BASE_DIR/"storage"/"videos"

print(STORAGE_DIR,"****")