# Il segreto di Briciola — le scelte fatte

Memoria di progetto: cosa è stato deciso, e perché. Serve a non rifare da capo
il ragionamento fra sei mesi o sul libro successivo della serie.

---

## 1. La serie

*Bosco Ventoso* è una serie. Primo titolo uscito: **Brio impara ad ascoltare**
(*La Forêt des Vents — Brio apprend à écouter*, 65 pagine, Canva, quadrato
22×22 cm, edizione francese). Questo è il secondo.

**Regola condivisa dell'universo:** nel bosco si parla piano, altrimenti il vento
si arrabbia e porta via tutto, parole comprese. Nel libro di Brio il protagonista
impara a tacere; qui Briciola impara a farsi sentire. Stessa regola, movimento
opposto.

La bibbia di stile ricavata dal libro di Brio è in
`Brio - stile e prompt (riferimento).md` — 43 prompt originali, modello
Nano Banana Pro, blocchi invarianti in apertura e chiusura.

---

## 2. Il personaggio

**Briciola è una cinciarella** — piume blu, petto giallo. Deciso dall'autore,
non è negoziabile: non riproporre il grigio né chiedere di desaturarla. In un
libro dove tutto il resto è crema e verde tenue, il suo colore è un fatto di
specie, non un accento grafico.

La scheda personaggio è su OpenArt, id `M6W6LwoEEmIZOTmp0Lwy`, e va allegata
come riferimento a ogni generazione in cui Briciola compare.

**Brio compare in un cameo** (tavola 4): il coniglietto che abbassa le orecchie
perché sa già cosa sta per capitare al cinghiale. Nel testo è nominato come
«il coniglietto Brio» e non solo «Brio»: chi non ha letto il primo libro
altrimenti incontra un nome senza spiegazione a metà scena.
Riferimento `RQhAEpVxX4Oa298tW9aA`.

---

## 3. Lo stile

**Modello: Nano Banana Pro**, `image2image`, 16:9, risoluzione 4K
(5504×3072). Scartato GPT Image 2.5 Sunburst: fa immagini più belle ma
*airbrushate* — sfumature digitali lisce, sfondo sfocato come da obiettivo,
bagliori, ogni foglia disegnata e simmetrica. Sembra un rendering 3D, non carta.
Unica eccezione in cui Sunburst restava avanti: le composizioni molto simmetriche.

Il rimedio all'aerografo è una clausola esplicita nel prompt: matita visibile e
storta che non segue il colore, lavaggi irregolari con bordi duri e aloni, zone
non dipinte, resa opaca da stampa — più i divieti per nome (*no smooth digital
gradients, no glow, no lens blur, no depth of field, no 3D rendering, no glossy
finish, no perfectly symmetrical leaves*).

**Convenzioni grafiche del libro:**
- Il **canto** è un nastro morbido e arrotondato, azzurro-crema-verde tenue.
- Il **vento** è linee di matita grigia, più dritte e orizzontali.
  I due non vanno mai confusi: è la distinzione su cui regge tutto il finale.
  Si toccano una volta sola, nella tavola 18, ed è il punto del libro.
- **Un solo lavaggio caldo** in tutto il libro: il calduccio della tavola 10.
  Il petto del pettirosso è l'unico altro caldo, è un fatto di specie e va
  tenuto spento.
- Briciola è la cosa più piccola della pagina, tranne nelle tavole 8, 10, 14, 15, 16.
- Il vento non è mai un personaggio con la faccia.

---

## 4. Due trappole di vocabolario (scoperte sul campo)

**Mai nominare la piega.** Le parole *fold, crease, seam, spread, double-page,
two pages, centre line* non devono comparire nel prompt **nemmeno negate**. Il
generatore disegna quello che legge: scrivere «no fold» produce una piega, e nel
caso peggiore divide l'immagine in due pannelli con tinte diverse. La mezzeria si
tiene libera solo in positivo — un foglio unico di tono uniforme, i soggetti
raggruppati vicino ai due bordi.

**Mai scrivere «TEXT AREA».** Faceva disegnare *un'area*: un fumetto vuoto
perfettamente rifinito accanto al cinghiale, un rettangolo fantasma su un'altra
tavola. La formula che funziona è descrittiva: «tutto l'angolo in alto a sinistra
è semplicemente carta bianca, non c'è nulla, nemmeno il lavaggio più tenue».

Verifica automatica della piega, da lanciare su ogni tavola nuova:

```bash
python3 -c "
from PIL import Image; import numpy as np, sys
a=np.asarray(Image.open(sys.argv[1]).convert('L'),dtype=float); c=a.shape[1]//2
print(round(a[:,c-200:c-120].mean()-a[:,c-40:c+40].mean(axis=0).min(),1))" tavola.png
```
Sotto 6 va bene. Le 19 tavole della prima serie stavano fra −4,7 e +3,7.

---

## 5. Il formato

