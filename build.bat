@echo off
REM ========================================================
REM BizGPT - Script de Compilación a .exe
REM Ejecutar en Windows con Python instalado
REM ========================================================

echo.
echo  ██████╗ ██╗███████╗ ██████╗ ██████╗ ██████╗ ████████╗
echo  ██╔══██╗██║╚══███╔╝██╔════╝ ██╔══██╗██╔══██╗╚══██╔══╝
echo  ██████╔╝██║  ███╔╝ ██║  ███╗██████╔╝██████╔╝   ██║   
echo  ██╔══██╗██║ ███╔╝  ██║   ██║██╔═══╝ ██╔══██╗   ██║   
echo  ██████╔╝██║███████╗╚██████╔╝██║     ██║  ██║   ██║   
echo  ╚═════╝ ╚═╝╚══════╝ ╚═════╝ ╚═╝     ╚═╝  ╚═╝   ╚═╝   
echo.
echo  Compilador de BizGPT - Experto en Modelos de Negocios
echo  ======================================================
echo.

REM Verificar Python
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no encontrado. Instala Python 3.10+ desde python.org
    pause
    exit /b 1
)

echo [1/5] Actualizando pip...
python -m pip install --upgrade pip

echo.
echo [2/5] Instalando dependencias base...
pip install PyQt6 PyPDF2 pypdf pdfplumber psutil pyinstaller

echo.
echo [3/5] Instalando motor de IA (llama-cpp-python)...
echo     Esto puede tomar varios minutos...
pip install llama-cpp-python

echo.
echo [4/5] Instalando busqueda semantica (opcional)...
pip install sentence-transformers

echo.
echo [5/5] Compilando a ejecutable .exe...
pyinstaller bizgpt.spec --clean --noconfirm

echo.
if exist "dist\BizGPT\BizGPT.exe" (
    echo  [OK] Compilacion exitosa!
    echo.
    echo  Ejecutable: dist\BizGPT\BizGPT.exe
    echo.
    echo  Para distribuir, comparte toda la carpeta dist\BizGPT\
    echo  El archivo BizGPT.exe es el punto de entrada.
    echo.
    echo  NOTA: Para uso offline con IA, coloca un modelo .gguf
    echo        en la carpeta models\ antes de ejecutar.
    echo        Recomendado: tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf
) else (
    echo  [ERROR] La compilacion fallo. Revisa los errores arriba.
)

echo.
pause
