from pathlib import Path
import os

# Project base directory
BASE_DIR = Path(__file__).resolve().parent

# Database directory
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(exist_ok=True)

# Flask configuration
class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "movie-vibes-secret-key-2026"
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + str(INSTANCE_DIR / "movie_vibes.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Movie dataset directory
    DATA_DIR = BASE_DIR / "data"

    # Upload configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024