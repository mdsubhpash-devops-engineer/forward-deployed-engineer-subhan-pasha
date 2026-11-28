' | Set-Content redteam\__init__.py -Encoding UTF8

# --- main.py ---
@'
from redteam.evaluator import evaluate
if __name__ == "__main__":
    evaluate()
