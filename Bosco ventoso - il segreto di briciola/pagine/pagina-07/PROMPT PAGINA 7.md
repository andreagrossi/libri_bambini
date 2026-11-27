# PROMPT — Pagina 7 · Il nido

Scena in [SCENA PAGINA 7.md](SCENA%20PAGINA%207.md) · regole generali in [REGIA.md](../../REGIA.md)

**Modello:** `nano-banana-pro` · `image2image` · **21:9 · 4K** (6336×2688)
**Riferimenti:** `irPOM2ZZZaFjhrbWMDHC` (pagina 1, tinta) + `XCRQcRUPaDnQyK2YXv1z` (Briciola) —
elenco verificato nella risposta, arrivati entrambi.

**Stato: in attesa di scelta dell'autore fra B e C.**

| | Inquadratura | Esito | caldo (pesca/arancio) | Briciola tagliata dal 2:1 | File |
|---|---|---|---|---|---|
| **A** | «a picco» (H) | **non è davvero dall'alto**: il nido è visto di lato, leggermente rialzato; Briciola è grande quanto i pulcini e **finisce sul bordo sinistro** | 43.053 px | **29,7%** | `prove/A-a-picco.png` |
| **B** | dettaglio (E) | i tre pulcini grandi e chiarissimi, Briciola piccola e lontana in alto a sinistra; il più pulito per il testo (bianco 89% nel terzo sinistro) | **52.155 px** | 0,1% | `prove/B-dettaglio.png` |
| **C** | da dietro Briciola (D) | Briciola grande a sinistra che guarda giù, nido piccolo e lontano; la più forte come racconto, ma Briciola non è «la cosa più piccola»; il 2:1 le taglia la punta della coda | 40.027 px | 2,0% | `prove/C-dietro-briciola.png` |

**Difetto comune a tutte e tre: gli interni dei becchi sono arancio-pesca**, non crema come
chiesto. È il caldo che il libro riserva a pagina 10. In C anche l'esterno del becco è
giallo-arancio. Da correggere con un passaggio dedicato sulla tavola scelta.

**Cosa è andato bene:** nessun segno del suono nell'aria (il pianto è solo nei becchi
spalancati e negli occhi chiusi), nessun rosa (A: 2.439 px, B: 12.949 px in realtà sono i
becchi), colore pulito (malva 0,0% su tutte e tre), i tre pulcini sono davvero diversi fra
loro, il tronco esce dal bordo alto in tutte.

---

## Struttura comune dei tre prompt

Apertura (blocco di stile di Brio, verbatim) + riferimenti:

> A simple, playful children's book illustration. The style uses loose, expressive pencil sketches and thin watery washes of color, with characteristic imperfections — slightly wobbly lines, figures that are small and round and emotionally immediate, vast amounts of white space that make the characters feel tiny and alive within it. Pure white background, no exceptions. No human objects, no clothing, no furniture, no domestic elements of any kind. No text, no letters, no words anywhere in the image.
> The first reference image shows the true palette of this book: fresh yellow-greens, soft warm grey-brown, muted blue-green haze, neutral grey pencil, with no lilac, no mauve and no pink anywhere. The second reference image is the little blue tit Briciola: keep her colours and her round shape exactly as they are there.

Poi `SCENE:` (diverso per A, B, C, qui sotto), poi la chiusura comune:

> Early morning light, cool and clear, never golden. Late spring: every leaf is a true fresh leaf-green, and there is not one orange, rust, ochre, tan, brown or autumn-coloured leaf anywhere.
> MOOD: […]
> The entire composition fades organically into the pure white background at all edges through a soft, irregular watercolor vignette, each element becoming a progressively paler ghost-wash before disappearing entirely into the white. The white is not empty but luminous. No borders, no frames, no texture on the white areas — pure, absolute white negative space.

Il pezzo dei pulcini è identico nei tre (cambia solo la scala):

> […] three round, scruffy, grey-brown chaffinch chicks, with tufts of fluffy down sticking up, each with an enormous beak stretched wide open toward the sky and its eyes squeezed tight shut. **The insides of the beaks are pale cream, barely tinted, with no pink and no orange.** They are not alike: one beak points straight up, one is turned to the side, one chick leans against its brother. Their crying is told only by the open beaks and the shut eyes; the air around them is clear and empty.

(Nonostante la frase in grassetto, gli interni sono usciti arancio-pesca: ancora una volta
il modello ignora un'istruzione di colore data dentro un prompt lungo — vedi REGIA.)

## A — a picco

> SCENE: A small nest in a tree seen steeply from above, looking down from just above the branch where the blue tit sits. […] On the RIGHT-hand side, down in the fork of a great grey-brown trunk, a small round nest, a cup of twigs and moss, about as wide as the little bird's head is long and a little more. In it sit three […] chaffinch chicks, each about the size of Briciola herself […] Seen from above, each has an enormous beak stretched wide open toward us […] On the LEFT-hand side, up near the top, a thick grey-brown branch runs in from the left edge […] the small blue tit Briciola, seen from above and a little from the side, perfectly still, her round black eye open and her beak firmly shut, looking down toward the nest. […]

**Perché «a picco» non è venuta.** Come a pagina 5 (V1): anche senza tavola di riferimento,
il modello tiene la camera di lato. Chiedere la vista dall'alto con le parole non basta; a
pagina 4 la prova «a picco» era riuscita solo perché il soggetto (un cinghiale) ha una
schiena che dall'alto si legge. Un nido visto di lato è un nido.

## B — dettaglio

> SCENE: A very close view of a nest with three chicks, seen straight on at the height of the nest. […] In the RIGHT-hand half, large and close, a small nest […] drawn big enough that each one is about a third of the height of the picture. […] High up in the LEFT-hand half, far above the nest and very small, the little blue tit Briciola sits on a thick grey-brown branch that comes in from the left […] looking down toward the chicks. […] She is tiny compared with the chicks, who are close to us and she is far away. […]

MOOD: *Being so near to three tiny voices that you can see exactly how hard they are crying,
and somebody small and far away who has heard them too.*

## C — da dietro Briciola

> SCENE: Looking over the shoulder of a small bird at a nest below her. […] On the LEFT-hand side, close to us and drawn large, the small blue tit Briciola seen from behind and a little from the side, sitting on a thick grey-brown branch that comes in from the left edge […] her head is turned and tilted down toward the right, one round black eye just visible, her beak shut. She takes up about a third of the height of the picture. On the RIGHT-hand side, a good way off, lower down and much smaller, a small nest […] two branches below hers. […] Because they are far from us the chicks are drawn with less pencil, in pale soft washes. BETWEEN the two of them […] there is nothing but open air and bare white paper […]

MOOD: *Looking down at three tiny crying voices through the eyes of somebody who has no idea
what to do about them.*

**Nota sulla scala.** Qui Briciola è grande e i pulcini piccoli: è prospettiva, non errore, ma
contraddice la regola «Briciola è la cosa più piccola della pagina», che pagina 7 non ha fra
le eccezioni. Se C vince, l'eccezione va dichiarata.
