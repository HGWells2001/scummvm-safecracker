# Ripresa

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. Le patch 0007 e 0008 aggiungono la ripetizione DirectSound e correggono l'annullamento dei selettori FileIO sul target Windows. La prova opzionale `-CD` del test FileIO verifica l'API Xtra con un salvataggio sintetico.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Usare `work\sccompile\scummvm-qtvr-drag.exe` con le DLL e le risorse della build portatile di `D:\22`. Save, Restore dai due menu e Pausa sono stati esercitati nella cabina. La build con la patch 0012 ha ripristinato anche la visuale della strada al nodo 5. I due salvataggi di prova sono in `work\sccompile\drag-fixed-20261208-104034`. Il file `safecracker-Untitled game.txtv.txt` contiene la posizione sulla strada.

La patch 0012 è verificata su `origin/main` al commit `53e7db1b8fd57860d9e7ffda5a837643c93ead90`. La build di prova `work\sccompile\scummvm-qtvr-exit.exe` con la patch 0013 ripristina la navigazione dopo Restore dal menu interno. La gestione del vecchio widget resta da esaminare. Proseguire dal nodo 5 verso il nodo 2, attraversare la strada, superare il cancello, costeggiare la fontana e salire alla porta. Il pannello isolato con la patch 0009 mantiene il fotogramma 7. Usare il pannello durante la partita e verificare l'accesso alla reception. Salvare dopo l'apertura del cancello e controllare il ripristino dello stato e della posizione. Tracciare il ridisegno dello sprite 32 per la sovrapposizione delle etichette di scena e di stato.
