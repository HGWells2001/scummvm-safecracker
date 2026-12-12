# Ripresa

## Partita dopo Darwin

La patch 0016 è verificata su `origin/main` al commit `58ea14dd7aa7b6fcf91cef39667236ff986c1c9f`. In `work\sccompile\darwin-solved-20261208-114338`, il file `safecracker-Untitled game.txtg.txtr.txtb.txtd.txts.txt` contiene la partita salvata dal menu a `R01`, nodo 9, con il 6%, sei voci d’inventario e le casseforti Blue Safe e Darwin risolte. La copia nella directory `work\sccompile\darwin-restore-20261208-114801` ha lo stesso SHA-256. I salvataggi restano in locale.

Avviare `work\sccompile\scummvm-sweeper-sound-release.exe` con le DLL di `D:\22\_SCUMMVM_PORTATILE` nel `PATH` e usare la directory di prova `darwin-restore-20261208-114801` per i salvataggi. Selezionare Restore dal menu principale. La build strumentata `work\sccompile\scummvm-sweeper-flag-probe.exe` supporta `--check-panorama` per il trascinamento e il cartello di Darwin e `--check-sweeper` per il percorso, il ciclo dei marcatori, il timer e il campione Click nel mixer. Il comando è nel README. La correzione audio è verificata su `origin/main` al commit `34285a8454122ba1a7f2734f68f1296f8b88bf9b`. Proseguire con vittoria e ritorno oppure provare le chiavi su `FILE2` e `STRONGBX`.

Le prove `--check-key STRONGBX` e `--check-key FILE2` passano con `work\sccompile\scummvm-retail-reward-probe.exe`. Partono dal salvataggio a `R01` e passano per `R18` e `R27`. La prova di `FILE2` prosegue via il nodo 12 di `R27` e il nodo 11 di `R06`. Le aperture sono pubblicate su `origin/main` al commit `3cab85d8c9760734b512b1ed096dbeccd8664a10`. Le prove estese raccolgono la chiave di R09 o l’indizio per l’orologio.

La build ordinaria `work\sccompile\scummvm-clock-release.exe` incorpora la patch 0021, pubblicata su `origin/main` al commit `b6b25f4748a16342beea6e873d02f550ea0708df`. Le prove da Darwin raggiungono `R34` tramite l’ascensore e `R09` da `STRONGBX` via `R06` e `R07`. La build `work\sccompile\scummvm-progression-persistence-probe.exe` accetta `--check-persistence` insieme alla prova di una delle due stanze.

I salvataggi locali verificati sono `work\sccompile\keybox-hotkey-test-v4rwcrem\safecracker-keybox-checkpoint.txt` per R09 e `work\sccompile\clock-hotkey-test-237cu6rt\safecracker-clock-checkpoint.txt` per R34. Riprendere da una copia del primo per usare le chiavi di R07, R13 e R52. Il secondo permette di riprendere dal piano superiore con il cifrario e il frammento della cassaforte finale. Il progetto rimane incompleto.

Le due prove Save e Restore sono pubblicate e verificate su `origin/main` al commit `060741c260ad6c2fee130917dd810df816f9753e`. La prova visiva con OpenGL ha aperto il salvataggio di R09, raggiunto R08 e mostrato il documento originale di `KEYBOX` selezionando l’indizio dall’inventario.

La build di prova `work\sccompile\scummvm-keysafe-use-probe.exe` usa il salvataggio di R09 per raggiungere `KEYSAFE` e inserire la chiave 20. La variante `--check-liberty` raggiunge R05 con lo stesso salvataggio, apre `LIBERTY` e raccoglie il disco e la chiave. Le prime prove automatiche si fermavano in R09 o R05 perché i trascinamenti a lunghezza fissa oscillavano fra due angoli. I trascinamenti più corti e la rotta via il nodo 1 di R05 consentono di raggiungere entrambi i filmati. Il salvataggio visivo di R14 è `work\sccompile\keybox-visible-20261212-184041\safecracker-keybox-checkpoint.txtvx.txt`. Ripartire da R09 per ottenere anche il blocco da `FRIDGE` e la chiave mancante da `BLOCKKEY`.

Le due prove sono verificate su `origin/main` al commit `6f1c1b22ec4e2ca46ae2af781b7545cf082a1ce8`. Il nuovo salvataggio locale `work\sccompile\liberty-from-keybox-9jvoeihx\safecracker-liberty-checkpoint.txt` conserva R05 al nodo 9, il 12%, il disco e due chiavi di R07. Da qui si può riprendere la stessa partita verso R21.

