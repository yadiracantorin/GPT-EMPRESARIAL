# -*- mode: python ; coding: utf-8 -*-
# BizGPT - Especificación de compilación para PyInstaller
# Uso: pyinstaller bizgpt.spec

import sys
from pathlib import Path

block_cipher = None

# Recolectar datos de sentence-transformers si está instalado
datas = [
    ('src', 'src'),
    ('data', 'data'),
]

# Añadir modelos si existen
models_dir = Path('models')
if models_dir.exists():
    datas.append(('models', 'models'))

# Intentar añadir datos de sentence-transformers
try:
    import sentence_transformers
    st_path = Path(sentence_transformers.__file__).parent
    datas.append((str(st_path), 'sentence_transformers'))
except ImportError:
    pass

a = Analysis(
    ['bizgpt.py'],
    pathex=['.'],
    binaries=[],
    datas=datas,
    hiddenimports=[
        'PyQt6.QtCore',
        'PyQt6.QtGui',
        'PyQt6.QtWidgets',
        'PyPDF2',
        'pypdf',
        'pdfplumber',
        'llama_cpp',
        'sentence_transformers',
        'transformers',
        'torch',
        'numpy',
        'sklearn',
        'psutil',
        'pickle',
        'json',
        're',
        'math',
        'collections',
        'threading',
        'pathlib',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'IPython',
        'jupyter',
        'notebook',
        'scipy',
        'pandas',
        'PIL',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='BizGPT',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,  # Sin ventana de consola
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Aquí puedes poner: icon='assets/icon.ico'
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='BizGPT',
)
