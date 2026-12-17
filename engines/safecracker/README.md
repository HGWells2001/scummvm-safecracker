# Safecracker (1997) per ScummVM

Questo modulo incorpora una copia di Director e Lingo derivata da ScummVM
`2085bcb368c19bc90f0190efcd56b9d58cd7fb5a`. Include il decoder QuickTime
usato da Safecracker e registra il gioco come `safecracker:safecracker`.

## Compilazione

Copia questa cartella in `engines/safecracker` dei sorgenti ScummVM alla revisione
indicata. Dalla radice di ScummVM, con l'ambiente di compilazione configurato:

```sh
./configure --disable-all-engines --enable-engine=safecracker --disable-detection-full
make
```

Per l'avvio diretto seleziona la cartella del CD Windows inglese che contiene
`sc32inst.exe` e `MEDIA`.

```sh
./scummvm --path="/percorso/al/CD" safecracker:safecracker
```

Durante il gioco, **F5** apre il menu di ScummVM. Nei puzzle compatibili,
**Ctrl+Maiusc+F12** attiva il trucco. Una seconda pressione lo interrompe.