Il libro è a **19 doppie pagine**, non a pagine singole. La doppia pagina è
nata provando il formato orizzontale e scoprendo che permette una cosa che il
quadrato non permetteva: il filo del canto che **attraversa fisicamente la
piega** portando l'occhio da Briciola al nido. Il bambino segue la riga con il
dito da una pagina all'altra.

**Deciso:** due pagine quadrate affiancate sono 2:1, e Nano Banana Pro non offre
il 2:1 (i formati vicini sono 16:9 e 21:9). Si genera **16:9 a 4K e si taglia il
10% in altezza**, da 5504×3072 a 5504×2752. Conseguenza sui prompt: niente di
importante nel 5% superiore e inferiore della tavola.

---

## 6. Il testo non sta dentro l'immagine

Provato e scartato: il modello ridisegna le lettere da zero ogni volta, su 19
tavole il carattere balla e su un libro stampato sembra un errore di stampa.

**Le illustrazioni sono mute e il testo si compone dopo.** Vantaggi: font
identico garantito, corpo e interlinea ritoccabili dopo aver visto la pagina
stampata, ed edizioni francese e inglese senza rigenerare una sola
illustrazione — che sugli altri titoli della serie è esattamente ciò che serve.

**Font: Quicksand Medium** (in `font/`), tondo e morbido, il più vicino a quello
usato per Brio.

**L'impaginazione la fa l'autore a mano** (scelta del 30/09/2026). Era stata
scritta una `impagina.py` che calcolava la mappa dell'inchiostro e piazzava il
testo da sola nel rettangolo di carta più pulito; è stata cancellata. La
conseguenza pratica è che **il prompt deve riservare l'area bianca, e riservarla
larga**: se la tavola non lascia posto, non c'è più un algoritmo che rimedia. Per
questo in `Briciola - prompt v4 tavole mute.md` ogni tavola ha un'ampiezza
dichiarata (S/M/L) tarata sulle parole di quella pagina.

Due vincoli che restano dell'epoca automatica, perché sono veri comunque:
il testo non deve mai attraversare la fascia centrale (46%–54% della larghezza),
e sopra un lavaggio verde pallido si legge benissimo — solo l'inchiostro vero
(grigio sotto 208) impedisce la lettura.

---

## 7. Il finale

> ⚠️ **Rivisto il 13/10/2026** (vedi §11): la pagina 17 (il cinghiale) è stata tolta; restano **due** pagine finali.

Il finale originale — il vento che smette di arrabbiarsi e resta ad ascoltare —
era quasi parola per parola quello di Brio. Sostituito da **tre pagine in
sequenza**, che fanno tre lavori diversi:

1. **Il cinghiale torna** (p. 17). Conseguenza, non finale: il mondo è cambiato.
   Veloce e comica. Paga il debito narrativo lasciato aperto a pagina 4.
2. **Il vento porta il canto** (p. 18). Il picco. Il vento non ascolta soltanto:
   prende la voce di Briciola e la porta in fondo al bosco. Graficamente i
   nastri e le linee di matita viaggiano insieme per la prima volta — stesso
   gesto della tempesta, senso rovesciato. Assorbe il vecchio finale invece di
   sommarsi.
3. **Il prossimo** (p. 19). Ultima pagina, quasi muta. Un altro uccellino apre il
   becco e lo richiude, esattamente come Briciola a pagina 2, e lei si mette a
   cantare per lui. Il ritornello torna un'ultima volta addosso a qualcun altro.

L'ordine conta: la comica prima, il lirico dopo, il silenzio alla fine.
Tre finali di fila si sgonfiano solo se sono tutti dello stesso tipo.

---

## 8. Il ritornello

«Aprì il becco. E lo richiuse.» compare a **pagina 2** (paura, all'imperfetto
perché è un'abitudine), a **pagina 8** (esitazione davanti al nido, al passato
remoto perché è una volta sola), **si rompe** alla fine della stessa pagina 8
(«Questa volta non lo richiuse»), e **torna a pagina 19** su un altro uccellino.
È il gancio che fa «leggere» il libro ai bambini che non sanno leggere: non va
tolto né parafrasato.

Si rovescia una quarta volta a **pagina 17**, addosso al cinghiale, che la bocca
la chiude per ascoltare invece che per paura.

---

## 9. Perché il canto non fa arrabbiare il vento

È il cardine del libro e per due stesure era rimasto implicito. La regola di
pagina 3 dice che il vento porta via chi fa rumore; Briciola risolve facendo
rumore. Il testo sembrava contraddirsi.

La riga che chiude il cerchio è a **pagina 9**: il filo di canto esce «piano
piano, proprio come si parla a Bosco Ventoso». Briciola non viola la legge del
bosco, la rispetta meglio di tutti. Senza quella riga, «il vento non venne» a
pagina 10 sembra un caso. **Non toglierla.**

---

## 10. La ripartenza del 30 settembre 2026

