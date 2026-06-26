import logging
import os

from src.constant.training_pipeline import ARTIFACT_DIR, LOG_DIR, LOG_FILE, PIPELINE_NAME

try:
    from from_root import from_root
    root_dir = from_root()
except Exception:
    # Safe relative directory fallback
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

logs_path = os.path.join(root_dir, PIPELINE_NAME, ARTIFACT_DIR, LOG_DIR)

os.makedirs(logs_path, exist_ok=True)

LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s",
    level=logging.DEBUG,
)
