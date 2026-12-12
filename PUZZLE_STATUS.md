# Matrice di verifica

| Enigma | Posizione e stato iniziale | Controlli | Risultato atteso | Evidenza | Aperto |
|---|---|---|---|---|---|
| Lucchetto del cancello | Cancello iniziale, chiuso | Clic sui tre anelli | Rotazione per clic e apertura quando i tre simboli musicali sono allineati | I tre anelli ruotano e il filmato di apertura lascia visibile il cancello aperto. Prima della soluzione, Back e rientro riportano gli anelli ai simboli iniziali. Con la patch 0013, Save scrive il nodo 21 e Restore ritorna oltre il cancello consentendo di raggiungere la fontana | Verificare il ritorno al cancello dall’esterno dopo la soluzione |
| Tastierino della villa | A sinistra della porta d'ingresso, porta chiusa | Pannello numerico | Il codice della telefonata sblocca l'ingresso | Partita dal CD con le patch fino alla 0013. Il pannello resta interattivo, rifiuta il codice incompleto, accetta la combinazione originale e sblocca il portone. L’ingresso porta alla reception `R01` | Verificare la telefonata che fornisce il codice e il ritorno sul portone dopo il caricamento |
| Cassaforte blu | Reception `R01`, nodo 2, chiusa | Tre quadranti e maniglia | Apertura, gettoni, frammento e 2% di avanzamento | Con la patch 0013 la combinazione apre la cassaforte; i due oggetti raccolti e la soluzione sono presenti dopo Restore e un nuovo Save | La patch 0014 rende leggibili gli oggetti e il clic mostra il frammento. La patch 0015 allinea l’evidenziazione. Da verificare l’uso dei gettoni |
| Darwin | Reception `R01`, nodo 9, cassaforte verde | Tessere adiacenti allo spazio vuoto e maniglia | Ricomposizione del mosaico e apertura | Dopo il rimescolamento, 56 mosse nel filmato originale risolvono il mosaico. La maniglia apre la cassaforte, il contatore passa dal 2% al 6% e il giocatore raccoglie le chiavi per `R06` e `R27` e la foto con codice. Dopo Restore, un nuovo clic mostra il cartello «already cracked» con la patch 0018 | Verificare l’uso delle chiavi su `FILE2` e `STRONGBX` |
| Sweeper | Computer della reception `R01`, nodo 6, hotspot 177 | Avvio del computer, New Game, griglia e bandierine | Scoprire le caselle e contrassegnare le mine | Dal salvataggio post-Darwin si raggiunge il computer. Sono confermati il ciclo dei marcatori, l’avanzamento del timer, la prima casella scoperta con dieci mine e il campione Click nel mixer | Verificare vittoria, ritorno e gli effetti sonori rimanenti |
| Cassetta `STRONGBX` | `R27`, nodo 10, hotspot 172, chiusa | Chiave di R27 e Use | Apertura, gettoni, indizio e chiave di R09 | Percorso dalla reception e apertura verificati. La chiave di R27 viene consumata, l’avanzamento sale dal 6% all’8% e il clic sulla chiave di R09 la aggiunge all’inventario | Verificare rifiuto della chiave errata, gettoni, indizio e persistenza |
| Schedario `FILE2` | `R06`, nodo 6, hotspot 166, chiuso | Chiave di R06, Use e clic sul cassetto | Apertura e indizio per l’orologio | Percorso dalla reception e apertura verificati. La chiave viene consumata, il cassetto si apre, l’avanzamento sale dal 6% all’8% e il clic sull’indizio lo aggiunge all’inventario | Verificare rifiuto della chiave errata e persistenza |
| Accesso all’ascensore `PANELFL1` | `R18`, nodo 8, hotspot 169 | Quattro cifre, maniglia e pulsante del secondo piano | Apertura dell’ascensore e arrivo al nodo 40 | Il codice originale apre l’accesso. La prova entra al nodo 37, preme il pulsante 2 e prosegue dal nodo 40 | Verificare gli altri piani e il rientro |
| Orologio `CLOCK` | `R34`, nodo 3, hotspot 159 | Posizioni delle lancette | Apertura con III, VII, I e ricompense | La patch 0021 consente il passaggio delle lancette da fine filmato a zero. La sequenza apre l’orologio e porta l’avanzamento al 10%. Il cifrario e il frammento finale entrano nell’inventario | Verificare persistenza |
| Portachiavi `KEYBOX` | `R09`, nodo 10, hotspot 159, chiuso | Chiave di R09 e Use | Apertura, tre chiavi e un indizio | La prova usa la chiave di `STRONGBX` per raggiungere il 10%. Le chiavi di R07, R13 e R52 e l’indizio entrano nell’inventario | Verificare persistenza e uso delle chiavi |

## Filmati da associare agli enigmi

Il CD contiene 56 file DXR nelle 34 cartelle stanza sotto `MEDIA`. Il censimento usa i percorsi originali. Ogni filmato va collegato ai suoi hotspot, alle condizioni di accesso e agli esiti osservati in partita. Il lucchetto iniziale è già nella matrice sopra e usa risorse video distinte.

| Cartella | File DXR |
|---|---|
| `R00` | `PANEL.DXR` |
| `R01` | `BLUESAFE.DXR`, `DARWIN.DXR`, `SWEEPER.DXR` |
| `R02` | `FOURDIAL.DXR`, `PASCAL.DXR`, `SWITCHER.DXR` |
| `R03` | `JUKESAFE.DXR` |
| `R05` | `INDYWIRE.DXR`, `LIBERTY.DXR` |
| `R06` | `DIASAFE.DXR`, `FILE2.DXR` |
| `R07` | `BLOCKKEY.DXR`, `BRAILLE.DXR`, `FLOWERS.DXR`, `KEYSAFE.DXR` |
| `R09` | `FILE.DXR`, `KEYBOX.DXR` |
| `R10` | `KEYDISP.DXR`, `ULTIGATE.DXR`, `ULTIM.DXR` |
| `R11` | `LETRTRAY.DXR`, `VOICE.DXR` |
| `R12` | `FOURDL2.DXR`, `GAMEMAC.DXR` |
| `R13` | `KEYSAFE2.DXR` |
| `R14` | `LOCKER.DXR` |
| `R18` | `CANNON.DXR`, `HARNESK.DXR`, `PANELFL1.DXR`, `PANELFL2.DXR` |
| `R21` | `FRIDGE.DXR` |
| `R24` | `HANDDRY.DXR` |
| `R27` | `BGSWITCH.DXR`, `STRONGBX.DXR` |
| `R31` | `BOTTI.DXR` |
| `R32` | `CUPBOARD.DXR`, `HEAD.DXR` |
| `R34` | `CLOCK.DXR` |
| `R36` | `RADIO.DXR` |
| `R44` | `AMIRAL.DXR` |
| `R46` | `PIANO.DXR`, `TAPEREC.DXR` |
| `R49` | `PYRAMID.DXR` |
| `R52` | `CHESS.DXR`, `FINAL.DXR`, `HANDPANL.DXR`, `VIDEO.DXR` |
| `R55` | `BANDIT.DXR`, `BARREL.DXR`, `CLOCKMTR.DXR`, `JOKER.DXR`, `TEDSHEAD.DXR` |
| `R58` | `8KEYSAFE.DXR` |
| `R59` | `BLUEPRNT.DXR`, `COFFIN.DXR` |

Le cartelle `R04`, `R08`, `R37`, `R48`, `R56` e `R57` richiedono anche l'ispezione dei panorami e degli script condivisi per censire le interazioni.
