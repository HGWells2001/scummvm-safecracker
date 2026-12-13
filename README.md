# Safecracker (1997) su ScummVM

Il modulo Safecracker avvia il CD Windows inglese in ScummVM tramite l’interprete Director. Una prova con salvataggi intermedi generati dal gioco ha riprodotto il finale e chiuso ScummVM attraverso la sequenza originale. Restano da verificare la partita integrale dalla nuova partita, le interazioni opzionali e le differenze con Director originale. [Stato del progetto](PROGRESS.md)

## Avvio direttamente dal CD Windows inglese

Nella build aggiornata seleziona in **Aggiungi gioco** la cartella del CD che contiene `sc32inst.exe` e `MEDIA`. Il motore `safecracker:safecracker` riconosce l'edizione inglese e apre il proiettore, il filmato principale e gli Xtras dall'archivio VISE in memoria. Verifica dimensione e CRC dei file estratti. La cartella del CD può essere in sola lettura.

Su Windows, estrai il pacchetto portatile e apri `Avvia-Safecracker-da-CD.cmd`. Il launcher cerca prima la build nella sottocartella `ScummVM-D22-Safecracker-CD`, poi nella build locale di `D:\22\_SCUMMVM_PORTATILE`. Il percorso predefinito del CD è `D:\Giochi scumm\SC`. Se i dati si trovano altrove, trascina la cartella che contiene `sc32inst.exe` e `MEDIA` sul launcher.

Durante l'esplorazione, fai clic sulla manopola **Partial / Full** per alternare la correzione del panorama. **Partial** usa la correzione monodimensionale. **Full** aggiunge la correzione prospettica, più evidente ai bordi quando inclini la visuale. Il gioco mantiene la scelta quando passi a un'altra panoramica. [Patch QuickTime VR](patches/0027-qtvr-partial-warp.patch)

## Motore Safecracker

Il modulo [`engines/safecracker`](engines/safecracker) registra il motore `safecracker` e il gioco `safecracker:safecracker` in ScummVM. Riconosce il CD Windows inglese tramite le firme di `sc_eng.exe` e `SC_DATA/Main_eng.dxr`. Il modulo usa l'interprete Lingo e i decoder del motore Director, collegato staticamente.

Usa `Avvia-Safecracker-Engine.cmd` con l'eseguibile `scummvm-safecracker-engine.exe` e le sue dipendenze nella cartella `Safecracker-Engine`. I dati del gioco vanno nella cartella `Safecracker-ScummVM`. Nelle build con entrambi i motori, l'elenco mostra sia `safecracker:safecracker` sia la voce precedente `director:safecracker`.

## Preparazione facoltativa per build precedenti

Servono Python 3.9 o successivo e una build di ScummVM con Director. Da PowerShell, nella cartella del repository:

```powershell
py -3 .\prepare_safecracker.py 'D:\Giochi scumm\SC' '.\Safecracker-ScummVM'
& 'D:\ScummVM\scummvm.exe' --detect --path="$PWD\Safecracker-ScummVM"
```

Apri `Avvia-Safecracker.cmd`, oppure usa **Aggiungi gioco** in ScummVM e seleziona `Safecracker-ScummVM`. Se ScummVM è in un'altra posizione, passa il percorso di `scummvm.exe` al launcher.

L'edizione verificata è il CD inglese Windows con `sc32inst.exe` da 8.542.183 byte. ScummVM la identifica come `director:safecracker`. Il titolo ha ancora lo stato sperimentale.

## Correzioni per i puzzle

- [Supporto Lingo per `updateLock`](patches/0001-director-updatelock.patch). Il valore è associato al filmato corrente e sospende il ridisegno degli sprite. Il [test Lingo](tests/updatelock-smoke.lingo) verifica stato iniziale, attivazione e rilascio.
- [Posizionamento al fotogramma per i video in pausa](patches/0002-director-paused-video-seek.patch). Gli anelli del lucchetto usano sei fotogrammi QuickTime e avanzano di cinque unità `movieTime` per clic. Director ora mantiene la posizione richiesta quando il filmato è fermo e passa al decoder un timestamp esatto.

