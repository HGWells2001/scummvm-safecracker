@echo off
setlocal
set "BUILD=%~dp0Safecracker-Engine"
set "GAME=%~dp0Safecracker-ScummVM"
if not exist "%BUILD%\scummvm-safecracker-engine.exe" (
    echo Eseguibile del motore Safecracker mancante.
    exit /b 1
)
if not exist "%GAME%\SC_DATA\Main_eng.dxr" (
    echo Cartella Safecracker-ScummVM mancante.
    exit /b 1
)
"%BUILD%\scummvm-safecracker-engine.exe" --config="%BUILD%\safecracker.ini" --extrapath="%BUILD%" --path="%GAME%" safecracker:safecracker
exit /b %errorlevel%

