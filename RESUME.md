# Ripresa

Il checkpoint QTVR su `origin/main` è `eb00b706d3a0e7fa04b542df46d22779abb056d7`. Questa revisione aggiunge la patch 0005 e la verifica interattiva dell'apertura del cancello dal CD.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare la sessione avviata con `work\sccompile\scummvm-rings.exe`, con il cancello aperto. Attraversare il cortile, verificare il rientro al cancello e proseguire al pannello dell'ingresso. Il pulsante Save nel cortile è stato provato nella build diagnostica precedente e non ha mostrato il selettore. Tracciare il passaggio dal menu interno all'handler FileIO prima di ripetere il test di salvataggio e ripristino.
