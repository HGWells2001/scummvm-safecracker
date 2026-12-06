# Stato del motore

**Incompleto.** La build locale Windows ScummVM 2026.3.1git ha rilevato il CD originale come `safecracker:safecracker`. Dal CD ha riprodotto il filmato di apertura, mostrato il menu principale e caricato la cabina telefonica con **New**. Un clic sul corpo del telefono ha sollevato la cornetta. Il menu interno si è aperto e chiuso.

- Il modulo monta in memoria dieci membri dell'installer VISE e usa il runtime Director per i dati del gioco.
- I cinque test del parser Python sono passati con `SAFECRACKER_CD` impostato, inclusa la decodifica degli effettivi dieci membri. La prova Windows dal CD copre invece l'ingresso normale nel motore C++.
- Le patch Director per il lucchetto sono già presenti. Il README documenta una verifica precedente con dati preparati. Per le verifiche di progressione si veda `PUZZLE_STATUS.md`.
- Il tentativo di salvataggio nella cabina non ha prodotto un file nel percorso di prova. Restano da verificare i prerequisiti del comando nella scena e il caricamento.
- La patch Director 0003 fa restituire un errore a FileIO quando il selettore di salvataggio è stato annullato e gestisce gli errori di apertura e scrittura del file. La build completa Windows è stata ricollegata con il nuovo oggetto FileIO e ha rilevato il CD. Il test Lingo ha verificato l'annullamento, un salvataggio e la rilettura del contenuto e il rifiuto di una destinazione non scrivibile. Il salvataggio e il caricamento dal menu di Safecracker restano da verificare.
