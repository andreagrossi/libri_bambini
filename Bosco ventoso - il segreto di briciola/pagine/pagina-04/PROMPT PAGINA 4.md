# PROMPT — Pagina 4 · Il cinghiale

Scena in [SCENA PAGINA 4.md](SCENA%20PAGINA%204.md) · regole generali in [REGIA.md](../../REGIA.md)

**Questa pagina ha due tavole:**

- `pagina-04-cerca.png` — **cinematografica, a tutto campo**: il cinghiale che cerca
  da mangiare nella nebbia del mattino. Copre *«Una mattina arrivò un grosso
  cinghiale. Cercava qualcosa da mangiare… Annusò qua. Annusò là.»*
- `pagina-04-uffa.png` — tavola normale su carta bianca: lo scoppio e il cameo di
  Brio. Copre *«Poi alzò il muso e spalancò la bocca… Poco più in là, il coniglietto
  Brio abbassò le lunghe orecchie.»*

Non sono gemelle come a pagina 3: sono **due momenti in sequenza**, e sono volutamente
diverse di trattamento. La prima è piena, nebbiosa, silenziosa; la seconda è bianca e
rumorosa. Il salto fra le due *è* la battuta.

**Riferimenti:** `irPOM2ZZZaFjhrbWMDHC` (pagina 1, tavolozza) su entrambe;
`RJ8pQtOhxFUeEFGM5XHK` (Brio) solo sulla seconda.

