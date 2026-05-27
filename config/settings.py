import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ✅ CHANGE HERE (IMPORTANT)
MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")

INPUT_DIR = os.path.join(BASE_DIR, "data", "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "output")