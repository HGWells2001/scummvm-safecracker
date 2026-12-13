@echo off
setlocal
set "SCUMMVM_DIR=%~dp0ScummVM-D22-Safecracker-CD"
if not exist "%SCUMMVM_DIR%\scummvm.exe" set "SCUMMVM_DIR=D:\22\_SCUMMVM_PORTATILE"
set "CD_FOLDER=D:\Giochi scumm\SC"
if not exist "%SCUMMVM_DIR%\scummvm.exe" (
    echo Manca la build ScummVM aggiornata.
    exit /b 1
)
if not exist "%CD_FOLDER%\sc32inst.exe" (
    echo Impossibile trovare sc32inst.exe nella cartella del CD.
    exit /b 1
)
"%SCUMMVM_DIR%\scummvm.exe" --path="%CD_FOLDER%" --extrapath="%SCUMMVM_DIR%" --themepath="%SCUMMVM_DIR%" safecracker:safecracker
exit /b %errorlevel%