La storia è stata riscritta dall'autore da 28 pagine singole a **19 doppie**, e
poi ripulita in due passaggi (meno frasi mozze, sei correzioni editoriali).
`STORIA.md` è l'unica versione valida: 19 pagine, 654 parole.

Le 19 tavole 4K generate sulla vecchia struttura **sono state cancellate**,
insieme alle pagine già composte, al PDF, a `impagina.py` e al vecchio
manoscritto. Motivo: la nuova paginazione non le rispettava più — erano sparite
la pagina del tasso e quella del coniglio da solo, il cinghiale e Brio si erano
fusi, e tre pagine nuove non avevano illustrazione. Tenerne 13 su 19 avrebbe
significato lavorare intorno a vincoli vecchi.

**La copertina e la quarta di copertina sono state tenute:** nessuna delle
modifiche al testo le tocca.

I prompt nuovi sono in `Briciola - prompt v4 tavole mute.md`.

---

## 11. Cosa resta da fare

- Generare le 19 tavole con i prompt v4, verificando piega e area bianca su ognuna.
- Tagliare il 10% in altezza (5504×3072 → 5504×2752).
- Quarta di copertina: il retro è pronto e vuoto al centro, manca il testo di
  presentazione.
- Nota dell'autore e pagina con gli altri titoli, come in Brio.
- Edizioni francese e inglese: le illustrazioni sono mute, basta tradurre.

---

## 11. Il finale rivisto (13/10/2026)

L'autore ha avvertito un **doppio finale** e ha scelto tra il cinghiale (vecchia pagina 17) e l'uccellino (vecchia pagina 19). **Ha tenuto l'uccellino**.
`STORIA.md` passa da **19 a 18 pagine**; il testo del cinghiale è in `archivio/pagina-17-cinghiale-tolta-2026-10-13.md`.

**Nuova numerazione del finale**

| Prima | Ora | Che cosa |
|---|---|---|
| 16 | 16 | Briciola canta per i piccoli e per mamma pettirosso («anche per sé») |
| 17 | — | il cinghiale torna *(tolta)* |
| 18 | **17** | il vento porta il canto (il picco) |
| 19 | **18** | l'uccellino piccolo piccolo (la coda) |

**Perché regge meglio:** 16 → 17 → 18 è un solo movimento — canta, il vento porta il canto in fondo al bosco, lei lo passa al prossimo — senza il salto di
«Qualche giorno dopo» e senza un nuovo personaggio nel mezzo. Il picco (17) è lirico, la coda (18) è quasi muta: «tre finali di fila si sgonfiano solo se sono
tutti dello stesso tipo» (§7) — qui sono due, e di tipi diversi.

**Cosa si perde:** il debito del cinghiale (pagine 4-5), il ritornello rovesciato su di lui (§8), la logica «il vento arriva per il rumore e trova la musica»
(a pagina 10 «il vento non venne» perché il canto era piano; a pagina 17 arriva dopo il primo canto pieno di pagina 16).

**Nei file storici** (SCENA, PROMPT, REGIA, DECISIONI scritti prima del 13/10) «pagina 18» e «pagina 19» indicano la **vecchia numerazione**: 18 = vento (ora 17),
19 = uccellino (ora 18). Le tavole del cinghiale sono in `pagine/scartata-17-1-cinghiale/` e `pagine/scartata-17-2-cinghiale-e-briciola/`.

### Aggiornamento dello stesso giorno (13/10/2026): la pagina del vento esce, l'uccellino si divide in due

Dopo aver tolto il cinghiale, l'autore ha **trasformato anche la pagina del vento**: la pagina 17 diventa *«Qualche giorno dopo, Briciola vide un uccellino piccolo piccolo, tutto solo
su un ramo. Apriva il becco. E lo richiudeva subito. Senza fare neanche un suono»* e la 18 *«Briciola non disse niente. Si avvicinò piano piano. E si mise a cantare piano, soltanto per lui»*.

| Pagina | Che cosa |
|---|---|
| 16 | Briciola canta per i piccoli e per mamma pettirosso («anche per sé») |
| **17** | **un uccellino tutto solo** apre il becco e lo richiude, senza un suono *(specchio di pagina 2)* |
| **18** | **Briciola si avvicina e canta piano, soltanto per lui** *(ultima riga del libro)* |

**Cosa si perde:** la pagina in cui **il vento porta il canto** — la risposta alla paura di pagina 2 («E se al vento non piace la mia voce?») e **l'unico punto in cui vento e canto si toccano** (§7, §9). Il vento,
dopo pagina 5-6, non ricompare. Testo in `archivio/pagina-vento-tolta-2026-10-13.md`, tavole in `pagine/scartata-17-vento/`. **Opzione per recuperarlo** senza una pagina intera: una riga in fondo alla 18, o un ricciolo di matita grigia nell'immagine
(non applicata: decisione dell'autore).
