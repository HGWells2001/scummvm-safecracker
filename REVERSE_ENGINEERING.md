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

Nel fotogramma 48, la traccia del clic su Save registra pressione e rilascio dentro lo sprite 3 prima della successiva esecuzione di `exitFrame`. Il polling restituiva 0 e l'handler non raggiungeva `saveGame`. La patch 0010 mantiene per una lettura il fronte di pressione sinistro nel medesimo fotogramma. Lo stato fisico resta disponibile per `stillDown`. Una nuova partita dal CD ha scritto un salvataggio nella cabina con un clic breve.

Lo script di Restore legge la lista degli enigmi con `readChar` finché trova il ritorno a capo. Una prova con il target Windows ha rilevato che ScummVM restituiva l'intero 13. Nel DLL FileIO estratto dal CD, il dispatcher all'indirizzo `0x100020d0` manda il metodo 15 a `0x10003890`. Quel ramo usa lo stesso metodo di conversione di una stringa usato per il nome del file. Il ramo di fine file restituisce una stringa vuota e imposta lo stato a -1. La patch 0011 riproduce questi risultati per le codifiche Windows a byte singolo.

Lo ScoreScript 15 di `MAIN_ENG` avvia lo squillo alla vista iniziale della cabina. L’hotspot 151 chiama `phonePickup` e porta da R00, nodo 1, al nodo 22. Mentre il telefono squilla, l’handler sostituisce lo squillo con `VOIC_ENG.AIF` sul canale DirectSound. Il file ha intestazione RIFF/WAVE, formato PCM mono a 8 bit e 22.050 Hz. I 715.776 campioni durano 32,46 secondi. La prova da New osserva il canale del mixer fino alla fine del campione.

## Collegamenti QTVR

Il MovieScript 4 del cast condiviso chiama `QTVRMouseOver`. Un risultato `jump` attiva l'aggiornamento della bussola e dell'indicatore della scena. Nella build precedente, l'indicatore restava su `phonebox` anche dopo l'uscita dalla cabina e l'attraversamento della strada. Nel codice di Director, `QTVRMouseDown` registrava il cambio di nodo ma dava precedenza al tipo dell'hotspot quando il decoder ne conservava uno. La patch 0004 dà precedenza al salto completato e mantiene il formato preesistente del risultato.

Il decoder panoramico applica il movimento del puntatore durante `decodeNextFrame`, mentre il pulsante risulta premuto. Se `QTVRMouseDown` esaurisce la coda con movimento e rilascio nello stesso ciclo, il pulsante viene azzerato prima che il decoder applichi il movimento. La patch 0012 elabora un fotogramma prima di inoltrare il rilascio quando la panoramica ha ricevuto un movimento nello stesso ciclo.

Il menu interno chiama `QTVRExitMouseOver` prima di cambiare fotogramma. Il flag rimaneva impostato e faceva uscire dai cicli successivi prima che arrivasse il trascinamento. La riapertura di QuickTime VR lasciava anche il widget precedente registrato. In una build diagnostica, la rimozione del vecchio widget ha corretto il destinatario degli eventi senza riattivare la rotazione. La patch 0013 reimposta il flag prima dei callback a ogni nuova chiamata di `QTVRMouseOver`.

La patch 0017 sostituisce decoder e widget solo dopo il caricamento riuscito. Director clona l’oggetto Xtra prima di eseguire `new`. La copia ora parte chiusa ed evita di condividere le risorse della panoramica sorgente. Il test su `R00.MOV` e `R01.MOV` ha anche riprodotto un crash nel distruttore del decoder quando il mosaico era già pronto e la superficie ingrandita non era stata ancora allocata. Il rilascio di quest’ultima verifica se esiste.

Per riprodurre la verifica, avviare una partita dal CD, trascinare la panoramica verso la porta a vetri, aprirla e cliccare sul passaggio verso il marciapiede. Avanzare verso le strisce pedonali e attraversare. Verificare che l'indicatore della scena segua i nodi osservati. Proseguire sul lato della villa fino al cancello.

