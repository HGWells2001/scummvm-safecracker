# Ripresa

## Partita dopo Darwin

La patch 0016 è verificata su `origin/main` al commit `58ea14dd7aa7b6fcf91cef39667236ff986c1c9f`. In `work\sccompile\darwin-solved-20261208-114338`, il file `safecracker-Untitled game.txtg.txtr.txtb.txtd.txts.txt` contiene la partita salvata dal menu a `R01`, nodo 9, con il 6%, sei voci d’inventario e le casseforti Blue Safe e Darwin risolte. La copia nella directory `work\sccompile\darwin-restore-20261208-114801` ha lo stesso SHA-256. I salvataggi restano in locale.

Avviare `work\sccompile\scummvm-sweeper-sound-release.exe` con le DLL di `D:\22\_SCUMMVM_PORTATILE` nel `PATH` e usare la directory di prova `darwin-restore-20261208-114801` per i salvataggi. Selezionare Restore dal menu principale. Con `work\sccompile\scummvm-sweeper-sound-probe.exe`, `--check-panorama` verifica il trascinamento e il cartello per Darwin già risolto. La prova `--check-sweeper` verifica il percorso dal nodo 9 fino alla prima casella scoperta e la riproduzione di Click nel mixer. Il comando è nel README. La correzione del primo clic è verificata su `origin/main` al commit `fdf935ace7a46c166c45c20adebc825f6ae7bada`. Proseguire con bandierine e vittoria oppure provare le chiavi su `FILE2` e `STRONGBX`.

Il grafo statico propone il percorso dal nodo 5 della reception attraverso la porta verso `R18`, poi attraverso `R27` fino a `STRONGBX` al nodo 10. Da lì il passaggio a `R06` passa per il nodo 12 di `R27` e il nodo 11 di `R06`. `FILE2` è al nodo 6 di `R06`. Le condizioni di apertura lungo questo percorso restano da verificare in partita.

## Prove precedenti

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. Le patch 0007 e 0008 aggiungono la ripetizione DirectSound e correggono l'annullamento dei selettori FileIO sul target Windows. La prova opzionale `-CD` del test FileIO verifica l'API Xtra con un salvataggio sintetico.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Usare `work\sccompile\scummvm-qtvr-drag.exe` con le DLL e le risorse della build portatile di `D:\22`. Save, Restore dai due menu e Pausa sono stati esercitati nella cabina. La build con la patch 0012 ha ripristinato anche la visuale della strada al nodo 5. I due salvataggi di prova sono in `work\sccompile\drag-fixed-20261208-104034`. Il file `safecracker-Untitled game.txtv.txt` contiene la posizione sulla strada.

Le patch fino alla 0013 e il percorso fino alla reception sono verificati su `origin/main` al commit `b2358ac722d0235ec212a31cbd9d6110321e8524`. La build di prova `work\sccompile\scummvm-qtvr-exit.exe` ripristina la navigazione dopo Restore dal menu interno. La partita ha aperto il cancello, ricaricato il nodo 21, superato il tastierino e raggiunto la reception.

Il salvataggio precedente è in `work\sccompile\qtvr-exit-20261208-105927` con il salvataggio `safecracker-Untitled game.txtg.txtr.txtb.txt` di `R01`, nodo 2. La cassaforte blu è risolta e il salvataggio contiene i gettoni e il frammento. Per la prova precedente è stata usata la build `work\sccompile\scummvm-inventory-line.exe`, che rende leggibili e selezionabili le voci con le patch fino alla 0015. Le patch 0014 e 0015 sono verificate su `origin/main` al commit `2f741ac43d4b462c4198709d62f9610efa44e4eb`. Prima della soluzione di Darwin sono stati usati `work\sccompile\scummvm-external-text.exe` e il salvataggio `safecracker-Untitled game.txtg.txtr.txtb.txtd.txt` al nodo 9. Il file è nella cartella indicata da `work\sccompile\cast-text-fixed-current.txt`. La patch 0016 mostra la lista corretta dentro il sottofilmato. Il file `safecracker-Untitled game.txtg.txt` è il salvataggio al nodo 21 subito dopo l’apertura. Le etichette sovrapposte e il widget QuickTime VR rimasto registrato alla riapertura richiedono ancora analisi.
