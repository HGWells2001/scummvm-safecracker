# Matrice di verifica

| Enigma | Posizione e stato iniziale | Controlli | Risultato atteso | Evidenza | Aperto |
|---|---|---|---|---|---|
| Telefono della cabina | `R00`, nodo 1, all’inizio di New | Clic sulla cornetta mentre squilla | Aprire il primo piano della cornetta e ascoltare la telefonata | New ha avviato la cabina, il clic originale ha raggiunto il nodo 22 e la voce ha completato la riproduzione nel mixer | Ascoltare la chiamata con il dispositivo audio Windows |
| Lucchetto del cancello | Cancello iniziale, chiuso | Clic sui tre anelli | Rotazione per clic e apertura quando i tre simboli musicali sono allineati | I tre anelli ruotano e il filmato di apertura lascia visibile il cancello aperto. Prima della soluzione, Back e rientro riportano gli anelli ai simboli iniziali. Con la patch 0013, Save scrive il nodo 21 e Restore ritorna oltre il cancello consentendo di raggiungere la fontana | Verificare il ritorno al cancello dall’esterno dopo la soluzione |
| Tastierino della villa | A sinistra della porta d'ingresso, porta chiusa | Pannello numerico | Il codice della telefonata sblocca l'ingresso | Partita dal CD con le patch fino alla 0013. Il pannello resta interattivo, rifiuta il codice incompleto, accetta la combinazione originale e sblocca il portone. L’ingresso porta alla reception `R01` | Verificare la telefonata che fornisce il codice e il ritorno sul portone dopo il caricamento |
| Cassaforte blu | Reception `R01`, nodo 2, chiusa | Tre quadranti e maniglia | Apertura, gettoni, frammento e 2% di avanzamento | La combinazione apre la cassaforte. I gettoni e il frammento persistono dopo Restore. L’inventario mostra il frammento e i gettoni sono stati usati nei rispettivi enigmi | Riprovare il rientro nella cassaforte aperta con la build corrente |
| Darwin | Reception `R01`, nodo 9, cassaforte verde | Tessere adiacenti allo spazio vuoto e maniglia | Ricomposizione del mosaico e apertura | Dopo il rimescolamento, 56 mosse nel filmato originale risolvono il mosaico. La maniglia apre la cassaforte, il contatore passa dal 2% al 6% e il giocatore raccoglie le chiavi per `R06` e `R27` e la foto. Dopo Restore, un nuovo clic mostra «already cracked». `FILE2` e `STRONGBX` accettano le chiavi | Riprovare più rimescolamenti ed errori |
| Campo minato `SWEEPER` | Computer della reception `R01`, nodo 6, hotspot 177 | Avvio del computer, New Game, griglia e bandierine | Scoprire le caselle, contrassegnare dieci mine e tornare alla panoramica | Ciclo dei marcatori, timer, campione Click nel mixer, vittoria, comando audio `Victory` e uscita con Back verificati | Ascoltare gli effetti della partita con il dispositivo audio Windows |
| Cassetta `STRONGBX` | `R27`, nodo 10, hotspot 172, chiusa | Chiave di R27 e Use | Apertura, gettoni, indizio e chiave di R09 | Percorso dalla reception e apertura verificati. La chiave di R27 viene consumata, l’avanzamento sale dal 6% all’8% e il clic sulla chiave di R09 la aggiunge all’inventario | Verificare rifiuto della chiave errata, gettoni, indizio e persistenza |
| Schedario `FILE2` | `R06`, nodo 6, hotspot 166, chiuso | Chiave di R06, Use e clic sul cassetto | Apertura e indizio per l’orologio | Percorso dalla reception e apertura verificati. La chiave viene consumata, il cassetto si apre, l’avanzamento sale dal 6% all’8% e il clic sull’indizio lo aggiunge all’inventario | Verificare rifiuto della chiave errata e persistenza |
| Accesso all’ascensore `PANELFL1` | `R18`, nodo 8, hotspot 169 | Quattro cifre, maniglia e pulsante del secondo piano | Apertura dell’ascensore e arrivo al nodo 40 | Il codice originale apre l’accesso. La prova entra al nodo 37, preme il pulsante 2 e prosegue dal nodo 40 | Verificare gli altri piani e il rientro |
| Accesso all’ascensore `PANELFL2` | `R18`, nodo 21, hotspot 170 | Quattro cifre e maniglia | Accesso al secondo piano dell’ascensore | Il codice attiva la sequenza di apertura. Il menu Save ha scritto il salvataggio in R18 al nodo 39 | Riprovare Restore |
| Orologio `CLOCK` | `R34`, nodo 3, hotspot 159 | Posizioni delle lancette | Apertura con III, VII, I e ricompense | La patch 0021 consente il passaggio delle lancette da fine filmato a zero. La sequenza apre l’orologio e porta l’avanzamento al 10%. Il cifrario e il frammento finale persistono dopo Save e Restore | Verificare uso di cifrario e frammento |
| Portachiavi `KEYBOX` | `R09`, nodo 10, hotspot 159, chiuso | Chiave di R09 e Use | Apertura, tre chiavi e un indizio | La prova usa la chiave di `STRONGBX` per raggiungere il 10%. Le chiavi di R07, R13 e R52 e l’indizio persistono dopo Save e Restore. Selezionare l’indizio nell’inventario mostra il documento originale | Verificare uso delle chiavi |
| Cassaforte a tre chiavi `KEYSAFE` | `R07`, nodo 13, hotspot 159 | Selezione, Use, chiavi e maniglia | Apertura con tre chiavi e raccolta delle ricompense | Nella stessa partita, le chiavi di `KEYBOX`, `LIBERTY` e `BLOCKKEY` aprono la cassaforte. Il salvataggio contiene la pianta della cucina e il frammento unito al primo | Usare il frammento in R14 |
| Cassaforte `LIBERTY` | `R05`, nodo 9, hotspot 159 | Nove lettere e maniglia | Apertura, chiave e disco | Dal salvataggio in R09 si raggiunge e apre il filmato originale. L’avanzamento al 12%, la chiave e il disco persistono dopo Save e Restore | Usare il disco in R06 |
| Frigorifero `FRIDGE` | `R21`, nodo 3, hotspot 158 | Tre indicatori, maniglia e oggetti nel frigorifero | Apertura, blocco di ghiaccio e frammento per T-1001 | La regolazione dei tre indicatori funziona tenendo premuti i pulsanti originali. La prova da R09 arriva al 14%. La partita da R05 usa il blocco in `BLOCKKEY` e conserva il frammento | Verificare l’uso del frammento |
| Cassaforte del blocco di ghiaccio `BLOCKKEY` | `R07`, nodo 9, hotspot 162 | Blocco di ghiaccio e Use | Apertura e chiave 16 | Nella prova da R05, Use consuma il blocco preso da `FRIDGE` e la chiave entra nell’inventario. Il contatore passa dal 16% al 20% mentre lo script di apertura richiede due punti per esecuzione | Confrontare il doppio incremento con il runtime originale |
| Cassaforte del disco `DIASAFE` | `R06`, nodo 4, hotspot 160 | Disco da `LIBERTY`, Use e tre pulsanti | Apertura e frammento | Con la patch 0022, il filmato di apertura riproduce i fotogrammi e lascia raccogliere il frammento. La partita proseguita da `KEYSAFE` arriva al 24% e salva tre frammenti uniti | Leggere il codice riunendo le tre parti in R14 |
| Dittafono `LETRTRAY` | `R11`, nodo 7, hotspot 160 | Aprire il vassoio e prendere il dittafono | Dittafono | Raccolto in partita partendo da R07 dopo `BRAILLE` | Usato in `VOICE` |
| Cassaforte vocale `VOICE` | `R11`, nodo 8, hotspot 159 | Speak, Use sul dittafono e riproduzione | Chiave per R13, indizio radio e frammento finale | La registrazione originale sblocca la maniglia. La partita sale dal 27% al 31% tra vassoio e cassaforte. Il salvataggio contiene la chiave 30 e l’indizio 29 | Usare la chiave in `KEYSAFE2` e l’indizio nella radio |
| Cassaforte Braille `BRAILLE` | `R07`, nodo 4, hotspot 163 | Quadrante, maniglia e oggetti nel vano | Apertura, chiave e frammento per la cassaforte finale | La patch 0023 permette i passi in entrambe le direzioni. Dal 24% si passa al 27% e si raccolgono la chiave 17 e il frammento | Usare la chiave in `KEYSAFE2` |
| Cassaforte a tre chiavi `KEYSAFE2` | `R13`, nodo 1, hotspot 159 | Inserire le tre chiavi, ruotarle, aprire la maniglia e la busta | Frammento del codice finale | Consuma le chiavi 23, 30 e 17 e aggiunge il frammento al 33% | Usare il codice in R52 |
| Cassaforte a quattro quadranti `FOURDL2` | `R12`, nodo 3, hotspot 156 | Quattro quadranti, maniglia e busta | Frammento del codice finale | Dal salvataggio di R13 il frammento si unisce agli altri in `fs100010000011`. La partita arriva al 35% | Usare il codice in R52 |
| Armadietto `LOCKER` | `R14`, nodo 3, hotspot 162 | Selezionare le parti del codice nell’inventario nell’armadietto | Codice completo per l’ascensore | La cifra centrale si legge attraverso lo strappo delle tre parti | Verificare il percorso continuo fino all’ascensore |
| Cassaforte dello stemma `HARNESK` | `R18`, nodo 15, hotspot 168 | Tre quadranti, maniglia e oggetti nel vano | Chiave di R24 e frammento T-1001 | Aperta dal salvataggio di R12 al 37%, con chiave e frammento raccolti | Chiave usata in `HANDDRY` |
| Asciugamani `HANDDRY` | `R24`, nodo 5, hotspot 153 | Selezione e Use durante il timer | Frammento T-1001 | Il ciclo accetta la chiave e lascia raccogliere un terzo frammento T-1001. La partita con `FOURDL2` arriva al 39% | Proseguire verso l’ascensore |
| Radio `RADIO` | `R36`, nodo 4, hotspot 156 | Pulsanti delle bande, sintonia tenuta premuta, O | Frammenti T-1001 e cassaforte finale | L’indizio di `VOICE` conduce alle quattro stazioni, poi si apre il vano. La partita raggiunge il 45% | Proseguire in R44 |
| Cassaforte della nave `AMIRAL` | `R44`, nodo 6, hotspot 165 | Dieci passi del quadrante nei due sensi, raccolta nel vano | Frammento T-1001 | Si apre dopo il secondo passaggio alla riproduzione inversa. Restore conserva il 47% | Proseguire in R46 |
| Registratore e pianoforte `TAPEREC`, `PIANO` | `R46`, nodi 6 e 3, hotspot 163 e 157 | Riproduzione e quattordici note nell’ottava corretta | Cifrario per R49 e frammento finale | La riproduzione del nastro e l’apertura del pianoforte sono state esercitate nella stessa partita, al 51% | Usare il cifrario in `PYRAMID` |
| Piramide `PYRAMID` | `R49`, nodo 5, hotspot 158 | Use con il terzo cifrario, rotazione dei livelli, foto e busta | Frammento fotografico e codice finale | La patch 0025 consente il confronto dei livelli ordinati nello script Lingo. La partita raggiunge il 55% e salva il risultato | Usare la foto nel dispensatore e il codice in R52 |
| Passaggio della biblioteca | `R37`, nodo 16, hotspot 163 | Tirare la corda | Accesso a R55 | La scena originale arriva al nodo 35 di R55 e consente di salvare in cantina | Verificare anche la risalita |
| Progetto in cantina `BLUEPRNT` | `R59`, nodo 24, hotspot 152 | Attraversare il passaggio da R55 e sollevare la pergamena | Sesta pergamena raccolta per T-1001 | Apertura, raccolta e ripristino verificati al 57% | Riunire le pergamene mancanti |
| Bilancia `8KEYSAFE` | `R58`, nodo 65, hotspot 150 | Trascinare i selettori, osservare due pesate e scegliere la chiave pesante | Chiave del barile in R55 | Pesate, errore con rimescolamento, raccolta e ripristino verificati. La partita che include `BLUEPRNT` arriva al 59% | Usare la chiave in `BARREL` |
| Barile `BARREL` | `R55`, nodo 38, hotspot 156 | Scoprire il lucchetto, usare la chiave pesante, riaprire i fogli nel vano | Terzo frammento di foto, indizio degli scacchi, bottiglia e sette monete | Apertura, raccolta e ripristino verificati al 61% | Usare foto e indizio nei rispettivi enigmi |
| Volto `HEAD` | `R32`, nodo 8, hotspot 159 | Moneta da 3d, simboli del volto, sportello e busta | Frammento del codice finale | Apertura, raccolta e ripristino al 57% nella partita dopo `PYRAMID`. Raccolta e salvataggio al 75% nella partita cumulativa. Il frammento entra nel codice usato per `FINAL` | Riprovare la combinazione errata con gettoni residui |
| Jukebox `JUKESAFE` | `R03`, nodo 6, hotspot 159 | Moneta da 50p, dodici abbinamenti e busta | Frammento del codice finale | Apertura, raccolta e ripristino al 39% nella partita dopo `HARNESK`. Restano tre monete da 3d e due da 50p | Riunire gli altri frammenti |
| Fiori `FLOWERS` | `R07`, nodo 8, hotspot 160 | Allineare i tre video, usare la maniglia e aprire il rotolo | Pergamena T-1001 | Raccolta a 29% in una prova separata e a 63% nel percorso cumulativo. Il rotolo è presente dopo Restore | Riprovare i due hotspot alternativi |
| Triangolo `PASCAL` | `R02`, nodo 4, hotspot 156 | Impostare le sette cifre, convalidare e aprire lo scomparto | Pergamena T-1001 | Raccolta a 41% in una prova separata e a 67% nel percorso cumulativo. Il rotolo è presente dopo Restore | Verificare la risposta a un risultato errato |
| Quattro quadranti `FOURDIAL` | `R02`, nodo 6, hotspot 157 | Orientare i quadranti e azionare la maniglia | Manovella | Raccolta e salvataggio dopo `PASCAL`. Uso della manovella verificato in `CLOCKMTR` nella partita al 73% | Verificare altre riprese da stati intermedi |
| Interruttori `BGSWITCH` | `R27`, nodo 2, hotspot 176 | Azionare sedici interruttori, premere il comando e aprire i due oggetti nel vano | Pergamena T-1001 e frammento del codice finale | Entrambe le ricompense persistono dopo Restore al 73% nella partita cumulativa | Verificare il comando con un interruttore fuori posizione |
| Anelli `BOTTI` | `R31`, nodo 7, hotspot 157 | Allineare le tre immagini concentriche, leva, maniglia e rotolo | Pergamena T-1001 | Raccolta e salvataggio dopo `HEAD` verificati al 59%. Nella partita cumulativa, tutte le dieci pergamene sono presenti al 77% | Usare il codice nella cassaforte `ULTIM` |
| Poker `JOKER` | `R55`, nodo 58, hotspot 164 | Azionare la maniglia, giocare una mano e raccogliere la carta dopo la distribuzione finale | Frammento del codice finale | Distribuzione, selezione delle carte da conservare, sconfitta, nuova partita, vittoria e raccolta verificate. Il salvataggio al 79% contiene tutti i dodici frammenti | Usare il codice nella cassaforte `FINAL` |
| Macinacaffè `GRINDER` | `R21`, nodo 4, hotspot 155 | Girare la manovella del macinacaffè e attraversare il passaggio | Accesso a R55 dal piano terra | Animazione, ritorno in R55 e salvataggio al nodo 46 al 73% | Proseguire con macchina e poker |
| Macchina e camino `CLOCKMTR` | `R55`, nodo 9, hotspot 151 | Selezionare la manovella nell’inventario, usare la macchina e attraversare R57 | Passaggio verso R48 | Uso, filmati originali, attraversamento e salvataggio in R48 al nodo 21 al 73% | Riprovare il passaggio dopo Restore |
| Passaggio segreto e cassaforte `SECRDOOR`, `FINAL` | `R37`, nodo 13, hotspot 162 e `R52`, nodo 17, hotspot 166 | Azionare il cartello, attraversare il passaggio, attivare i dodici controlli numerici e inserire il codice | Accesso al vano con il pezzo degli scacchi | Partita cumulativa all’83% salvata in R52 al nodo 23 dopo l’apertura | Verificare altre riprese dopo l’apertura |
| Scacchiera `CHESS` | `R52`, nodo 18, hotspot 165 | Raccogliere il pezzo nel vano della cassaforte, selezionarlo con Use, spostarlo e attraversare il passaggio | Accesso al piano sotterraneo R10 | Raccolta, mossa, animazione e salvataggio in R10 al nodo 8 verificati all’83% | Proseguire con `KEYDISP` |
| Interruttori `SWITCHER` | `R02`, nodo 2, hotspot 158 | Attivare gli otto interruttori in sequenza, usare la maniglia, raccogliere chiave e foglio | Chiave e indizio di `LIBERTY` | Dopo un errore iniziale, apertura, raccolta e salvataggio di entrambi gli oggetti verificati | Ripetere Restore dopo la raccolta |
| Armadio `CUPBOARD` | `R32`, nodo 6, hotspot 162 | Aprire il foglio e raccoglierlo | Indizio di `AMIRAL` | Animazione, raccolta e salvataggio dell’oggetto 44 verificati | Ripetere Restore dopo la raccolta |
| Filmato `TEDSHEAD` | `R55`, nodo 55, hotspot 161 | Attivare la testa animata | Filmato e nuova inquadratura della cantina | Riproduzione e rientro nella panoramica verificati | Verifica visiva e sonora |
| Schedario `FILE` | `R09`, nodo 1, hotspot 160 | Aprire il cassetto e raccogliere il foglio | Indizio di `HANDDRY` | Apertura, raccolta e salvataggio al 12% verificati dal salvataggio dopo `KEYBOX` | Ripetere Restore e il percorso dal nodo 12 |
| Vano `CANNON` | `R18`, nodo 25, hotspot 177 | Aprire il vano e raccogliere i tre oggetti | Termos, cracker e formaggio | Raccolta e salvataggio dei tre oggetti all’uscita, con avanzamento al 12% dalla partita dopo `CLOCK` | Verificare gli usi dei tre oggetti |
| Bara `COFFIN` | `R59`, nodo 24, hotspot 153 | Aprire il coperchio ed esaminare la scena interattiva | Indizio del jukebox | Il clic sul coperchio ha aperto il filmato QuickTime VR `Jukeclue.mov` | Verificare la rotazione dell’indizio e l’uscita |
| Lettore della mano `HANDPANL` | `R52`, nodo 3, hotspot 164 | Clic sul lettore e Back | Controllo della mano, rifiuto e ritorno alla panoramica | Il clic nativo ha avviato il filmato. Il fotogramma 5 è apparso dopo la fine del controllo, con tempo video 420. Back ha ripristinato la panoramica | Ascoltare il suono di rifiuto |
| Oggetto interattivo `INDYWIRE` | `R05`, nodo 9, hotspot 163 | Attivare l’oggetto e usare Back | Aprire il filmato QuickTime VR dell’oggetto e tornare alla stanza | Il clic al fotogramma 3 ha riprodotto l’avvio, aperto `INDYWIRE.MOV` e consentito l’uscita tramite Back | Verificare la rotazione dell’oggetto |
| Computer `GAMEMAC` | `R12`, nodo 5, hotspot 158 | Aprire le finestre col doppio clic, scegliere una voce e usare Back | Riprodurre le sequenze del computer e tornare alla stanza | Dal salvataggio in R12 i doppi clic hanno aperto le finestre e la voce Dark Horse. Il filmato raggiunge il fotogramma 34 e Back ripristina la panoramica | Provare le altre voci |
| Slot machine `BANDIT` | `R55`, nodo 55, hotspot 162 | Usare monete da 25p, tirare la leva e trattenere i rulli | Chiave e foglio del jackpot | L’inserimento della moneta, la rotazione e il blocco dei rulli sono stati esercitati | Vincere e raccogliere entrambi gli oggetti |
| Distributore `KEYDISP` | `R10`, nodo 8, hotspot 150 | Regolare le quattro lettere da sinistra a destra, raccogliere la chiave e tornare alla panoramica | Chiave 25 | Apertura, raccolta e salvataggio al nodo 7 all’85% verificati nella partita cumulativa | Provare combinazioni errate |
| Cancello interno `ULTIGATE` | `R10`, nodo 7, hotspot 151 | Selezionare la chiave del distributore e premere Use | Accesso al corridoio verso `ULTIM` | Uso della chiave, animazione e salvataggio oltre il cancello al nodo 6 verificati | Verificare il ritorno dopo `ULTIM` |
| Cassaforte delle pergamene `ULTIM` | `R10`, nodo 4, hotspot 153 | Inserire le dieci lettere, aprire gli sportelli interni e raccogliere videocassetta e certificato | Videocassetta 26 e certificato 27 | Apertura, raccolta e salvataggio all’89% verificati nella partita cumulativa. La videocassetta è stata usata nel televisore di R52 | Ripetere nell’intera partita dalla nuova sessione |
| Televisore `VIDEO` | `R52`, nodo 7, hotspot 162 | Raggiungere l’ala anteriore attraverso R37, selezionare la videocassetta e premere Use | Riproduzione di `ENDIT.MOV` e conclusione della partita | La cassetta viene consumata, il filmato raggiunge la fine e la conferma in `QUIT` chiude ScummVM con codice 0. La riproduzione era stata esercitata anche con il driver audio di Windows | Controllare visivamente e a orecchio la sincronizzazione |

