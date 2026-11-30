"""
Configuration pour IAM
"""

from pathlib import Path

# Chemins
PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASE_DIR = str(PROJECT_ROOT)
DIR = BASE_DIR
MODELS_DIR = str(PROJECT_ROOT / "Models")
DATA_DIR = str(PROJECT_ROOT / "data")

# Modèle
MAIN_MODEL = "Reason"
CORPUS_MAIN = str(Path(DATA_DIR) / "corpus_principal.txt")
CORRECTIONS_FILE = str(Path(DATA_DIR) / "corrections.txt")
MEMORY_FILE = str(Path(DATA_DIR) / "memories.json")
LOG_FILE = str(PROJECT_ROOT / "iam.log")

# Paramètres du modèle
MODEL_PARAMS = {
    "block_size": 256,
    "embedding_dim": 256,
    "num_heads": 8,
    "num_layers": 4,
    "dropout": 0.1,
    "vocab_size": 2048,
    "learning_rate": 5e-4,
    "memory_size": 64,
    "num_reflection_tokens": 4,
    "loss_on_prompt": False,
}

# Paramètres d'entraînement
TRAINING_PARAMS = {
    "convergence_threshold": 0.1,
    "patience": 6,
    "batch_size": 32,
    "eval_interval": 250,
    "max_steps": 6000,
    "eval_iterations": 20
}

GENERATION_PARAMS = {
    "max_new_tokens": 160,
    "temperature": 0.7,
    "top_k": 40,
}

# Paramètres de l'interface
GUI_SETTINGS = {
    "title": "IAM // Neural Interface",
    "geometry": "1120x1000",
    "min_size": (112, 100),
    "font": ("Segoe UI", 10),
    "chat_font": ("Georgia", 11),
    "heading_font": ("Georgia", 22, "bold"),
    "button_font": ("Segoe UI", 10, "bold")
}

# Couleurs
COLORS = {
    "bg": "#17110E",
    "frame": "#281A13",
    "surface": "#38251B",
    "input": "#21160F",
    "text": "#FFF9F3",
    "muted": "#E1D2C5",
    "accent": "#F2A96D",
    "accent_hover": "#FFD0A5",
    "button": "#4A2D20",
    "button_hover": "#68402D",
    "button_disabled": "#645044",
    "button_outline": (
        "#68402D",
        "#68402D",
        "#68402D",
        "#68402D",
        "#68402D",
    ),
    "button_outline_disabled": "#D7BDAA",
    "validate": "#FFD19B",
    "correct": "#E5A087",
    "chat_user": "#FFD0A5",
    "chat_assistant": "#FFF9F3",
    "chat_system": "#E1D2C5"
}