## Correzione del panorama

Lo script originale della manopola usa lo sprite 44 e alterna i membri `QTVRpartial` e `QTVRfull`. Al clic imposta `gWarpMode` a 1 o 2, riproduce `CORRECTI.AIF` e aggiorna la panoramica corrente. Quando apre un'altra panoramica, il gioco passa la stessa modalità al nuovo decoder.

La patch 0027 rende disponibile la proiezione monodimensionale per Partial. Full applica anche la trasformazione prospettica bidimensionale. In Partial, la ricerca dei punti cliccabili usa la stessa proiezione per colonne usata per disegnare la scena.

## Lucchetto e scala video

I tre file `PADLOCK1.MOV`, `PADLOCK2.MOV` e `PADLOCK3.MOV` contengono ciascuno sei fotogrammi QuickTime RLE distinti da 58 × 28 pixel. Il confronto dei checksum dei fotogrammi decodificati ha escluso una ripetizione del primo fotogramma nei dati. Gli handler Lingo usano gli sprite 11–13, fanno avanzare `movieTime` di cinque unità per rilascio del mouse e attivano l'apertura quando tutti e tre raggiungono 25.

Nel test Windows con tracciamento, il clic in coordinate Director (410, 227) colpiva lo sprite 13. Il clic successivo ha osservato `movieTime` aggiornato da 0 a 5. La sua area risultava larga 378 pixel invece di 58 e il fotogramma era allargato fino ai controlli a destra. Il costruttore Director 4/5 leggeva i parametri del video senza inizializzare `_scaleX` e `_scaleY`, che determinano le dimensioni iniziali del cast. La patch 0005 imposta entrambi al 100%, come l'altro costruttore.

Ripetendo il percorso su Windows con la patch, l'area dello sprite 13 è risultata 58 × 28. Cinque clic per anello dalla posizione iniziale hanno allineato i simboli musicali, attivato il filmato di apertura e mostrato il cancello aperto senza il fotogramma allargato.

## Contesti Lingo vuoti

Il clic sul pannello a sinistra della porta ha interrotto la partita con `RIFXArchive::getResource(): Archive does not contain 'Lnam' 0`. La tabella `KEY*` di `PANEL.DXR` associa il contesto 153 al filmato. Il contesto è lungo 528 byte e fa riferimento alla tabella nomi 157. L'archivio del filmato principale contiene invece sei risorse `Lctx` di lunghezza zero referenziate da altrettanti cast.

La build precedente riproduce `Lnam 0` in un filmato sintetico con un contesto vuoto collegato tramite `KEY*`. La patch 0006 evita la lettura dell'intestazione quando la lunghezza è zero. Con la patch il test raggiunge il caricamento dello score e verifica, in un secondo filmato, che un contesto presente carichi ancora la sua tabella nomi.

Il caricamento diretto di `PANEL.DXR` apre inizialmente `DUMMY.CXT` come cast `MAIN.CST`. L'handler originale sostituisce il cast con il nome senza estensione `SC_DATA/MAIN_ENG`. Nella prova mirata, uno script di avvio fornisce il percorso e la lingua. La ricerca generica preferiva il filmato `MAIN_ENG.DXR`, dove il cast selezionato aveva un contesto vuoto. La patch 0006 protegge il lettore Lctx da questi contesti. Per le assegnazioni di `castLib.fileName`, la patch 0009 preferisce il cast `MAIN_ENG.CXT`. La traccia mostra che il pannello resta sul fotogramma 7. Prima della correzione lo score continuava fino al 16 e ricominciava dall'apertura. La prova isolata non include l'immissione del codice o il passaggio alla reception.

Lo sprite 37 della panoramica mostra l’inventario con l’inchiostro inverso di Director. Le righe potevano ricevere clic anche quando sembravano vuote. Per i glifi già selezionati dalla maschera, la patch 0014 inverte i canali RGB dello sfondo senza alterarne l’alfa. Lo script usa `linePosToLocV` per posizionare lo sprite 36, che evidenzia la riga selezionata.

