# Ripresa

Il checkpoint della patch 0006 su `origin/main` è `653fd65aafe0d8c925f4fcefcdc7b3865f35f1d1`. Questa revisione aggiunge una prova mirata del pannello originale e conferma l'origine dell'errore durante il ricollegamento del cast.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare `work\sccompile\scummvm-panel.exe` con le DLL e le risorse della build portatile di `D:\22`. In una nuova partita dal CD, superare il cancello, costeggiare la fontana e salire alla porta. Usare il pannello alla sua sinistra e verificare l'accesso alla reception. Il pulsante Save nel cortile non ha ancora mostrato il selettore. Tracciare la chiamata dal menu interno a FileIO.
