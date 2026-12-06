# Ripresa

Il checkpoint di apertura del cancello su `origin/main` è `327a223593297a95383e09594dc919b25323a80d`. Questa revisione aggiunge la patch 0006 per i contesti Lingo vuoti e una prova sintetica prima e dopo la correzione.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare `work\sccompile\scummvm-panel.exe` con le DLL e le risorse della build portatile di `D:\22`. In una nuova partita dal CD, superare il cancello, costeggiare la fontana e salire alla porta. Cliccare sul pannello alla sua sinistra e confrontare il log con il precedente errore `Lnam 0`. Il pulsante Save nel cortile non ha ancora mostrato il selettore. Tracciare la chiamata dal menu interno a FileIO.
