# Eugenio e la fata malandrina — stato del lavoro

Albo illustrato per bambini 3-7 anni. Testo e indicazioni per ogni pagina in
`EUGENIO E LA FATA MALANDRINA - albo illustrato.md` (copertina, 18 pagine, quarta).
Il file `EUGENIO E LA FATA MALANDRINA.md` è la storia originale non impaginata.

## Stile scelto: "pastello"
Matita colorata / pastello morbido su fondo bianco caldo, tratto visibile, colori tenui.
Scartati: `illustrazioni/pagina-01/` (collage, riso, inchiostro, ricamo) e
`illustrazioni/pagina-01-matita-acquerello/`.

Fogli personaggio (da usare come riferimento in ogni generazione):
- `illustrazioni/stile-pastello/style-sheet-eugenio.png`: capelli castani spettinati, maglietta rosso corallo, pantaloncini di jeans, zaino verde salvia, scarpe di tela azzurre
- `illustrazioni/stile-pastello/style-sheet-malandrina.png`
- `illustrazioni/stile-pastello/style-sheet-rospo.png`

## Avanzamento pagine
| Pagina | File | Formato | Stato |
|---|---|---|---|
| 1 città | GPT: `stile-pastello/p01-citta-B-volo-uccello.png`; NB Pro 4K: `stile-pastello/p01-citta-B-nbpro-v1-4k.png`, `-v2-4k.png` | 5:4 | fatta: scelta **NB Pro v2** (03/11) |
| 2 burattino | GPT: `stile-pastello/p02-burattino-gpt.png`; NB Pro 4K: `stile-pastello/p02-burattino-nbpro-v1-4k.png`, `-v2-4k.png` | 5:4 | ripassata con NB Pro (03/11), da scegliere v1 o v2 |
| 3 spinta furtiva | `stile-pastello/p03-furtivo-21x9-nbpro-intera.png` (ultima, 28/10) | 21:9 doppia | fatta; varianti v1-v4 e "coccinella" scartate o alternative |
| 4 PUM! | `stile-pastello/4k/p04-pum-bambina-1x1-*.png` | 1:1 | bozza: c'è solo la bambina spinta, mancano il «PUM!» gigante e il secondo bambino ("e giù un altro") |
| 5-18, copertina, quarta | — | — | da fare |

Le versioni 4K (upscale) stanno in `illustrazioni/stile-pastello/4k/`.

## Procedura per ogni pagina (decisa)
GPT image rende meglio lo stile artistico, Nano Banana Pro rende meglio i dettagli (mani soprattutto). Quindi:
1. Genera la pagina con **GPT image** (riferimenti: fogli personaggio) e scegli la composizione migliore.
2. Rigenera con **Nano Banana Pro** usando l'immagine GPT come riferimento principale (+ foglio personaggio):
   stessa composizione, pose, palette e texture a pastello; correggere solo anatomia, mani, volti, dettagli.
3. Confronta le due; se NB Pro "pulisce" troppo il tratto a pastello, tieni GPT e correggi solo le parti difettose.
4. Upscale 4K della versione finale in `stile-pastello/4k/`.

## La scuola (riferimento fisso, 05/11)
Problema: i dettagli della scuola cambiavano da una pagina all'altra. Soluzione: un'immagine di riferimento + uno stylesheet, da allegare come reference in ogni pagina che mostra la scuola.
- Riferimento: `illustrazioni/stile-pastello/scuola/scuola-reference-gpt25.png` (GPT Image 2.5 Sunburst, 3:2, 2K).
- Stylesheet: `illustrazioni/stile-pastello/scuola/scuola-stylesheet-gpt26.png` (GPT Image 2.6 Sunburst, 3:2, 2K): facciata 3/4, prospetto frontale, vista dall'alto con ala a L, vista dal basso, 6 dettagli (finestra con persiane aperte/chiuse, porta aperta/chiusa, grondaia, cancello), palette. Limiti noti: la vista dal basso è molto inclinata e il "prospetto frontale" non è perfettamente piatto.
- Pagine 1, 2 e 3 (già fatte) hanno la scuola leggermente diversa: da ripassare con questi riferimenti se si vuole coerenza totale.
- Design fisso: edificio a un piano, intonaco ocra, tetto a tegole di terracotta con cornice bianca, grondaia tonda e un pluviale; facciata cortile da sinistra a destra = finestra, porta, finestra (due finestre identiche: cornice bianca, telaio verde-acqua a griglia 3x2, persiane verde salvia aperte); porta verde-acqua a 6 vetri nella metà alta, aperta, con un gradino e vaso di terracotta; ala più bassa a destra ad angolo retto; ulivo con panchina rotonda in pietra a sinistra; muretto con pilastri bianchi e cancello verde a destra. Nessuna scritta sul muro.

## Note di lavoro
- OpenArt: GPT Image 2.5 e 2.6 esistono (Sunburst = qualità, Flare = velocità). I riferimenti vanno **ridotti** (JPEG ~2000 px): le PNG 4K da 4608x3712 fanno fallire GPT con "upstream_unavailable".
- Generazione immagini con OpenArt (MCP).
- Convenzione nomi: `pNN-<soggetto>-<formato>-<versione>-<modello>.png`.
- La scritta «PUM!» deve essere sempre uguale in tutto il libro: va decisa una volta (lettering) e riusata.
