"""
BizGPT - Punto de entrada principal
"""
import sys
import os
from pathlib import Path

# Asegurar que el directorio del proyecto esté en el path
BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))

# Crear directorios necesarios
for d in ["models", "data", "vectorstore"]:
    (BASE_DIR / d).mkdir(exist_ok=True)

# Crear __init__.py si no existe
init_file = BASE_DIR / "src" / "__init__.py"
if not init_file.exists():
    init_file.touch()

from src.main import main

if __name__ == "__main__":
    main()
