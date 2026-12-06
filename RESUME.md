# Ripresa

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. La patch 0007 aggiunge la ripetizione DirectSound e il test di durata sui canali.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare `work\sccompile\scummvm-directsound.exe` con le DLL e le risorse della build portatile di `D:\22`. In una nuova partita dal CD, superare il cancello, costeggiare la fontana e salire alla porta. Usare il pannello alla sua sinistra e verificare l'accesso alla reception. Il pulsante Save nel cortile non ha ancora mostrato il selettore. Il suo handler attende prima la fine del suono e poi il rilascio del mouse. Tracciare questi due passaggi e l'ingresso in `saveGame`. Lo script originale offre anche un percorso da tastiera nel frame `MAIN`.
