import os
import logging
from typing import List




def setup_logger(name: str = "rag") -> logging.Logger:
logger = logging.getLogger(name)
if not logger.handlers:
h = logging.StreamHandler()
fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
h.setFormatter(fmt)
logger.addHandler(h)
logger.setLevel(logging.INFO)
return logger




def ensure_dir(path: str) -> None:
os.makedirs(path, exist_ok=True)




def list_docs(folder: str) -> List[str]:
files = []
for entry in os.listdir(folder):
p = os.path.join(folder, entry)
if os.path.isfile(p):
files.append(p)
return files