| | Prompt | Inquadratura | Esito | File |
|---|---|---|---|---|
| **A** | dal basso, il cinghiale sovrasta | G | buona base; orecchie di Brio dritte, grugno rosa | [OpenArt](https://cdn.openart.ai/openart-ai/production/2026-10/create-image/YVj4F4oBzyknZAzorXZX/image_1790976188864_71831e91_1790976190523_e44e5540.png) |
| **B** | campo medio, i due alle estremità | C | scartato: schema identico alla pagina 2, cinghiale troppo piccolo | [OpenArt](https://cdn.openart.ai/openart-ai/production/2026-10/create-image/YVj4F4oBzyknZAzorXZX/image_1790976189937_18361bdc_1790976191039_82a7564e.png) |
| **C** | a picco dall'alto | H | scartato per questa pagina, ma **riuscito**: vedi sotto | [OpenArt](https://cdn.openart.ai/openart-ai/production/2026-10/create-image/YVj4F4oBzyknZAzorXZX/image_1790976195043_40a164d7_1790976195973_2845118e.png) |
| **A2** | A + orecchie giù, grugno freddo | G | **✅ SCELTO** — rosso 0, autunno 3, bianco-sx 82,3% | `pagina-04-uffa.png` |
| **CINE** | la ricerca, a tutto campo | — | **✅ SCELTO** — bianco puro 0,17%, bordi pieni | `pagina-04-cerca.png` |

---

## CINE — ✅ la tavola cinematografica

> A children's book illustration in exactly the same hand as the reference image: loose, expressive pencil lines and thin watery washes of colour, slightly wobbly, soft irregular edges, the same cool fresh green palette — fresh yellow-greens near, muted blue-greens far, soft grey-brown bark, never golden. But unlike the reference, this one is a full painted picture that reaches every edge.
> THERE IS NO WHITE PAPER ANYWHERE IN THIS PICTURE. Every square inch carries a wash, right out to all four edges and into all four corners. The palest passages — the morning mist, the far air between the trunks — are still a visible tint of cool green-grey, never bare paper. It is empty the way air is empty, not the way paper is empty.
> SCENE: Early morning deep in a wood, with a low mist lying between the trees, and a big wild boar working his way across the forest floor looking for something to eat.
> To the RIGHT of centre, large and near, the boar: a heavy barrel body seen three quarters from behind and the side, short stumpy legs planted in the leaf litter, bristles drawn as little pencil strokes over grey-brown washes with a cool, never warm, undertone. His head is DOWN, his snout pushed right into the soft earth, one ear forward and one back, his eyes half shut while he works. He is absorbed and faintly disappointed. He is not fierce in any way — no long tusks, no bared teeth, no frown. His snout and face are clean cool grey-brown, with no pink, no red, no crimson, no purple and no dark stains of any kind on them, and there are no berries anywhere in the picture.
> Under and around him the ground tells the story: three or four fresh shallow holes rooted up in the dark soil, soil thrown in little fans, leaves pushed aside, a tuft of grass pulled loose and dropped, one bare pale root uncovered and left alone. He has tried here, and here, and here, and nothing was any good.
> The LEFT HALF of the picture is calm and almost empty: the forest floor running away from us into the mist, soft and low in contrast, with only a faint wash of fallen leaves, one small stone and the dim shapes of far trunks dissolving in the haze. Nothing sharp, nothing dark, nothing detailed over there — but it is all painted, all tinted, never white.
> Behind everything, the trunks of big trees rising out of frame, growing paler and bluer as they go back, and a canopy of soft green washes closing the top of the picture.
> In the fifty per cent of the width right in the middle there is no tree trunk and nothing tall or upright — only mist, low ground and open air.
> There is no wind: nothing is bent, nothing is flying, there are no curls or lines in the air.
> Late spring: every leaf is green, and there is not one orange, rust, ochre, tan, brown or autumn-coloured leaf anywhere. No mushrooms, no acorns, no nuts.
> MOOD: A big hungry animal alone in the early mist, turning over the whole wood and finding nothing he fancies, with the day not yet properly begun.
> No borders, no frames, no vignette, no white edges of any kind. No text, no letters, no words anywhere in the image. No human objects, no clothing, no furniture.

**Le quattro differenze di una tavola cinematografica** (da riusare su pagina 14 e 18):

1. **Sparisce il blocco di chiusura con la vignetta** che dissolve nel bianco: è il
   contrario di quello che serve. Al suo posto, *no borders, no frames, no vignette,
   no white edges of any kind*.
2. **La clausola del niente carta**, in maiuscolo e ripetuta due volte. La frase
   decisiva è *«It is empty the way air is empty, not the way paper is empty»*: senza
   quella, «nebbia pallidissima» viene letto come permesso di lasciare il foglio.
   Risultato: **0,17%** di bianco puro, bordi con luminanza media 210 e minima 27.
3. **La zona calma si dichiara, ma resta dipinta**: *«soft and low in contrast…
   nothing sharp, nothing dark, nothing detailed over there — but it is all painted,
   all tinted, never white»*. È lì che va il testo quando si sposta la tavola su un
   lato.
4. **La mezzeria si tiene libera in positivo**: *«in the fifty per cent of the width
   right in the middle there is no tree trunk and nothing tall or upright»*. Mai
   nominare la piega.

**Il ritaglio è diverso.** `taglia2a1.py` sceglie dove tagliare contando l'inchiostro
riga per riga, e su una tavola a tutto campo ogni riga ne ha: la misura non vuol dire
niente e il taglio può arrivare a mangiare un personaggio. Le cinematografiche si
tagliano **centrate**, 160 px sopra e 160 sotto:

```bash
python3 -c "
from PIL import Image; import sys
im=Image.open(sys.argv[1]); w,h=im.size; hn=round(w/2); y=(h-hn)//2
im.crop((0,y,w,y+hn)).save(sys.argv[1].replace('.png','-2a1.png'))" tavola.png
```

Conseguenza sul prompt: niente di importante nel 5% in alto e in basso.

---

## A2 — ✅ la tavola con Brio

Correzione della A, usata come riferimento.

> Redraw the picture in the reference image exactly as it is — same composition, same big boar on the right with his snout lifted and his mouth open, same ferns, same rooted-up soil, same pale trunks behind, same empty white paper down the left-hand side, same style, same colours, same soft watercolour edges. Change only the rabbit, and two small details.
> The little cream rabbit behind the ferns: his two long ears must NOT stand up. They are folded backwards and lie flat down along his back, the tips reaching past his shoulders, so that the top of his head is low and smooth and rounded. That is the only thing he is doing, and it is the whole point of him. His eyes are half closed and he is looking sideways toward the boar, perfectly still, not startled, not scared — just resigned, like somebody who has seen this happen before and knows exactly what comes next. He stays exactly the same size and in exactly the same place.
> The boar's snout: keep the same shape, but paint it in the same cool grey-brown as the rest of him, only a shade lighter, with no pink and no rosy tint. The inside of his open mouth is a soft pale greyish rose, barely tinted, nothing bright and nothing red.
> On the ground, the one brown fallen leaf near the bottom is green like all the others.
> Everything else in the picture stays exactly where it is and exactly as it is — the boar's size, his pose, his screwed-up eyes, his laid-back ears, the ferns, the soil, the white space. Late spring: every leaf is green, and there is not one orange, rust, ochre, tan, brown or autumn-coloured leaf anywhere. No text, no letters, no words anywhere in the image. No borders, no frames.

**Le orecchie.** Nella A e nella B Brio è venuto con le orecchie dritte, e le orecchie
abbassate sono **tutta la sua recitazione**: senza quelle è un coniglietto qualunque
che guarda un cinghiale, con quelle è un personaggio che sa già come va a finire. Il
modello mette le orecchie dritte per default perché «coniglio». La frase che funziona
non è «le orecchie sono abbassate» ma la descrizione del gesto: *«folded backwards and
lie flat down along his back, the tips reaching past his shoulders, so that the top of
his head is low and smooth and rounded»*, più *«that is the only thing he is doing,
and it is the whole point of him»*.

**Il grugno rosa.** Il cinghiale è venuto col grugno rosa acceso. Non era sangue — il
divieto sul rosso aveva funzionato — ma un grugno rosa è comunque un accento caldo su
un animale che deve restare freddo, e il libro ha un solo caldo (pagina 10). Risolto
dicendo di dipingerlo *«in the same cool grey-brown as the rest of him, only a shade
lighter»*.

---

## A — la prima versione (superata)

Identica alla A2 ma senza le correzioni. Il prompt è quello completo della scena, con
i rapporti di dimensione: *«the boar's head on its own is bigger than the whole rabbit,
the rabbit's ears when they stand up would only reach the boar's knee, and the fern
fronds come up to the boar's belly and hide most of the rabbit»*. Quella parte ha
funzionato al primo colpo: la scala è giusta e non è stata toccata.

## B — campo medio laterale (scartato)

I due animali alle due estremità, terreno vuoto in mezzo.

**Perché è stato scartato.** Due motivi. È **lo stesso schema compositivo della
pagina 2** — un soggetto per bordo e il vuoto in mezzo — e due pagine su quattro con
la stessa impostazione sono l'inizio della monotonia che aveva distrutto la prima
serie. E il cinghiale, visto da lontano e in piano, non è più enorme: senza
sproporzione la pagina non fa ridere.

**Da tenere:** è la più pulita delle tre (90,1% di bianco a sinistra, piega 0,1).

## C — a picco dall'alto (scartato per questa pagina)

Il dorso enorme visto da sopra, Brio appiattito fra le felci.

**Perché è stato scartato.** Dall'alto la bocca spalancata quasi non si legge, e lo
scoppio è il senso della pagina.

**Perché conta lo stesso.** È l'unica delle tre in cui **le orecchie sono venute giù
da sole** — appiattito dall'alto, il coniglio le abbassa naturalmente. E soprattutto
dimostra che **la veduta a picco funziona su questo bosco**, al contrario del volo
d'uccello scartato a pagina 3: la differenza è l'altezza. Da sopra le chiome vengono
broccoli; da due metri si legge tutto. La pagina 7, il nido visto dall'alto, può
usare questa inquadratura.

---

## Esito

| | caldo (R−B) | bianco a sinistra | rosso | autunno |
|---|---|---|---|---|
| pagina 1 (riferimento) | +11,6 | — | — | 750 |
| A | +14,1 | 81,5% | 17 | 17 |
| B | +18,6 | 90,1% | 0 | 0 |
| C | +13,7 | 85,9% | 0 | 0 |
| **A2 (uffa)** | **+15,2** | **82,3%** | **0** | **3** |
| **CINE (cerca)** | **+7,0** | — (a tutto campo) | **0** | **0** |

La cinematografica è più fredda delle altre (+7,0 contro +11,6) ed è giusto così: è
nebbia del primo mattino, e il freddo lì è atmosfera, non deriva di tinta.

File: `pagina-04-cerca.png` e `pagina-04-uffa.png` (5504×3072) più le `-2a1`
(5504×2752). La cinematografica è tagliata **centrata**, 160/160; quella bianca con
lo script, 165/155.
