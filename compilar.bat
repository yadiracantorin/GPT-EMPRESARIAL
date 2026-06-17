@echo off
REM ========================================================
REM IA Yadira - Script de Compilacion Completo v2
REM Compila + copia modelos + librerias + CUDA automaticamente
REM ========================================================

echo.
echo  ================================================
echo   IA Yadira - Compilacion Automatica Completa
echo  ================================================
echo.

if not exist "bizgpt.spec" (
    echo [ERROR] Ejecuta desde la carpeta bizgpt\
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python -c "import sys; print(sys.prefix)"') do set PYTHON_PATH=%%i
echo  Python detectado en: %PYTHON_PATH%

echo.
echo [1/5] Compilando con PyInstaller...
pyinstaller bizgpt.spec --clean --noconfirm
if %errorlevel% neq 0 ( echo [ERROR] Compilacion fallida & pause & exit /b 1 )
echo  [OK] Compilacion exitosa!

echo.
echo [2/5] Copiando modelos de IA...
if exist "models\*.gguf" (
    if not exist "dist\BizGPT\models" mkdir "dist\BizGPT\models"
    xcopy models dist\BizGPT\models\ /E /I /Y /Q
    echo  [OK] Modelos copiados
) else ( echo  [AVISO] Sin modelos .gguf en models\ )

echo.
echo [3/5] Copiando librerias llama-cpp...
set LLAMA_LIB=%PYTHON_PATH%\Lib\site-packages\llama_cpp\lib
if exist "%LLAMA_LIB%" (
    if not exist "dist\BizGPT\_internal\llama_cpp\lib" mkdir "dist\BizGPT\_internal\llama_cpp\lib"
    xcopy "%LLAMA_LIB%" "dist\BizGPT\_internal\llama_cpp\lib\" /E /I /Y /Q
    echo  [OK] Librerias llama-cpp copiadas
) else ( echo  [AVISO] lib de llama-cpp no encontrada )

echo.
echo [4/5] Copiando soporte GPU NVIDIA...
set LLAMA_PKG=%PYTHON_PATH%\Lib\site-packages\llama_cpp
if exist "%LLAMA_PKG%\*.dll" (
    xcopy "%LLAMA_PKG%\*.dll" "dist\BizGPT\_internal\llama_cpp\" /Y /Q
    echo  [OK] DLLs CUDA copiadas
) else ( echo  [INFO] Sin DLLs CUDA )
if exist "C:\Windows\System32\nvidia-smi.exe" (
    xcopy "C:\Windows\System32\nvidia-smi.exe" "dist\BizGPT\" /Y /Q
    echo  [OK] nvidia-smi copiado
)

echo.
echo [5/5] Verificando...
if exist "dist\BizGPT\BizGPT.exe" ( echo  [OK] BizGPT.exe ) else ( echo  [ERROR] BizGPT.exe no encontrado )
if exist "dist\BizGPT\models" ( echo  [OK] Carpeta models ) else ( echo  [AVISO] Sin modelos )
if exist "dist\BizGPT\_internal\llama_cpp\lib" ( echo  [OK] Librerias llama_cpp ) else ( echo  [ERROR] Sin librerias )

echo.
echo  ================================================
echo   Listo! Ejecutable: dist\BizGPT\BizGPT.exe
echo   Para distribuir: copia toda la carpeta dist\BizGPT\
echo  ================================================
echo.
pause
