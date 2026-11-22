@echo off
setlocal
set "SCUMMVM=%~1"
if not defined SCUMMVM set "SCUMMVM=D:\ScummVM\scummvm.exe"
set "GAME_DIR=%~dp0Safecracker-ScummVM"
if not exist "%SCUMMVM%" (
    echo ScummVM non trovato. Passa il percorso di scummvm.exe come primo argomento.
    exit /b 1
)
if not exist "%GAME_DIR%\SC_DATA\Main_eng.dxr" (
    echo Cartella Safecracker-ScummVM mancante. Esegui prima prepare_safecracker.py.
    exit /b 1
)
"%SCUMMVM%" --path="%GAME_DIR%" director:safecracker
exit /b %errorlevel%

