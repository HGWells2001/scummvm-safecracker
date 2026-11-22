@echo off
setlocal
set "SCUMMVM=D:\22\_SCUMMVM_PORTATILE\scummvm.exe"
set "GAME=%~dp0Safecracker-ScummVM"
set "CONFIG=%~dp0Safecracker-D22.ini"
if not exist "%SCUMMVM%" (
    echo ScummVM non trovato in D:\22\_SCUMMVM_PORTATILE.
    exit /b 1
)
if not exist "%GAME%\sc_eng.exe" (
    echo Manca sc_eng.exe nella cartella Safecracker-ScummVM.
    exit /b 1
)
if not exist "%GAME%\SC_DATA\Main_eng.dxr" (
    echo Manca SC_DATA\Main_eng.dxr nella cartella Safecracker-ScummVM.
    exit /b 1
)
"%SCUMMVM%" --config="%CONFIG%" --path="%GAME%" safecracker:safecracker
exit /b %errorlevel%