La patch 0015 usa l’ordinata calcolata dall’impaginazione per `linePosToLocV`, con numerazione Lingo a partire da uno. Il riferimento del campo è il bordo superiore del membro. Gli script dell’inventario passano una riga già calcolata rispetto alla parte visibile. [Dizionario Lingo di Macromedia](https://www.manualslib.com/manual/389805/Macromedia-Director-Mx-Lingo-Dictionary.html?page=345)

La panoramica `MAIN_ENG.DXR` usa il membro 70 del cast esterno `SHARED.CXT` come campo d’inventario. `DARWIN.DXR` carica a sua volta `SHARED.CXT` e assegna nuovi oggetti con `tell the stage`. Director crea oggi un oggetto `Cast` per ogni collegamento esterno nel filmato. La lista svedese nel sottofilmato compare anche con un salvataggio contenente solo tre voci. Verificare la condivisione dello stato del campo fra i filmati.

La prova di Darwin ha registrato lo stesso archivio `SHARED.CXT` e lo stesso membro 70 prima e dopo `play movie`. La patch 0016 conserva il testo assegnato durante la partita per quell’archivio e quel membro. Ripristina il valore alla creazione del membro successivo e lo elimina alla chiusura dell’archivio. L’implementazione riguarda il testo semplice assegnato tramite Lingo. La verifica della compatibilità di `play movie` nel suo insieme resta aperta. [Macromedia Director in a Nutshell](https://elhacker.info/manuales/OReilly%204%20GB%20Collection/O%27Reilly%20-%20Macromedia%20Director%20in%20a%20Nutshell.pdf#page=86)
## Grafo delle panoramiche

`py -3 -B tools/inspect_panorama.py "D:\Giochi scumm\SC"` legge i filmati delle stanze e scrive una tabella TSV. `--room R01` restringe l’analisi alla reception. `--lingo <directory>` aggiunge le destinazioni e le risorse dichiarate negli script `MAIN_ENG.DXR-MovieScript-*.lingo` estratti localmente. Gli script e l’output generato dal CD restano in locale.

La traccia `STpn` contiene un campione per nodo. La tabella `stco` fornisce gli offset e `stsz` fornisce le dimensioni. In ogni campione `pHdr` identifica il nodo, `pHot` enumera gli hotspot e `pLnk` risolve le destinazioni degli hotspot `link` per identificativo. Sul CD Windows inglese sono stati letti 34 filmati, 497 nodi e 1.840 collegamenti panoramici. Il riconoscimento delle varianti maiuscole dei tipi permette di risolvere 92 cambi stanza, 212 cambi di nodo gestiti dallo script e l’accesso a tutti i 56 file DXR. Il TSV conserva la grafia originale dei tipi. Le condizioni di apertura delle porte vanno verificate in partita.

Il controllo dei 2.144 collegamenti risolti individua due destinazioni assenti nelle tracce di arrivo. L’hotspot 161 al nodo 35 di `R18` richiede il nodo 18 di `R32`, il cui filmato contiene i nodi da 1 a 11. I passaggi da `R31` e `R37` puntano rispettivamente ai nodi 11 e 9. L’hotspot 152 al nodo 78 di `R56` richiede il nodo 71 dello stesso filmato. Il decoder ScummVM usa il primo campione quando il nodo richiesto è assente. Entrambi i passaggi vanno confrontati in partita con il runtime originale.

La guida dell’edizione 1997 associa le chiavi di Darwin allo schedario della stanza 06 e alla cassetta della stanza 27. I filmati corrispondenti nel CD sono `FILE2.DXR` e `STRONGBX.DXR`. Il grafo colloca lo schedario al nodo 6 di `R06` (hotspot 166) e la cassetta al nodo 10 di `R27` (hotspot 172). Dal salvataggio post-Darwin il grafo indica un percorso per entrambe via `R18` e `R27`. [The Walkthrough King, stanze 27 e 06](https://www.walkthroughking.com/text/safecracker.aspx)

I due sottofilmati caricano gli script originali nelle prove di avvio isolate. `FILE2` accetta il codice oggetto 3 e `STRONGBX` il 4. In entrambi i casi lo script attende il comando Use, rimuove la chiave corretta dall’inventario dello stage e avvia l’apertura. Le chiavi sbagliate seguono il ramo di rifiuto. Il risultato atteso è un incremento di due punti percentuali per ciascun meccanismo. `FILE2` contiene un indizio per il motore dell’orologio. `STRONGBX` contiene gettoni, un indizio e la chiave per la stanza 09.

Le prove attraverso Restore confermano le due aperture e il consumo delle chiavi. In `FILE2`, dopo l’animazione di sblocco, il fotogramma 8 mostra il controllo del cassetto, membro 30 del cast locale. Il suo `mouseUp` passa al fotogramma successivo. Lo script che registra la soluzione viene eseguito dopo questo clic. L’indizio raccolto in `FILE2` riguarda `CLOCKMTR` nel seminterrato, nodo 9 di `R55` e hotspot 151. La sequenza per `CLOCK` in `R34` è invece nell’indizio raccolto da `KEYBOX`.

La chiave raccolta da `STRONGBX` ha codice 41, quello che lo script di `KEYBOX` attende con Use. `KEYBOX` si trova al nodo 10 di `R09`, hotspot 159. Lo script originale registra altri due punti percentuali e il filmato contiene chiavi e un indizio. Il grafo indica un percorso da `R27` attraverso `R06` e `R07` fino a `R09`.

La chiave di R07 uscita da `KEYBOX` è una delle tre che `KEYSAFE` accetta con Use. I codici oggetto richiesti sono 14, 16 e 20. `KEYSAFE2` in R13 riceve invece 23, 30 e 17. Il codice 23 proviene da `KEYBOX`, mentre le altre due risorse identificano R11 e R07. L’avvio isolato dei due sottofilmati e i rami degli script sono verificati. L’inserimento delle tre chiavi e l’apertura vanno ancora verificati in partita.

Lo ScoreScript 8 di `KEYSAFE` associa i tre codici ai canali 2, 3 e 4. Con Use sostituisce il membro del canale interessato e rimuove la relativa chiave dall’inventario. Nel filmato `LIBERTY` di R05, l’inserimento delle nove lettere precede il controllo della maniglia. La chiave per R07 e il disco per R06 corrispondono ai codici oggetto 14 e 13. La sequenza pubblicata collega inoltre il blocco di ghiaccio di `FRIDGE` alla seconda chiave di `KEYSAFE` via `BLOCKKEY`. [The Walkthrough King, casseforti di R05, R07 e R21](https://www.walkthroughking.com/text/safecracker.aspx)

`FRIDGE` e `BLOCKKEY` caricano gli script originali nelle prove isolate. I pulsanti individuali di `FRIDGE` cambiano di una unità l’altezza del rispettivo indicatore a ogni ciclo di pressione. Il comando comune varia tutti e tre. La maniglia accetta valori interi di 67–69, 75–77 e 51–53 sui canali 2–4. Raccogliere il blocco di ghiaccio produce l’oggetto 39. In `BLOCKKEY`, Use con il codice 39 consuma il blocco e passa al fotogramma successivo. Lo script dell’oggetto aperto restituisce all’inventario la chiave 16.

La prova con i dati originali rilascia i pulsanti a 68, 76 e 52 e usa la maniglia. La raccolta del blocco attende il fotogramma 7, dove il controllo di raccolta è attivo. Il frammento richiede due clic, uno per esporlo e uno per inserirlo nell’inventario.

In `DIASAFE`, la verifica usa il disco di `LIBERTY` e raggiunge lo ScoreScript 14 dopo i pulsanti originali. Nel fotogramma 8, il canale 2 conserva il tipo sprite bitmap quando passa al membro video 156, `DIAOPEN.MOV`. Prima della patch 0022, il controllo dei tipi scartava il widget di riproduzione. Il decoder rimaneva al fotogramma −1 con `needsUpdate` attivo sia con SDL dummy sia con WASAPI. La patch ammette l’associazione con i membri video dei filmati Director 5 e successivi. La prova registra l’avanzamento dei fotogrammi e la raccolta del frammento.

Nel filmato `LOCKER.DXR` di R14, lo sfondo contiene la cifra visibile attraverso lo strappo del codice parziale. Selezionando `cs1101` nella scena si leggono le quattro cifre sullo schermo. Le tre parti raccolte restano rappresentate dallo stesso documento. Il sottofilmato ha un handler mouseUp vuoto e uno script di attesa sul fotogramma, senza un ramo di raccolta.

All’avvio con SurfaceSDL, un aggiornamento poteva passare due superfici nulle a `SDL_BlitSurface` prima del caricamento del CD. Due avvii di dodici con il driver offscreen hanno riprodotto il problema nella copia strumentata. La transazione richiedeva il ridisegno con dimensioni video ancora pari a zero. La patch 0024 rinvia il ridisegno finché le superfici della modalità video sono disponibili. Le sedici prove di avvio della build con la patch non hanno riprodotto l’errore.

In `PYRAMID.DXR`, il confronto allinea correttamente tutti e sei i nomi dei membri ma richiede l’ordinamento anche dell’elenco costruito con `setAt`. Lo script ordina prima i segnaposto, li sostituisce e ordina di nuovo. Il runtime manteneva il flag di ordinamento dopo la sostituzione, quindi saltava il secondo `sort`. La patch 0025 invalida il flag quando si scrive in un elenco lineare. La prova sintetica falliva sia con stringhe sia con numeri prima della patch. Con la correzione, la piramide passa ai fotogrammi di apertura e lascia raccogliere i due oggetti.

Il passaggio `SECRDOOR` parte dall’hotspot 162 di R37 al nodo 13. Il clic sul cartello aziona il membro 303 e avvia l’animazione fra i fotogrammi 105 e 108 di `MAIN_ENG`. Il panorama rientra al nodo 22 di R37. Gli hotspot 159 e 161, in sequenza nei nodi 22 e 23, portano all’ala di R52 al nodo 22. Il percorso e il salvataggio in R52 sono stati esercitati su una partita autentica.

In `CLOCKMTR` lo script originale accetta la manovella con identificativo 10. I controlli associati ai membri 43 e 44 appaiono ai fotogrammi 6 e 9. L’animazione rimanda alla panoramica di R55 al nodo 6. Gli hotspot 32 e 165, nei nodi 6 e 62, conducono a R57. Nei nodi da 1 a 4 di R57 la sequenza di hotspot 200, 107, 200 e 151 attraversa il camino. I fotogrammi da 127 a 129 di `MAIN_ENG` riproducono l’ascesa e ripristinano la panoramica in R48 al nodo 21. La sequenza e il salvataggio sono verificati nella partita al 73%.

Il quadrante di `BRAILLE` usa il filmato senza traccia audio `BRAILLED.MOV`. Il lato destro riproduce il passo all’indietro di 20 unità. Prima della patch 0023, `movieRate = -1` aggiornava il valore Lingo e lasciava invariata la direzione del decoder. Nella prova di riferimento il secondo clic restava nel ciclo di attesa. La patch trasmette la velocità negativa al decoder e controlla il limite di inizio durante la riproduzione inversa. La build corretta esegue tutti i tredici passi del quadrante.

L’accesso al piano dell’orologio passa per `PANELFL1`, hotspot 169 al nodo 8 di `R18`. Il filmato imposta il nodo 36 come destinazione di ritorno dopo il codice. Il nodo 36 conduce alla cabina al nodo 37. Il pulsante 2 esegue `elev2Btn`, che chiude la cabina, muove la panoramica e apre al nodo 40. Da lì il grafo conduce all’orologio di `R34`, nodo 3, attraverso l’annesso del cannone. Il filmato dell’orologio controlla la sequenza III, VII, I. [The Walkthrough King, ascensore e orologio](https://www.walkthroughking.com/text/safecracker.aspx)

Al terzo clic il filmato `HANDLES.MOV` arriva a 300 unità, torna a 0 e riparte. Prima della patch 0021, la sottrazione di uno dal tempo del decoder a zero produceva un valore senza segno oltre la soglia e il limite superiore lo riportava al termine del filmato. Il ciclo Lingo proseguiva da 301 e superava il punto di arresto richiesto. La patch arrotonda a unità intere da un prodotto a 64 bit e restituisce 0 quando il decoder è a 0 ms.

In R52, il filmato `FINAL` gestisce dodici controlli numerici. Il clic aggiorna il membro del cast associato al numero e confronta l’intera sequenza. L’apertura vale quattro punti percentuali. Nella partita cumulativa il clic sul membro 31 ha riportato alla panoramica nel vano, al nodo 23 di R52. L’hotspot 168 ha raccolto il pezzo 51. Nel filmato `CHESS`, Use ha attivato il quadro e il clic sulla casella gestita dal membro 16 ha aperto il passaggio. Il membro 85 ha avviato la discesa a R10, nodo 8. Queste transizioni e il salvataggio sono verificati. La riproduzione del nastro tornando al televisore di R52 resta da provare. [The Walkthrough King, sequenza finale](https://www.walkthroughking.com/text/safecracker.aspx)

`handlePanoAnim` consulta il campo `fOpenOnce` e l’elenco `gCrackedList`. Dopo Restore, un clic sull’hotspot 180 di Darwin seleziona `crackedSign` e lascia il giocatore nella panoramica. Il cast Rich Text originale usa glifi neri con copertura alpha nel bitmap `RTE2`. Convertendo il widget in RGB565 prima del blit, sia i glifi sia i pixel trasparenti diventavano neri. Con inchiostro `BackgndTrans` il rettangolo nero copriva il fondo rosso di `crackedBkg`. La patch 0018 conserva l’alpha fino alla composizione dei glifi sullo stage truecolor.

Il menu d’avvio usa l’inchiostro `BackgndTrans` e il cast Rich Text `info7` per l’aiuto sul pulsante Full. Il bitmap `RTE2` conserva la copertura dei glifi in RGBA8888. Con OpenGL, lo stage Windows usa ABGR8888. L’oggetto grafico riutilizzato dalla build D22 copiava i pixel opachi anche quando i formati differivano. La revisione ScummVM di riferimento contiene già il confronto corretto in `graphics/blit/blit-alpha.cpp`. La build Windows ricompila quel file dalla revisione di riferimento quando collega il pacchetto.

## Poker di JOKER

La maniglia porta al fotogramma `rightHandle`, poi il tavolo consente la distribuzione. Al fotogramma 77, `deal2`, i cinque pulsanti Hold alternano le scelte in `gHoldList` e mostrano lo stato su ciascuna carta. L’interprete esegue il confronto di `compareHands` dopo la distribuzione o lo scarto. Alla sconfitta definitiva il filmato si ferma al fotogramma 133. Back ripristina la panoramica al nodo 58 di R55, dalla quale si può ricominciare con l’hotspot 164.

Dopo la vittoria, `win` passa a `shuffleFinal` e il filmato esegue la distribuzione sceneggiata. Nei test, un clic su Deal al fotogramma 187 riapriva la prima distribuzione secondo lo script del pulsante. Lasciando avanzare il filmato al fotogramma 188, il membro 82 è diventato raccoglibile e lo script ha aggiunto il settimo frammento al fascicolo. La partita ha salvato il 79% con tutti i frammenti.

## Distributore e cancello interno

Al fotogramma 4 di `KEYDISP`, i canali da 5 a 8 visualizzano le lettere e gli sprite dei canali da 10 a 13 ricevono i clic. I membri da 28 a 31 chiamano `letterIncrease` per la lettera corrispondente. Lo script convalida i quattro caratteri da sinistra a destra. Nel vano aperto, il membro 27 aggiunge la chiave 25 e imposta il nodo di ritorno a 7. A `ULTIGATE`, Use con la chiave 25 riproduce il filmato e porta al nodo 6. I due salvataggi in R10 sono stati prodotti dal comando Save del gioco.

## Scorrimento dell’inventario

Gli script dell’inventario usano `scrollByLine` per muovere il testo e `scrollTop` per calcolare la riga selezionata e la posizione dell’evidenziazione. In Director, `scrollByLine` spostava il widget mentre la lettura di `scrollTop` restituiva il campo del membro rimasto a 1. Anche impostare `scrollTop` marcava il membro per il ridisegno senza applicare la nuova posizione al widget. La patch 0026 fa leggere e impostare la posizione effettiva, usa l’altezza della riga per lo scorrimento e ripristina la posizione alla ricreazione del widget. Nella prova di `VIDEO` il valore è arrivato a 133 pixel e la pressione sulla riga della videocassetta ha attivato il controllo Use.

## Conclusione

L’hotspot 152 al nodo 7 di R10 avvia `R10_R52` e riconsegna il controllo al nodo 17 di R52. Il passaggio attraverso il nodo 21 conduce a R37. Dal nodo 20 di R37 si rientra nell’ala del televisore, che si trova in R52 al nodo 7. Use con l’oggetto 26 lo rimuove e avvia la sequenza `VIDEO`. `ENDIT.MOV` contiene una traccia Cinepak di 288 × 216 pixel e una traccia audio IMA4, per circa 127 secondi. Il filmato è arrivato alla fine sia con SDL fuori schermo sia nella finestra Windows.

Dopo il clic richiesto alla fine del filmato, lo ScoreScript 15 scrive `99,99` in `gGameTime`. `restoreMainMovie` riconosce quel valore e seleziona la sequenza `QUIT` del filmato principale. Al fotogramma 60 il punteggio attende un clic. La prima prova automatica attendeva una chiamata al ridisegno per inviarlo, mentre il punteggio continuava ad attendere. La prova aggiornata immette l’evento durante il ciclo del punteggio. Il motore elabora il clic e la sequenza originale chiude ScummVM con codice 0.

## Griglia di SWEEPER

Lo script di frame della griglia riceve gli eventi dei pulsanti e controlla che `the clickOn` valga 2. Il canale 2 contiene uno sprite attivo con script segnaposto, senza gestori del mouse. Nell’interprete il valore era ricavato dallo sprite che riceve gli eventi del mouse e risultava 0. La patch 0019 usa il rilevamento dello sprite attivo per `clickOn` e conserva il percorso di inoltro degli eventi di Director. Il primo clic valido in una nuova partita genera dieci mine escludendo la casella selezionata e la scopre. [Lingo in a Nutshell, clickOn](https://elhacker.info/manuales/OReilly%204%20GB%20Collection/O%27Reilly%20-%20Macromedia%20Lingo%20in%20a%20Nutshell.pdf#page=127)

Il membro 24 del cast usa la risorsa `snd ` 72 del CD. La lista dei comandi contiene un `nullCmd` seguito da un `bufferCmd` con il campione. Il decoder interrompeva la lettura al primo comando. La patch 0020 salta i sei byte dei parametri di `nullCmd` e prosegue con il comando che riproduce il campione. [Apple, Sound Manager](https://developer.apple.com/library/archive/documentation/mac/pdf/Sound/Sound_Manager.pdf#page=90)

Le tessere vengono disegnate riposizionando il canale 3 a ogni aggiornamento. La prova di vittoria usa solo i valori disegnati per scegliere dove cliccare. Dopo l’ultima delle dieci mine contrassegnate, `updateLockCounter` attiva `Victory`. L’uscita con Back è stata verificata con un clic distanziato dall’ultima azione sulla griglia. Il gestore condiviso di Back ignora i doppi clic e l’interprete misura l’intervallo fra gli ultimi due clic.
