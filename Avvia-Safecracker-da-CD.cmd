@echo off
setlocal DisableDelayedExpansion
set "SCUMMVM_DIR=%~dp0ScummVM-D22-Safecracker-CD"
if not exist "%SCUMMVM_DIR%\scummvm.exe" set "SCUMMVM_DIR=D:\22\_SCUMMVM_PORTATILE"
set "CD_FOLDER=D:\Giochi scumm\SC"
if not "%~1"=="" set "CD_FOLDER=%~f1"
if "%CD_FOLDER:~-1%"=="\" set "CD_FOLDER=%CD_FOLDER%."
if not exist "%SCUMMVM_DIR%\scummvm.exe" (
    echo Manca la build ScummVM aggiornata.
    exit /b 1
)
if not exist "%CD_FOLDER%\sc32inst.exe" (
    echo Impossibile trovare sc32inst.exe in "%CD_FOLDER%".
    echo Trascina sul launcher la cartella del CD originale inglese.
    exit /b 1
)
if not exist "%CD_FOLDER%\MEDIA\." (
    echo Impossibile trovare la sottocartella MEDIA in "%CD_FOLDER%".
    exit /b 1
)
"%SCUMMVM_DIR%\scummvm.exe" --path="%CD_FOLDER%" --extrapath="%SCUMMVM_DIR%" --themepath="%SCUMMVM_DIR%" safecracker:safecracker
exit /b %errorlevel%

