"""
Script para descargar el modelo LLM para uso offline.
Ejecutar UNA VEZ con internet, luego funciona sin conexión.
"""

import os
import sys
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).parent
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(exist_ok=True)

# Modelos disponibles (de menor a mayor calidad/tamaño)
MODELS = {
    "1": {
        "name": "TinyLlama 1.1B (600MB) - Rápido, bueno para PCs básicas",
        "url": "https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
        "filename": "tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
        "size_mb": 600
    },
    "2": {
        "name": "Phi-2 2.7B (1.6GB) - Balanceado, buena calidad",
        "url": "https://huggingface.co/TheBloke/phi-2-GGUF/resolve/main/phi-2.Q4_K_M.gguf",
        "filename": "phi-2.Q4_K_M.gguf",
        "size_mb": 1600
    },
    "3": {
        "name": "Mistral 7B (4GB) - Alta calidad, requiere 8GB+ RAM",
        "url": "https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF/resolve/main/mistral-7b-instruct-v0.2.Q4_K_M.gguf",
        "filename": "mistral-7b-instruct-v0.2.Q4_K_M.gguf",
        "size_mb": 4370
    },
}


def download_progress(count, block_size, total_size):
    """Muestra progreso de descarga"""
    if total_size > 0:
        percent = int(count * block_size * 100 / total_size)
        percent = min(percent, 100)
        downloaded_mb = count * block_size / (1024 * 1024)
        total_mb = total_size / (1024 * 1024)
        bar = "█" * (percent // 5) + "░" * (20 - percent // 5)
        print(f"\r  [{bar}] {percent}% ({downloaded_mb:.0f}/{total_mb:.0f} MB)", end="", flush=True)


def main():
    print("=" * 60)
    print("  BizGPT - Descargador de Modelos LLM")
    print("=" * 60)
    print()
    print("Selecciona el modelo a descargar:")
    print()
    for key, model in MODELS.items():
        dest = MODELS_DIR / model["filename"]
        status = "✅ INSTALADO" if dest.exists() else f"~{model['size_mb']} MB"
        print(f"  [{key}] {model['name']} [{status}]")

    print()
    choice = input("Ingresa el número del modelo (1/2/3) o 'q' para salir: ").strip()

    if choice.lower() == 'q':
        print("Saliendo...")
        return

    if choice not in MODELS:
        print("Opción inválida")
        return

    model = MODELS[choice]
    dest_path = MODELS_DIR / model["filename"]

    if dest_path.exists():
        print(f"\n⚠️  El modelo ya está descargado en: {dest_path}")
        overwrite = input("¿Descargar nuevamente? (s/n): ").strip().lower()
        if overwrite != 's':
            print("Cancelado.")
            return

    print(f"\nDescargando: {model['name']}")
    print(f"Destino: {dest_path}")
    print(f"Tamaño aproximado: {model['size_mb']} MB")
    print()
    print("⏳ Iniciando descarga...")

    try:
        urllib.request.urlretrieve(model["url"], dest_path, reporthook=download_progress)
        print(f"\n\n✅ Modelo descargado exitosamente!")
        print(f"📁 Ubicación: {dest_path}")
        print("\n🚀 Ahora puedes usar BizGPT completamente offline.")
    except KeyboardInterrupt:
        print("\n\n⏹ Descarga cancelada.")
        if dest_path.exists():
            dest_path.unlink()
    except Exception as e:
        print(f"\n\n❌ Error durante la descarga: {e}")
        print("Verifica tu conexión a internet e intenta nuevamente.")


if __name__ == "__main__":
    main()
