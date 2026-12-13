# Sviluppo Safecracker

- Usa `D:\Giochi scumm\SC` in sola lettura. Usa directory separate per log, salvataggi di prova e build.
- Il repository contiene il modulo e le patch per Director. Segui il README per la revisione di base e la compilazione statica di entrambi i motori. Il checkout all-engines locale in `D:\22\SCUMMVM-ALL-SRC` va verificato prima di usarlo come base.
- Esegui `py -3 -B -m unittest discover -s tests -v`. Imposta `SAFECRACKER_CD` alla cartella del CD per includere il test VISE reale.
- Esegui `scummvm.exe --detect --path="D:\Giochi scumm\SC"` e avvia `safecracker:safecracker` con un file di configurazione e un percorso dei salvataggi isolati.
- Usa i dati e gli script originali attraverso l'interprete. Registra le differenze osservate e testa ogni regressione attraverso gli ingressi normali del gioco.
- Esegui `tests/run-restore-probe.py` con `--check-keybox --check-persistence` o `--check-clock --check-persistence` e la build strumentata per ripetere Save e Restore dal salvataggio post-Darwin. Per le prove in una finestra Windows, usa `--gfx-mode=opengl` se SurfaceSDL fallisce all’avvio.
- Per il finale usa `tests/run-ending-probe.py` con una build che applica `tests/restore-probe.patch` e una copia del salvataggio in R10 al nodo 4 dopo `ULTIM`. La prova attende il filmato completo e la chiusura del processo dopo il clic nella sequenza `QUIT`.
- Per provare l’avvio con New e la telefonata usa `tests/run-phone-probe.py` con la stessa build strumentata. La prova usa una directory temporanea vuota e confronta la riproduzione nel mixer con il campione del CD.
- Aggiorna i documenti di stato dopo ogni verifica. Pubblica solo codice, test sintetici e documentazione, senza dati del CD, credenziali, log grezzi o salvataggi.
