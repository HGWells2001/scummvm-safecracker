# Ripresa

La patch 0006 e la prova sul pannello originale sono su `origin/main` al commit `0293e9cf3a67d3240bc658d961d8556984122129`. Le patch 0007 e 0008 aggiungono la ripetizione DirectSound e correggono l'annullamento dei selettori FileIO sul target Windows. La prova opzionale `-CD` del test FileIO verifica l'API Xtra con un salvataggio sintetico.

Il rilevamento e l'introduzione dal CD funzionano nella build portatile Windows. Il test di estrazione VISE sul CD e i quattro casi sintetici sono passati. La verifica end-to-end rimane aperta.

Alla ripresa, usare `work\sccompile\scummvm-frame-mouse.exe` con le DLL e le risorse della build portatile di `D:\22`. La patch 0010 consente al pulsante Save del menu interno di scrivere un file di partita. Riprodurre Restore nella cabina e verificare il tipo restituito da `readChar` alla fine della sezione degli enigmi. Il file di prova è nella directory locale `work\sccompile\play-fixed-20261208-102517`. In una nuova partita dal CD, superare il cancello, costeggiare la fontana e salire alla porta. Il pannello isolato con la patch 0009 carica il cast previsto e mantiene il fotogramma 7. Usare il pannello a sinistra della porta durante la partita e verificare l'accesso alla reception.
