# Safecracker (1997) su ScummVM

Preparazione del CD Windows inglese per il motore Director già incluso in ScummVM. Lo script legge `sc32inst.exe`, controlla l'integrità di ciascun file estratto e copia la cartella `MEDIA` in una nuova directory. Il repository contiene lo script e il launcher. I dati del gioco si ricavano dal proprio CD.

## Preparazione

Servono Python 3.9 o successivo e una build di ScummVM con Director. Da PowerShell, nella cartella del repository:

```powershell
py -3 .\prepare_safecracker.py 'D:\Giochi scumm\SC' '.\Safecracker-ScummVM'
& 'D:\ScummVM\scummvm.exe' --detect --path="$PWD\Safecracker-ScummVM"
```

Apri `Avvia-Safecracker.cmd`, oppure usa **Aggiungi gioco** in ScummVM e seleziona `Safecracker-ScummVM`. Se ScummVM è in un'altra posizione, passa il percorso di `scummvm.exe` al launcher.

La versione verificata è il CD inglese Windows con `sc32inst.exe` da 8.542.183 byte. ScummVM 2026.3.0 identifica il gioco come `director:safecracker`. Ho verificato il filmato introduttivo, il menu e l'avvio di una nuova partita fino alla cabina telefonica. ScummVM indica il titolo come sperimentale. Nella prova iniziale il panorama viene visualizzato, ma la navigazione oltre la cabina e i salvataggi restano da verificare. Durante il gioco la build 2026.3.0 segnala avvisi relativi a `updateLock`.

## Riferimenti

- [Tabella di rilevamento Director](https://github.com/scummvm/scummvm/blob/master/engines/director/detection_tables.h)
- [Documentazione di visextract sul formato VISE](https://github.com/emdzej/visextract/tree/main/docs)
