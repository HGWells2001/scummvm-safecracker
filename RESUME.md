# Ripresa

Il checkpoint di verifica FileIO su `origin/main` è `38d4b288f8608168dd69ef08b0e9aff14e738c7c`. Questa revisione aggiunge la correzione QTVR 0004 e il test interattivo fino al primo piano del lucchetto.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare `work\sccompile\scummvm-qtvr.exe` nel workspace Codex con le DLL e i dati di supporto della build portatile di `D:\22`. Nella sessione con il primo piano del lucchetto, tracciare il mouseUp e il movieTime dello sprite 13. I cast script 101–103 contengono i tre handler e la condizione di apertura. Dopo il cancello, verificare il menu di salvataggio e il ripristino con un percorso isolato.