La build `work\sccompile\scummvm-keychain-rewards.exe` apre `FRIDGE`, `BLOCKKEY` e `KEYSAFE` nella stessa partita. Il salvataggio successivo è `work\sccompile\keychain-from-keybox-u13i9br7\safecracker-keysafe-checkpoint.txt`. Contiene R07 al nodo 13, il 22%, il disco, la pianta della cucina e il frammento `cs1001`. Il 22% include l’incremento duplicato di `BLOCKKEY`. Riprendere da qui per portare il disco a `DIASAFE` in R06.

La regressione `--check-keychain --check-persistence` ha aperto le tre casseforti e ha ricaricato R07 con orientamento e inventario invariati. Il salvataggio di R05 permette una prova più corta di `DIASAFE`. In questa prova la sequenza del disco arriva allo ScoreScript 14, che rimane in attesa di `movieRate = 0` sul canale 2.

La regressione della catena di R07 è verificata su `origin/main` al commit `0c353e503e87174164992c64e7b1de2b11e1d0d0`. La build ordinaria `work\sccompile\scummvm-diasafe-release.exe` incorpora la patch 0022. Con `work\sccompile\scummvm-diasafe-fixed.exe`, la prova `--check-diasafe` ricomincia dal salvataggio in R05 e raccoglie il frammento dopo il filmato di apertura. Il passo successivo è proseguire dalla partita di R07 attraverso `DIASAFE` e andare verso R14.

Il salvataggio di continuazione è `work\sccompile\diasafe-from-keybox-kb_fpkfn\safecracker-diasafe-keysafe-checkpoint.txt` in R06, nodo 4, al 24%. Proviene dalla stessa partita di R07. Restore conserva le dieci voci, il disco risulta consumato e il documento dei frammenti è `cs1101`. La build ordinaria Windows ha caricato una copia e mostra i tre frammenti uniti. La partita visibile è in pausa in R06.

## Prove precedenti

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. Le patch 0007 e 0008 aggiungono la ripetizione DirectSound e correggono l'annullamento dei selettori FileIO sul target Windows. La prova opzionale `-CD` del test FileIO verifica l'API Xtra con un salvataggio sintetico.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Usare `work\sccompile\scummvm-qtvr-drag.exe` con le DLL e le risorse della build portatile di `D:\22`. Save, Restore dai due menu e Pausa sono stati esercitati nella cabina. La build con la patch 0012 ha ripristinato anche la visuale della strada al nodo 5. I due salvataggi di prova sono in `work\sccompile\drag-fixed-20261208-104034`. Il file `safecracker-Untitled game.txtv.txt` contiene la posizione sulla strada.

Le patch fino alla 0013 e il percorso fino alla reception sono verificati su `origin/main` al commit `b2358ac722d0235ec212a31cbd9d6110321e8524`. La build di prova `work\sccompile\scummvm-qtvr-exit.exe` ripristina la navigazione dopo Restore dal menu interno. La partita ha aperto il cancello, ricaricato il nodo 21, superato il tastierino e raggiunto la reception.

Il salvataggio precedente è in `work\sccompile\qtvr-exit-20261208-105927` con il salvataggio `safecracker-Untitled game.txtg.txtr.txtb.txt` di `R01`, nodo 2. La cassaforte blu è risolta e il salvataggio contiene i gettoni e il frammento. Per la prova precedente è stata usata la build `work\sccompile\scummvm-inventory-line.exe`, che rende leggibili e selezionabili le voci con le patch fino alla 0015. Le patch 0014 e 0015 sono verificate su `origin/main` al commit `2f741ac43d4b462c4198709d62f9610efa44e4eb`. Prima della soluzione di Darwin sono stati usati `work\sccompile\scummvm-external-text.exe` e il salvataggio `safecracker-Untitled game.txtg.txtr.txtb.txtd.txt` al nodo 9. Il file è nella cartella indicata da `work\sccompile\cast-text-fixed-current.txt`. La patch 0016 mostra la lista corretta dentro il sottofilmato. Il file `safecracker-Untitled game.txtg.txt` è il salvataggio al nodo 21 subito dopo l’apertura. Le etichette sovrapposte e il widget QuickTime VR rimasto registrato alla riapertura richiedono ancora analisi.