Su Windows ho verificato che i tre anelli cambiano simbolo e che si apre il cancello quando raggiungono la combinazione corretta. Ho verificato anche l'avvio normale della build con i dati preparati. Gli enigmi successivi restano da verificare.

### Applicare le patch

Base verificata: ScummVM `2085bcb368c19bc90f0190efcd56b9d58cd7fb5a`. Da una copia pulita dei sorgenti a quella revisione:

```text
git apply /percorso/scummvm-safecracker/patches/0001-director-updatelock.patch
git apply /percorso/scummvm-safecracker/patches/0002-director-paused-video-seek.patch
git apply /percorso/scummvm-safecracker/patches/0003-director-fileio-save-errors.patch
git apply /percorso/scummvm-safecracker/patches/0004-director-qtvr-link-result.patch
git apply /percorso/scummvm-safecracker/patches/0005-director-video-scale-default.patch
git apply /percorso/scummvm-safecracker/patches/0006-director-empty-script-context.patch
git apply /percorso/scummvm-safecracker/patches/0007-director-directsound-looping.patch
git apply /percorso/scummvm-safecracker/patches/0008-director-fileio-dialog-results.patch
git apply /percorso/scummvm-safecracker/patches/0009-director-cast-filename-resolution.patch
git apply /percorso/scummvm-safecracker/patches/0010-director-frame-mouse-down.patch
git apply /percorso/scummvm-safecracker/patches/0011-director-fileio-readchar.patch
git apply /percorso/scummvm-safecracker/patches/0012-director-qtvr-queued-drag.patch
git apply /percorso/scummvm-safecracker/patches/0013-director-qtvr-mouseover-exit.patch
git apply /percorso/scummvm-safecracker/patches/0014-director-reverse-text-glyphs.patch
git apply /percorso/scummvm-safecracker/patches/0015-director-line-position.patch
git apply /percorso/scummvm-safecracker/patches/0016-director-external-cast-text.patch
git apply /percorso/scummvm-safecracker/patches/0017-director-qtvr-movie-lifetime.patch
git apply /percorso/scummvm-safecracker/patches/0018-director-rich-text-alpha.patch
git apply /percorso/scummvm-safecracker/patches/0019-director-clickon-active-sprite.patch
git apply /percorso/scummvm-safecracker/patches/0020-director-snd-null-command.patch
git apply /percorso/scummvm-safecracker/patches/0021-director-video-time-zero.patch
git apply /percorso/scummvm-safecracker/patches/0022-director-d5-video-sprite-type.patch
git apply /percorso/scummvm-safecracker/patches/0023-director-reverse-video-playback.patch
git apply /percorso/scummvm-safecracker/patches/0024-sdl-defer-redraw-until-mode.patch
git apply /percorso/scummvm-safecracker/patches/0025-director-sort-after-setat.patch
git apply /percorso/scummvm-safecracker/patches/0026-director-inventory-scroll.patch
git apply /percorso/scummvm-safecracker/patches/0027-qtvr-partial-warp.patch
```

Copia `engines/safecracker` dal repository nella cartella `engines` del checkout ScummVM. Compila entrambi i motori come statici.

- Con GNU configure, usa `./configure --disable-all-engines --enable-engine=director --enable-engine=safecracker` con la configurazione predefinita dei plugin statici.
- Con Create Project per CMake, genera il progetto con `--cmake --disable-all-engines --enable-engine=director --enable-engine=safecracker`. In fondo al `CMakeLists.txt` generato aggiungi `target_link_libraries(safecracker director)` prima di configurare CMake. Usa il nome di output `scummvm-safecracker-engine.exe` per il launcher Windows.

