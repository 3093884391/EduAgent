import os


backend_path = os.path.dirname(os.path.dirname(__file__))
from backend.config import get_settings
settings = get_settings()

finetuned = os.path.join(backend_path, settings.finetuned_classifier_path)
print(finetuned)
