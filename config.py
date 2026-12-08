
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

MAX_FILE_SIZE = 5 * 1024 * 1024

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx"
}

DATA_DIR = BASE_DIR / "data"

UPLOAD_DIR = DATA_DIR / "uploads"

PROCESSED_DIR = DATA_DIR / "processed"

for directory in [UPLOAD_DIR, PROCESSED_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
