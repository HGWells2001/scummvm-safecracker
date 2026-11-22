@echo off
setlocal
set "BUILD=%~dp0Safecracker-Director"
set "GAME=%~dp0Safecracker-ScummVM"
if not exist "%BUILD%\scummvm-safecracker.exe" (
    echo Build sperimentale Director mancante.
    exit /b 1
)
if not exist "%GAME%\SC_DATA\Main_eng.dxr" (
    echo Cartella Safecracker-ScummVM mancante.
    exit /b 1
)
"%BUILD%\scummvm-safecracker.exe" --config="%BUILD%\safecracker.ini" --extrapath="%BUILD%" --path="%GAME%" director:safecracker
exit /b %errorlevel%

