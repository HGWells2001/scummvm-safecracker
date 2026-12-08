# Ripresa

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. Le patch 0007 e 0008 aggiungono la ripetizione DirectSound e correggono l'annullamento dei selettori FileIO sul target Windows. La prova opzionale `-CD` del test FileIO verifica l'API Xtra con un salvataggio sintetico.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Usare `work\sccompile\scummvm-qtvr-drag.exe` con le DLL e le risorse della build portatile di `D:\22`. Save, Restore dai due menu e Pausa sono stati esercitati nella cabina. La build con la patch 0012 ha ripristinato anche la visuale della strada al nodo 5. I due salvataggi di prova sono in `work\sccompile\drag-fixed-20261208-104034`. Il file `safecracker-Untitled game.txtv.txt` contiene la posizione sulla strada.

Le patch fino alla 0013 sono verificate su `origin/main` al commit `8cfe2c76b48c14101ef7f2dacca785690dfb80c5`. La build di prova `work\sccompile\scummvm-qtvr-exit.exe` ripristina la navigazione dopo Restore dal menu interno. La partita ha aperto il cancello, ricaricato il nodo 21, superato il tastierino e raggiunto la reception.

Riprendere da `work\sccompile\qtvr-exit-20261208-105927` con il salvataggio `safecracker-Untitled game.txtg.txtr.txt` di `R01`, nodo 17. Verificare i tre filmati interattivi della reception. Il file `safecracker-Untitled game.txtg.txt` è il salvataggio al nodo 21 subito dopo l’apertura. Le etichette sovrapposte e il widget QuickTime VR rimasto registrato alla riapertura richiedono ancora analisi.