La build Windows x64 di verifica include Director, SDL2, PNG e zlib. Per gli altri requisiti consulta le [istruzioni di compilazione di ScummVM](https://wiki.scummvm.org/index.php/Compiling_ScummVM).

### Test FileIO su Windows

Esegui `tests\run-fileio-smoke.ps1 -ScummVM <percorso-scummvm.exe>` con una build che includa Director e la patch 0003. Se i dati del tema sono in un'altra cartella, passa `-ExtraPath <cartella>`. Il test usa una directory temporanea isolata con soli dati sintetici e verifica annullamento, scrittura e rilettura e destinazione non scrivibile.

Con `-CD "D:\Giochi scumm\SC"` il test avvia anche il motore Safecracker dal CD e verifica la scrittura e la lettura tramite FileIO Xtra. Con la patch 0011 controlla il ritorno a capo, un carattere esteso della codifica Windows e lo stato separato di fine file. Il test usa un salvataggio sintetico.

Il test dei contesti di script usa due filmati sintetici. Esegui `py -3 tests/run-lctx-smoke.py <percorso-scummvm.exe>` con Director e la patch 0006. Se necessario, aggiungi `--extrapath <cartella>` per i dati di supporto. Con la patch 0009 e `--cd "D:\Giochi scumm\SC"` la prova carica anche il pannello originale dal CD e verifica il collegamento a `MAIN_ENG.CXT`. ScummVM avvia e chiude le prove automaticamente.

### Test DirectSound

Esegui `py -3 tests/run-directsound-smoke.py <percorso-scummvm.exe>` con Director, SDL e la patch 0007. Puoi passare `--extrapath <cartella>` per i dati di supporto. La prova genera un breve WAV sintetico e controlla la durata della riproduzione, l'attivazione e la disattivazione della ripetizione, lo stop e il riuso del canale.

### Test di riapertura e correzione QuickTime VR

Esegui `py -3 -B tests/run-qtvr-lifetime-smoke.py <percorso-scummvm.exe> --cd "D:\Giochi scumm\SC" --extrapath <cartella-supporto>` con una build SDL che include Safecracker e le patch 0017 e 0027. Il test automatico usa due panoramiche del CD e verifica il passaggio da Full a Partial e ritorno su un'istanza, oltre alla riapertura, alla preservazione della panoramica in caso d'errore e alla chiusura ripetuta.

### Test della telefonata iniziale

Con `tests/restore-probe.patch`, esegui `py -3 -B tests/run-phone-probe.py <percorso-scummvm.exe> --cd "D:\Giochi scumm\SC" --extrapath <cartella-supporto>`. La prova seleziona New, risponde al telefono mentre squilla e confronta il tempo di riproduzione nel mixer con la durata del campione sul CD.

### Test del finale

Applica anche `tests/restore-probe.patch` alla build di prova ed esegui `py -3 -B tests/run-ending-probe.py <percorso-scummvm.exe> --cd "D:\Giochi scumm\SC" --extrapath <cartella-supporto> --save <salvataggio-dopo-ULTIM>`. Usa un salvataggio del gioco in R10 al nodo 4 con la videocassetta. Il test attraversa le due ali, seleziona la cassetta scorrendo l’inventario, riproduce il filmato originale, risponde ai clic della sequenza finale e attende la chiusura del processo. Verifica anche l’integrità del salvataggio di ingresso.

### Test Restore dopo Darwin

Per la build di prova applica anche `tests/restore-probe.patch`. Esegui `py -3 -B tests/run-restore-probe.py <percorso-scummvm.exe> --cd "D:\Giochi scumm\SC" --extrapath <cartella-supporto> --save <salvataggio-post-Darwin>` con il salvataggio locale a `R01`, nodo 9, dopo aver raccolto tutte e tre le ricompense. La prova attende il menu originale, invia il clic su Restore e seleziona dalla finestra di dialogo una copia temporanea del salvataggio. Verifica nodo, orientamento, orario, inventario e casseforti risolte, poi termina la sessione di prova.

Con `--check-panorama` la verifica prosegue con un trascinamento e un clic su Darwin. Controlla che la visuale ruoti e che la patch 0018 disegni i glifi del cartello lasciando visibile lo sfondo originale. La cattura dello stage viene salvata nella directory temporanea della prova.

Con `--check-sweeper` la verifica segue gli hotspot originali della reception, avvia il computer e seleziona New Game. Controlla il suono Click nel mixer, il ciclo dei marcatori con il tasto destro, la prima casella scoperta, l’inizializzazione delle dieci mine e l’avanzamento del timer.

Con `--check-key STRONGBX` o `--check-key FILE2` la verifica attraversa le stanze dopo Restore e apre il meccanismo selezionato con la sua chiave. Controlla che l’inventario perda la chiave di apertura, che l’avanzamento salga all’8% e che il successivo clic aggiunga rispettivamente la chiave di R09 o l’indizio per l’orologio.

Con `--check-clock` la prova prosegue da `FILE2`, apre l’ascensore di R18 con il tastierino, sale al secondo piano e risolve l’orologio di R34. Verifica l’avanzamento al 10%, il cifrario e il frammento finale.

Con `--check-keybox` la prova prosegue da `STRONGBX`, usa la chiave appena raccolta per aprire il portachiavi di R09 e verifica l’indizio e le tre chiavi che contiene.

Aggiungi `--check-persistence` a `--check-clock` o `--check-keybox` per tornare alla panoramica, inviare Ctrl+S al gioco e scrivere un nuovo salvataggio nella cartella temporanea. Una seconda esecuzione carica il salvataggio dal menu Restore e confronta nodo, orientamento, avanzamento, lista degli enigmi risolti e inventario.

Con `--check-keysafe` o `--check-liberty`, passa a `--save` il salvataggio successivo a `KEYBOX` in R09, nodo 10, con il 10% e tutte le ricompense. La prima prova usa la chiave del portachiavi in R07. La seconda apre `LIBERTY` in R05 e raccoglie il disco e la chiave.

Con `--check-liberty --check-persistence`, la seconda esecuzione ripristina R05, nodo 9, al 12% con tutte le undici voci dell’inventario.

Con `--check-fridge` e lo stesso salvataggio di R09, la prova raggiunge R21, regola gli indicatori tenendo premuti i pulsanti e verifica la raccolta del blocco e del frammento per T-1001.

Con `--check-keychain`, usa il salvataggio successivo a `LIBERTY` in R05, nodo 9, con il 12% e undici voci. La prova usa il blocco da `FRIDGE` per aprire `BLOCKKEY`, poi inserisce le tre chiavi in `KEYSAFE` e raccoglie le ricompense. Aggiungi `--check-persistence` per verificare anche la partita risultante in R07.

Con `--check-diasafe`, usa il salvataggio di R05 dopo `LIBERTY` o quello di R07 dopo `KEYSAFE`. La prova usa il disco in R06, riproduce l’apertura e raccoglie il frammento. Partendo da R07, aggiungi `--check-persistence` per verificare anche la partita risultante con i tre frammenti uniti.

Con `--check-braille`, usa il salvataggio in R06, nodo 4, dopo `DIASAFE`. La prova gira il quadrante nei due sensi, apre la cassaforte e raccoglie la chiave per R13 e il frammento per la cassaforte finale.

Con `--check-voice --check-persistence`, usa il salvataggio di `BRAILLE` in R07 al nodo 4. La prova prende il dittafono in `LETRTRAY`, riproduce la registrazione in `VOICE`, raccoglie le tre ricompense e ricarica il salvataggio di R11.

Con `--check-keysafe2 --check-persistence`, usa il salvataggio di `VOICE` in R11 al nodo 8. La prova inserisce e ruota le tre chiavi, apre la cassaforte, prende il frammento e ricarica R13. Con `--check-fourdl2 --check-persistence`, usa il salvataggio di R13 al nodo 1 oppure quello di R11. La prova regola i quattro quadranti in R12, raccoglie il frammento e ricarica il risultato.

Con `--check-locker`, usa il salvataggio di R13 per verificare la sovrapposizione delle parti del codice nell’armadietto di R14. `--check-harnesk --check-persistence` parte da R13 oppure R12 dopo `FOURDL2` e salva al nodo 15 di R18. `--check-handdry --check-persistence` usa il salvataggio di R18 e ricarica quello dopo l’apertura in R24.

`--check-clock --check-persistence` accetta anche il salvataggio dopo `HANDDRY` in R24. Da lì entra in ascensore, raggiunge R34 e aggiunge il cifrario e il frammento ai progressi già salvati. `--check-radio --check-persistence` parte dal salvataggio di R34 di questa partita e verifica la sintonia, i frammenti e Restore in R36.

`--check-amiral --check-persistence` usa il salvataggio di R36, gira il quadrante della nave e ricarica R44 dopo la raccolta del frammento. Da quel salvataggio, `--check-piano --check-persistence` riproduce il nastro, suona la melodia e verifica la persistenza del cifrario e del frammento in R46.

`--check-pyramid --check-persistence` parte dal salvataggio del pianoforte in R46. Usa il terzo cifrario tra gli oggetti reali, allinea i livelli, prende le due ricompense e ricarica R49. `tests/lingo-sort-after-setat.lingo` esercita anche l’ordinamento dopo un’assegnazione indicizzata, con un elenco di stringhe e uno numerico.

`--check-blueprint --check-persistence` usa il salvataggio in R55 al nodo 35 dopo la discesa dalla biblioteca. Attraversa il passaggio verso R59, aggiunge la pergamena di `BLUEPRNT.DXR` al fascio e ricarica R59 al nodo 24.

`--check-balance --check-persistence` parte dal salvataggio di R59 con la pergamena. Torna in R55, raggiunge `8KEYSAFE.DXR` e determina la chiave più pesante dal movimento della bilancia nelle due pesate. Raccoglie la chiave e ricarica R58 al nodo 65.

`--check-barrel --check-persistence` parte dalla partita al 59% dopo la bilancia. Raggiunge il barile, rivela il lucchetto e usa la chiave pesante. Raccoglie foto, indizio, bottiglia e monete, poi ricarica R55 al nodo 38.

`--check-head --check-persistence` parte da R49 dopo la piramide con i gettoni di `STRONGBX`. `--check-jukesafe --check-persistence` parte da R18 dopo `HARNESK` e `FOURDL2`. Entrambe le prove usano il gettone richiesto dallo script originale, raccolgono un frammento del codice finale e controllano le quantità rimaste dopo Restore.

`tests/run-cellar-continuation.py` parte dal salvataggio in R21 al nodo 7 dopo il barile. Nella stessa partita risolve `FLOWERS`, `JUKESAFE`, `PASCAL`, `FOURDIAL` e `BGSWITCH` attraverso Save e Restore. Accetta gli stessi percorsi della build, del CD e delle risorse di `run-restore-probe.py`. Con `--output-save` conserva la partita finale di R27 in un nuovo file locale.

`tests/run-final-safe-probe.py` usa gli stessi argomenti e parte da un salvataggio in R52 al nodo 22, con tutti i dodici frammenti. Verifica `FINAL`, `CHESS` e `KEYDISP` nella stessa partita, controllando i tre salvataggi originali. Con `--output-save` conserva il salvataggio in R10 al nodo 7 con la chiave del distributore.

## Riferimenti

- [Tabella di rilevamento Director](https://github.com/scummvm/scummvm/blob/master/engines/director/detection_tables.h)
- [Documentazione di visextract sul formato VISE](https://github.com/emdzej/visextract/tree/main/docs)
