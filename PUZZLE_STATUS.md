# Matrice di verifica

| Enigma | Posizione e stato iniziale | Controlli | Risultato atteso | Evidenza | Aperto |
|---|---|---|---|---|---|
| Lucchetto del cancello | Cancello iniziale, chiuso | Clic sui tre anelli | Rotazione per clic e apertura quando i tre simboli musicali sono allineati | Build Windows con patch 0005, nuova partita dal CD. I tre anelli ruotano, il filmato di apertura si avvia e il cancello resta visibilmente aperto al termine. Prima di risolverlo, Back e rientro riportano gli anelli ai simboli iniziali | Verificare lo stato aperto dopo rientro e caricamento |
| Tastierino della villa | A sinistra della porta d'ingresso, porta chiusa | Pannello numerico | Il codice della telefonata sblocca l'ingresso | Pannello raggiunto dal CD dopo il cancello. Le patch 0006 e 0009 permettono alla prova isolata di caricare `MAIN_ENG.CXT` e mantenere il fotogramma del tastierino | Verificare codice, sblocco e accesso alla reception durante una partita |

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
