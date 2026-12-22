# Modelli delle due pagine

Le due pagine hanno la stessa struttura e gli stessi contenuti. Cambia solo il blocco `<style>`. Non servono script, font esterni o collegamenti a internet.

## Struttura

Sostituire le parti in maiuscolo e ripetere sezioni e piatti quanto serve.

```html
<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Menu, NOME DEL LOCALE</title>
<style>
STILE
</style>
</head>
<body>
<header><h1>NOME DEL LOCALE</h1><p>SOTTOTITOLO</p></header>
<main>
<section><h2>Primi</h2>
<p class="piatto"><span class="nome">Tortelli di patate</span> Pasta fresca ripiena, condita con ragù di carne. 12 <span class="codici">(1, 3, 7, 9, 12)</span></p>
<p class="piatto"><span class="nome">Spaghetti alle vongole*</span> Aglio, prezzemolo e vino bianco. 15 <span class="codici">(1, 12, 14)</span></p>
</section>
</main>
<footer>
<p>Prezzi in euro. Coperto 2.</p>
<p>* Prodotto decongelato.</p>
<p>Allergeni: 1 Glutine, 2 Crostacei, 3 Uova, 4 Pesce, 5 Arachidi, 6 Soia, 7 Latte, 8 Frutta a guscio, 9 Sedano, 10 Senape, 11 Sesamo, 12 Solfiti, 13 Lupini, 14 Molluschi.</p>
</footer>
</body>
</html>
```

## Regole per riempirla

- Ordine dentro ogni piatto: nome, descrizione, prezzo, codici degli allergeni.
- I codici vanno in ordine crescente e solo da 1 a 14.
- Allergeni non ancora confermati: al posto dei codici scrivere `(allergeni: chiedere al personale)`.
- Nessun allergene, confermato dal ristoratore: togliere lo `<span class="codici">`.
- Prodotto decongelato: asterisco dopo il nome. La nota in fondo resta solo se c'è almeno un asterisco.
- Togliere il sottotitolo e le note che l'utente non ha dato. Il coperto dell'esempio non va mai lasciato per errore.
- Nei testi scrivere `&amp;` per «&», `&lt;` per «<» e `&gt;` per «>».

## Stile di menu-stampa.html

```css
@page{size:A4;margin:18mm 20mm}
@media screen{body{max-width:210mm;padding:18mm 20mm}}
*{box-sizing:border-box}
body{margin:0;color:#1c1b19;background:#fff;font-family:Georgia,'Times New Roman',serif;font-size:11pt;line-height:1.4}
h1,h2,p{margin:0}
header{text-align:center;margin-bottom:9mm}
h1{font-weight:400;font-size:30pt;line-height:1.1}
h2{font-weight:400;font-size:16pt;margin:7mm 0 3mm;padding-bottom:1mm;border-bottom:1px solid #1c1b19;break-after:avoid}
.piatto{margin-bottom:3mm;break-inside:avoid}
.nome{font-weight:700}
.codici{font-size:.8em;color:#55524c}
footer{margin-top:9mm;font-size:10pt;color:#45423d}
```

## Stile di menu-telefono.html

```css
*{box-sizing:border-box}
body{margin:0 auto;max-width:38rem;padding:28px 20px 48px;color:#1c1b19;background:#fff;font-family:Georgia,'Times New Roman',serif;font-size:17px;line-height:1.5}
h1,h2,p{margin:0}
header{margin-bottom:28px}
h1{font-weight:400;font-size:34px;line-height:1.1}
h2{font-weight:400;font-size:23px;margin:36px 0 14px;padding-bottom:6px;border-bottom:1px solid #1c1b19}
.piatto{margin-bottom:18px}
.nome{font-weight:700}
.codici{font-size:16px;color:#55524c}
footer{margin-top:40px;font-size:16px;color:#45423d}
footer p{margin-bottom:10px}
```

Se il locale ha colori e caratteri suoi, cambiarli nello stile di entrambe le pagine e tenere il testo ben leggibile sul fondo.
