@echo off
setlocal
set "SCUMMVM=%~dp0ScummVM-D22-Safecracker-CD\scummvm.exe"
if not exist "%SCUMMVM%" set "SCUMMVM=D:\22\_SCUMMVM_PORTATILE\scummvm.exe"
set "CD_FOLDER=D:\Giochi scumm\SC"
if not exist "%SCUMMVM%" (
    echo Manca la build ScummVM aggiornata.
    exit /b 1
)
if not exist "%CD_FOLDER%\sc32inst.exe" (
    echo Impossibile trovare sc32inst.exe nella cartella del CD.
    exit /b 1
)
"%SCUMMVM%" --path="%CD_FOLDER%" safecracker:safecracker
exit /b %errorlevel%