## Posizione dei filmati nel grafo

Il grafo del CD inglese associa tutti i 56 file DXR ai rispettivi hotspot. Le coppie nella tabella indicano nodo e hotspot. Gli esiti delle prove in partita sono nella matrice sopra. Il lucchetto iniziale usa risorse video distinte.

| Stanza | Filmato | Nodo / hotspot |
|---|---|---|
| `R00` | `PANEL.DXR` | 14 / 169, 23 / 169 |
| `R01` | `BLUESAFE.DXR` | 2 / 179 |
| `R01` | `DARWIN.DXR` | 9 / 180 |
| `R01` | `SWEEPER.DXR` | 6 / 177 |
| `R02` | `FOURDIAL.DXR` | 6 / 157 |
| `R02` | `PASCAL.DXR` | 4 / 156 |
| `R02` | `SWITCHER.DXR` | 2 / 158 |
| `R03` | `JUKESAFE.DXR` | 6 / 159 |
| `R05` | `INDYWIRE.DXR` | 9 / 163 |
| `R05` | `LIBERTY.DXR` | 9 / 159 |
| `R06` | `DIASAFE.DXR` | 4 / 160 |
| `R06` | `FILE2.DXR` | 6 / 166 |
| `R07` | `BLOCKKEY.DXR` | 9 / 162 |
| `R07` | `BRAILLE.DXR` | 4 / 163 |
| `R07` | `FLOWERS.DXR` | 8 / 160, 10 / 160, 14 / 160 |
| `R07` | `KEYSAFE.DXR` | 1 / 159, 13 / 159 |
| `R09` | `FILE.DXR` | 1 / 160, 12 / 160 |
| `R09` | `KEYBOX.DXR` | 10 / 159 |
| `R10` | `KEYDISP.DXR` | 8 / 150 |
| `R10` | `ULTIGATE.DXR` | 7 / 151, 8 / 151 |
| `R10` | `ULTIM.DXR` | 4 / 153 |
| `R11` | `LETRTRAY.DXR` | 7 / 160 |
| `R11` | `VOICE.DXR` | 8 / 159 |
| `R12` | `FOURDL2.DXR` | 3 / 156 |
| `R12` | `GAMEMAC.DXR` | 5 / 158 |
| `R13` | `KEYSAFE2.DXR` | 1 / 159, 11 / 159 |
| `R14` | `LOCKER.DXR` | 3 / 162 |
| `R18` | `CANNON.DXR` | 25 / 177 |
| `R18` | `HARNESK.DXR` | 15 / 168 |
| `R18` | `PANELFL1.DXR` | 8 / 169 |
| `R18` | `PANELFL2.DXR` | 21 / 170 |
| `R21` | `FRIDGE.DXR` | 1 / 158, 3 / 158 |
| `R24` | `HANDDRY.DXR` | 1 / 153, 5 / 153 |
| `R27` | `BGSWITCH.DXR` | 2 / 176 |
| `R27` | `STRONGBX.DXR` | 10 / 172 |
| `R31` | `BOTTI.DXR` | 7 / 157 |
| `R32` | `CUPBOARD.DXR` | 6 / 162 |
| `R32` | `HEAD.DXR` | 8 / 159 |
| `R34` | `CLOCK.DXR` | 3 / 159 |
| `R36` | `RADIO.DXR` | 4 / 156 |
| `R44` | `AMIRAL.DXR` | 6 / 165 |
| `R46` | `PIANO.DXR` | 3 / 157 |
| `R46` | `TAPEREC.DXR` | 6 / 163 |
| `R49` | `PYRAMID.DXR` | 5 / 158 |
| `R52` | `CHESS.DXR` | 18 / 165 |
| `R52` | `FINAL.DXR` | 17 / 166 |
| `R52` | `HANDPANL.DXR` | 3 / 164 |
| `R52` | `VIDEO.DXR` | 7 / 162 |
| `R55` | `BANDIT.DXR` | 55 / 162 |
| `R55` | `BARREL.DXR` | 38 / 156 |
| `R55` | `CLOCKMTR.DXR` | 9 / 151 |
| `R55` | `JOKER.DXR` | 58 / 164 |
| `R55` | `TEDSHEAD.DXR` | 55 / 161 |
| `R58` | `8KEYSAFE.DXR` | 65 / 150 |
| `R59` | `BLUEPRNT.DXR` | 24 / 152 |
| `R59` | `COFFIN.DXR` | 23 / 153, 24 / 153 |
