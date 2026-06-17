# 🏢 BizGPT — Experto en Modelos de Negocios con IA Local

> Aplicación de escritorio con IA que funciona **100% offline** y aprende de tus PDFs.

---

## 🚀 Instalación Rápida (Windows)

### Paso 1: Instalar Python
Descarga Python 3.10 o superior desde [python.org](https://python.org)
> ⚠️ Marca la opción **"Add Python to PATH"** durante la instalación

### Paso 2: Descargar el código
Descarga este proyecto como ZIP o clona el repositorio.

### Paso 3: Instalar dependencias y compilar
Haz doble clic en `build.bat`  
*(O ejecuta en la terminal: `pip install -r requirements.txt`)*

### Paso 4: Descargar el modelo de IA (requiere internet UNA sola vez)
```bash
python download_model.py
```
Elige el modelo según tu PC:
- **TinyLlama (600 MB)** → Para PCs con 4GB RAM
- **Phi-2 (1.6 GB)** → Para PCs con 8GB RAM  
- **Mistral 7B (4 GB)** → Para PCs con 16GB RAM *(mejor calidad)*

### Paso 5: Ejecutar
```bash
python bizgpt.py
```
O desde el ejecutable: `dist/BizGPT/BizGPT.exe`

---

## 📁 Estructura del Proyecto

```
bizgpt/
├── bizgpt.py              # Punto de entrada
├── bizgpt.spec            # Config de compilación a .exe
├── build.bat              # Script de compilación (Windows)
├── download_model.py      # Descargador de modelos LLM
├── requirements.txt       # Dependencias Python
├── src/
│   ├── main.py            # Interfaz gráfica (PyQt6)
│   ├── ai_engine.py       # Motor de IA (llama-cpp-python)
│   ├── pdf_processor.py   # Extractor de PDFs
│   └── knowledge_base.py  # Base de conocimiento vectorial
├── models/                # Aquí van los modelos .gguf
├── data/                  # Configuración y datos
└── vectorstore/           # Índice vectorial de PDFs
```

---

## 🎯 Funcionalidades

### 💬 Chat Inteligente
- Conversación natural sobre modelos de negocios
- Historial de conversación persistente
- Respuestas contextualizadas con tus PDFs

### 📚 Entrenamiento con PDFs
1. Haz clic en **"Agregar PDFs"**
2. Selecciona libros, reportes o materiales de negocios
3. La IA aprende y usa ese conocimiento en sus respuestas

### 🚀 Frameworks Incluidos
- **Business Model Canvas (BMC)**
- **Value Proposition Canvas**
- **Lean Canvas**
- **Modelo de Ingresos**
- **Blue Ocean Strategy**
- **Jobs To Be Done**

### ⚡ Plantillas Rápidas
Botones predefinidos para análisis instantáneos:
- Canvas BMC
- Análisis FODA
- Propuesta de Valor
- Modelo de Revenue
- Plan de Escalamiento
- Análisis Competitivo

---

## ⚙️ Configuración del Modelo

### Modelos Compatibles (formato GGUF)
Coloca cualquier modelo `.gguf` en la carpeta `models/`

| Modelo | Tamaño | RAM Mínima | Calidad |
|--------|--------|-----------|---------|
| TinyLlama 1.1B Q4 | 600 MB | 4 GB | Básica |
| Phi-2 2.7B Q4 | 1.6 GB | 8 GB | Buena |
| Mistral 7B Q4 | 4 GB | 16 GB | Excelente |
| LLaMA-2 7B Q4 | 4 GB | 16 GB | Excelente |

> **Tip:** Puedes descargar más modelos desde [HuggingFace](https://huggingface.co/TheBloke)
> Busca modelos con formato `GGUF` y cuantización `Q4_K_M`

---

## 🔧 Compilar a .exe

```bash
# En Windows, ejecutar:
build.bat

# O manualmente:
pip install pyinstaller
pyinstaller bizgpt.spec --clean --noconfirm
```

El ejecutable queda en: `dist/BizGPT/BizGPT.exe`

> Para distribuir: comparte **toda la carpeta** `dist/BizGPT/`

---

## 🛠️ Solución de Problemas

**Error: "No se encontraron modelos GGUF"**
→ Ejecuta `python download_model.py` para descargar un modelo

**Error al instalar llama-cpp-python**
→ En Windows puede requerir Visual Studio Build Tools:
```
pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu
```

**La aplicación es lenta**
→ Usa un modelo más pequeño (TinyLlama) o reduce el contexto en Configuración

**Los PDFs no se procesan**
→ Verifica que tengan texto seleccionable (no solo imágenes escaneadas)

---

## 📊 Modo Fallback (sin modelo LLM)

Si no hay modelo instalado, BizGPT funciona con un motor basado en reglas que incluye respuestas detalladas para:
- Business Model Canvas
- Análisis FODA
- Propuesta de Valor
- Modelos de Ingresos
- Análisis Competitivo
- Estrategias de Escalamiento
- Guías para Startups

---

## 📜 Licencia

MIT License — Libre para uso personal y comercial.

---

*Desarrollado con ❤️ para emprendedores que quieren construir negocios extraordinarios*
