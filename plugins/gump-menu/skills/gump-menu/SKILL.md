---
name: gump-menu
description: Scrive, controlla e impagina menu in italiano per ristoranti, bar, pizzerie ed enoteche, con allergeni, prezzi, food cost, stampa e versione per il QR. Usare quando l'utente chiede un menu, una carta dei vini, una lista dei cocktail, un menu degustazione o digitale, o vuole controllare gli allergeni o i margini di un menu.
---

# Menu per la ristorazione

Il menu è un documento di vendita: quasi ogni cliente lo legge prima di spendere. Va progettato così, non come un elenco.

## 1. Raccogliere le informazioni

Servono: tipo di locale e fascia di prezzo, uso (carta, tovaglietta, parete, QR), piatti con prezzi, allergeni per piatto, logo e colori se esistono. Chiedere solo ciò che manca. Se l'utente ha già dato i piatti, partire e segnare i vuoti.

Non inventare mai allergeni, provenienze, produttori o prezzi. Un dato che manca si scrive nell'elenco delle cose da confermare.

## 2. Ordinare

Seguire il pasto: antipasti, primi, secondi, contorni, dolci, bevande. Carta dei vini separata oltre le 25 etichette circa.

Come regola pratica, circa sette voci per categoria. Oltre dieci, proporre quali togliere e perché.

## 3. Descrizioni e prezzi

Da 8 a 15 parole. Nominare tecnica, ingrediente o provenienza solo se l'utente l'ha confermata. Evitare «delizioso», «squisito», «il nostro famoso» e i punti esclamativi.

Prezzo subito dopo la descrizione, stesso corpo, senza colonna a destra e puntini. Altre regole in `references/prezzi-e-lettura.md`.

## 4. Allergeni

Leggere `references/allergeni.md` prima di consegnare qualsiasi menu. Dagli ingredienti si possono suggerire allergeni probabili, ma vanno presentati come da confermare: la conferma è del ristoratore.

## 5. Food cost, se ci sono i costi

    food cost % = costo delle materie prime / prezzo di vendita al netto dell'IVA x 100
    margine     = prezzo di vendita al netto dell'IVA - costo delle materie prime

Il prezzo in menu comprende l'IVA: va tolta prima del calcolo (di norma 10% per la somministrazione in Italia; se l'utente ha un caso diverso, usare la sua aliquota). Con i dati di vendita, usare `references/analisi-vendite.md`.

## 6. Impaginare

Usare i modelli in `references/pagine.md` e creare due file con gli stessi contenuti: `menu-stampa.html` (A4) e `menu-telefono.html` (per il QR). Se non si possono creare file, dare il codice delle due pagine nella risposta.

Dopo averli scritti, rileggerli e controllare che:

- piatti, prezzi e codici siano uguali nelle due pagine e uguali a quelli dell'utente;
- ogni codice di allergene sia tra 1 e 14;
- ogni piatto senza allergeni o senza prezzo compaia nell'elenco delle cose da confermare.

Quando cambia un prezzo o un piatto, aggiornare entrambi i file.

Per la tipografia, seguire `references/stampa.md`.

## 7. Prima di consegnare

- Prezzi e nomi dei piatti confrontati uno per uno con quelli dell'utente.
- Allergeni confermati dal ristoratore, o segnati come da confermare.
- Prodotti decongelati, coperto e servizio indicati, se ci sono.
- Testo leggibile con poca luce: almeno 10 punti su carta, 16 pixel sul telefono.
- Elenco delle cose da confermare in fondo alla risposta.
