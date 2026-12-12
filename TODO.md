# Lavoro aperto

1. Proseguire dalla partita salvata davanti a `KEYSAFE` dopo l’apertura. Verificare l’uso del disco in R06, il frammento in R14, le chiavi di R13 e R52 e il cifrario. Verificare gettoni e indizio di `STRONGBX`. Completare la verifica di `SWEEPER` con vittoria, uscita e gli altri effetti sonori. Riprovare la telefonata della cabina e il ritorno al cancello o al portone dopo la soluzione.
2. Ripetere la verifica di salvataggio degli enigmi e degli oggetti con casseforti e stati intermedi diversi da `BLUESAFE` e `DARWIN`. Con la patch 0018 riprovare il ridisegno delle etichette sui cambi di scena e durante Pausa.
3. Collegare filmati, cast e handler al grafo delle stanze e compilare la matrice di tutti gli enigmi.
4. Verificare audio, filmati, puntatori, menu, pausa e transizioni durante una partita normale.
5. Correggere le lacune di compatibilità con regressioni mirate, ricompilare su Windows e completare una partita fino al finale.
6. Riprodurre il guasto di avvio Windows `SDL_BlitSurface failed: Parameter 'src' is invalid!` osservato con `--gfx-mode=surfacesdl` prima del gioco. La verifica nella finestra di ScummVM è riuscita con `--gfx-mode=opengl`.
7. Confrontare con Director originale le due esecuzioni dello ScoreScript 5 di `BLOCKKEY` dopo Use. Il contatore passa dal 16% al 20% nella build provata.
8. Verificare l’arresto del filmato di apertura di `DIASAFE` in R06. Dal salvataggio di R05, Use e i tre pulsanti portano allo ScoreScript 14. Il ciclo che attende `movieRate = 0` sul canale 2 resta attivo.
