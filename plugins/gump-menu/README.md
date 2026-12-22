# Gump Menu

Aiuta Claude a scrivere e impaginare il menu di un ristorante, un bar, una pizzeria o un'enoteca, in italiano e con le regole italiane sugli allergeni.

## Cosa fa

- Ordina le sezioni e riduce le voci di troppo.
- Scrive descrizioni brevi, senza aggettivi vuoti e senza inventare provenienze.
- Sistema la presentazione dei prezzi.
- Segnala gli allergeni mancanti e prepara la legenda dei quattordici previsti dal Regolamento UE 1169/2011.
- Calcola food cost e margine per piatto, se gli dai i costi.
- Crea due pagine dallo stesso file di contenuti: una A4 per la stampa e una per il telefono, da collegare a un QR.

## Installazione

```
/plugin install gump-menu --marketplace studiogump/skill
```

## Come si usa

Chiedi, per esempio: «Fai il menu della mia trattoria, questi sono i piatti» oppure «Controlla gli allergeni di questo menu».

## Cosa esegue

Uno script Python, `genera_menu.py`, che legge un file JSON sul tuo computer e scrive due file HTML accanto. Usa solo la libreria standard di Python 3. Non si collega a internet, non raccoglie dati e non ne manda.

## Limiti

Il contenuto del menu, allergeni compresi, resta responsabilità del ristoratore, che deve verificarlo prima di stampare. Questo plugin non è una consulenza legale o sanitaria.

## Licenza

MIT. Assistenza: apri una segnalazione nel repository.
