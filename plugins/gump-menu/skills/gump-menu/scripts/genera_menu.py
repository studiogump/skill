#!/usr/bin/env python3
"""Crea il menu per la stampa e per il telefono da un file JSON.

Uso: python3 genera_menu.py menu.json [cartella-di-uscita]
"""
import json
import sys
from html import escape
from pathlib import Path

ALLERGENI = {
    1: "Glutine", 2: "Crostacei", 3: "Uova", 4: "Pesce", 5: "Arachidi",
    6: "Soia", 7: "Latte", 8: "Frutta a guscio", 9: "Sedano", 10: "Senape",
    11: "Sesamo", 12: "Solfiti", 13: "Lupini", 14: "Molluschi",
}

STILE_COMUNE = """
*{box-sizing:border-box}
body{margin:0;color:#1c1b19;background:#fff;font-family:Georgia,'Times New Roman',serif}
h1,h2,p{margin:0}
h1{font-weight:400;line-height:1.1}
h2{font-weight:400;border-bottom:1px solid #1c1b19}
.piatto{break-inside:avoid}
.nome{font-weight:700}
.codici{font-size:.8em;color:#55524c;white-space:nowrap}
footer{color:#45423d}
"""
STILE_STAMPA = STILE_COMUNE + """
@page{size:A4;margin:18mm 20mm}
body{font-size:11pt;line-height:1.4}
header{text-align:center;margin-bottom:9mm}
h1{font-size:30pt}
h2{font-size:16pt;margin:7mm 0 3mm;padding-bottom:1mm;break-after:avoid}
.piatto{margin-bottom:3mm}
footer{margin-top:9mm;font-size:10pt}
"""
STILE_TELEFONO = STILE_COMUNE + """
body{font-size:17px;line-height:1.5;max-width:38rem;margin:0 auto;padding:28px 20px 48px}
header{margin-bottom:28px}
h1{font-size:34px}
h2{font-size:23px;margin:36px 0 14px;padding-bottom:6px}
.piatto{margin-bottom:18px}
.codici{font-size:16px}
footer{margin-top:40px;font-size:16px}
footer p{margin-bottom:10px}
"""


def controlla(menu):
    """Ferma sugli errori e restituisce gli avvisi da mostrare."""
    if not menu.get("locale") or not menu.get("sezioni"):
        raise ValueError("servono «locale» e almeno una sezione")
    avvisi = []
    for sezione in menu["sezioni"]:
        if not sezione.get("nome") or not isinstance(sezione.get("piatti"), list):
            raise ValueError("ogni sezione deve avere «nome» e l'elenco «piatti»")
        for piatto in sezione["piatti"]:
            nome = piatto.get("nome")
            if not nome:
                raise ValueError(f"un piatto in «{sezione['nome']}» non ha nome")
            if piatto.get("prezzo") in (None, ""):
                avvisi.append(f"{nome}: manca il prezzo")
            codici = piatto.get("allergeni")
            if codici is None:
                avvisi.append(f"{nome}: allergeni non indicati, da confermare")
                continue
            errati = [c for c in codici if c not in ALLERGENI]
            if errati:
                raise ValueError(f"{nome}: codici di allergene inesistenti {errati}")
    return avvisi


def riga(piatto):
    codici = piatto.get("allergeni")
    if codici is None:
        nota = "allergeni: chiedere al personale"
    else:
        nota = ", ".join(str(c) for c in sorted(set(codici)))
    asterisco = "*" if piatto.get("decongelato") else ""
    parti = [f'<span class="nome">{escape(piatto["nome"])}{asterisco}</span>']
    if piatto.get("descrizione"):
        parti.append(escape(piatto["descrizione"]))
    if piatto.get("prezzo") not in (None, ""):
        parti.append(escape(str(piatto["prezzo"])))
    if nota:
        parti.append(f'<span class="codici">({nota})</span>')
    return f'<p class="piatto">{" ".join(parti)}</p>'


def pagina(menu, stile):
    piatti = [p for s in menu["sezioni"] for p in s["piatti"]]
    sezioni = "\n".join(
        f'<section><h2>{escape(s["nome"])}</h2>\n'
        + "\n".join(riga(p) for p in s["piatti"]) + "</section>"
        for s in menu["sezioni"]
    )
    note = [escape(n) for n in menu.get("note", [])]
    if any(p.get("decongelato") for p in piatti):
        note.append("* Prodotto decongelato.")
    legenda = ", ".join(f"{n} {nome}" for n, nome in ALLERGENI.items())
    note.append(f"Allergeni: {legenda}.")
    sottotitolo = f'<p>{escape(menu["sottotitolo"])}</p>' if menu.get("sottotitolo") else ""
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Menu, {escape(menu["locale"])}</title>
<style>{stile}</style>
</head>
<body>
<header><h1>{escape(menu["locale"])}</h1>{sottotitolo}</header>
<main>
{sezioni}
</main>
<footer>{"".join(f"<p>{n}</p>" for n in note)}</footer>
</body>
</html>
"""


def main(argomenti):
    if len(argomenti) not in (1, 2):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    uscita = Path(argomenti[1] if len(argomenti) == 2 else ".")
    try:
        menu = json.loads(Path(argomenti[0]).read_text(encoding="utf-8"))
        avvisi = controlla(menu)
    except (OSError, ValueError) as errore:
        print(f"Errore: {errore}", file=sys.stderr)
        return 1
    uscita.mkdir(parents=True, exist_ok=True)
    for nome, stile in (("menu-stampa.html", STILE_STAMPA), ("menu-telefono.html", STILE_TELEFONO)):
        (uscita / nome).write_text(pagina(menu, stile), encoding="utf-8")
        print(uscita / nome)
    for avviso in avvisi:
        print(f"Da confermare: {avviso}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
