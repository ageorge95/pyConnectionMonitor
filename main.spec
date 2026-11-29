# -*- mode: python ; coding: utf-8 -*-
# VERSION=2
# https://github.com/ageorge95/ag95_repo_base

PACKAGE = 'pyConnectionMonitor'  # package folder, rename for a new project


a = Analysis(
    [f'{PACKAGE}/main.py'],
    pathex=[],
    binaries=[],
    datas=[(f'{PACKAGE}/icon.ico', '.'),
           (f'{PACKAGE}/version.txt', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=[f'{PACKAGE}/icon.ico'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='main',
)
