# Formati e comportamento osservati

## CD Windows inglese

La scansione ricorsiva di `D:\Giochi scumm\SC` ha contato 295 MOV, 56 DXR, 2 CXT, 220 AIF, 7 WAV, 3 EXE e 2 DOC. `MEDIA` contiene i filmati per stanza, `AMBIENT`, `DOORS`, `MOVIES`, `OBJECTS`, `SOUNDS`, l'introduzione e i cast condivisi.

L'installer da 8.542.183 byte ha SHA-256 `05a1d10cfa8899d49c22ff7e481718f49e7e39559c04f41849887a0ee8d38bdd`. REA ha confermato il percorso, l'hash e la presenza di tre risorse PE. Il catalogo VISE si individua attraverso il footer `ESIV` e l'offset di segmento little-endian. I record del catalogo specificano la dimensione finale, la dimensione compressa, il numero di segmento e l'offset relativo. I dati usano DEFLATE raw con i byte scambiati a coppie. Il test sul CD ha decodificato dieci membri e verificato le rispettive dimensioni e CRC-32.

## Runtime Director

Il modulo Safecracker monta i membri VISE come archivio di ScummVM e delega l'esecuzione a Director 5.01, che interpreta gli script Lingo e apre cast e filmati dai dati originali. Gli Xtras sono membri dell'archivio. Il loro caricamento come risorse è distinto dal supporto alle loro API nell'interprete di ScummVM.

Le patch esistenti gestiscono `updateLock` e il seek dei video in pausa. La documentazione precedente descrive sei fotogrammi QuickTime per anello, con incrementi di cinque unità Lingo `movieTime`. Il seek esatto evita di ricadere nel fotogramma precedente e il canale in pausa conserva il tempo richiesto dallo script.

Restano da ricostruire il grafo degli eventi, le variabili persistenti, le dipendenze fra enigmi e i percorsi di salvataggio. I nomi delle directory e dei file multimediali, da soli, non stabiliscono questi comportamenti.

Nel test dal CD, Director ha segnalato lo Xtra `svcoi` come non implementato, diversi parent script come non gestiti e un tentativo fallito di aprire `B:\MEDIA\SOUNDS\nullSound`. L'introduzione, il menu e il sollevamento della cornetta sono comunque osservati. Serve identificare gli handler chiamanti prima di attribuire a questi avvisi un problema di progressione.

## Cabina e salvataggi

Il dump locale di Director associa gli hotspot della stanza iniziale al MovieScript 50 del filmato principale. Il MovieScript 8 distingue l'aggancio, lo squillo e il sollevamento della cornetta. La riproduzione del messaggio vocale dipende dallo stato dello squillo al momento del sollevamento. Il nodo con la cornetta sollevata ha un hotspot separato per riagganciare e tornare al nodo panoramico iniziale.

Lo ScoreScript 19 controlla i pulsanti del menu interno tramite lo stato del mouse nel ciclo dei fotogrammi. Il MovieScript 18 usa FileIO per serializzare e ripristinare la scena, il nodo panoramico, gli angoli, l'inventario, il tempo, la percentuale e l'elenco degli enigmi risolti. La patch FileIO interviene sul confine fra lo script e il gestore salvataggi di ScummVM. I dump dei filmati restano nella directory di prova locale.

## Collegamenti QTVR

Il MovieScript 4 del cast condiviso chiama `QTVRMouseOver`. Un risultato `jump` attiva l'aggiornamento della bussola e dell'indicatore della scena. Nella build precedente, l'indicatore restava su `phonebox` anche dopo l'uscita dalla cabina e l'attraversamento della strada. Nel codice di Director, `QTVRMouseDown` registrava il cambio di nodo ma dava precedenza al tipo dell'hotspot quando il decoder ne conservava uno. La patch 0004 dà precedenza al salto completato e mantiene il formato preesistente del risultato.

Per riprodurre la verifica, avviare una partita dal CD, trascinare la panoramica verso la porta a vetri, aprirla e cliccare sul passaggio verso il marciapiede. Avanzare verso le strisce pedonali e attraversare. Verificare che l'indicatore della scena segua i nodi osservati. Proseguire sul lato della villa fino al cancello.
