# -*- mode: python ; coding: utf-8 -*-
import os
import vgamepad.win.vigem

# vgamepad 依赖的 ViGEmClient 那块要打进包；路径按构建机的安装位置算，不写死某台机器
VIGEM_DIR = os.path.dirname(os.path.abspath(vgamepad.win.vigem.__file__))


a = Analysis(
    ['client.py'],
    pathex=[],
    binaries=[],
    datas=[('icon.ico', '.'), (VIGEM_DIR, 'vgamepad/win/vigem')],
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
    a.binaries,
    a.datas,
    [],
    name='Xpad-joy',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
