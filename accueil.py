"""Page d'accueil : gabarit (appelé par build.py). Les textes sont dans textes.py.

La page suit la journée : à l'ouverture, le ciel de la ville du visiteur et le
verset de la récitation mondiale ; puis un ciel et une fonction par prière.
"""

import json
import re
from html import escape
from pathlib import Path

from textes import (
    CLES_FATIHA,
    DEMOS,
    OUTILS,
    PRIERES,
    RACINES_FATIHA,
    TEXTES,
    VILLES,
)

ASSETS = Path(__file__).parent / "assets"
CHIFFRES = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

# Section, moment du ciel, dans l'ordre de la journée.
HEURES = [
    ("lire", "fajr"),
    ("ecouter", "day"),
    ("memoriser", "asr"),
    ("comprendre", "maghrib"),
    ("ensemble", "night"),
]

# « building-mosque » de Tabler Icons (MIT), comme dans l'app.
MOSQUEE = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
    'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h7v-2a2 '
    "2 0 1 1 4 0v2h7M4 21v-10M20 21v-10M4 16h3v-3h10v3h3M17 13a5 5 0 0 0 -10 0M21 10.5c0 -.329 "
    "-.077 -.653 -.224 -.947l-.776 -1.553l-.776 1.553a2.118 2.118 0 0 0 -.224 .947a.5 .5 0 0 0 "
    ".5 .5h1a.5 .5 0 0 0 .5 -.5M5 10.5c0 -.329 -.077 -.653 -.224 -.947l-.776 -1.553l-.776 "
    "1.553a2.118 2.118 0 0 0 -.224 .947a.5 .5 0 0 0 .5 .5h1a.5 .5 0 0 0 .5 -.5M12 2a2 2 0 1 0 2 "
    '2M12 6v2"/></svg>'
)


def esc(t: str) -> str:
    return escape(t, quote=False)


def verset() -> str:
    """Sourate al-Muṭaffifīn 83:18-19, d'où vient le nom de l'app : texte Hafs du
    mushaf, celui de l'app (assets/recitation) ; numéros dessinés dans la rosace."""
    v = json.loads((ASSETS / "recitation/083.json").read_text("utf-8"))["v"]

    def un(n: int) -> str:
        # Le numéro ne quitte jamais le dernier mot du verset.
        debut, fin = v[n - 1][0].rsplit(" ", 1)
        numero = f'<span class="rosace">{str(n).translate(CHIFFRES)}</span>'
        return f'<span class="v">{debut} <span class="fin">{fin} {numero}</span></span>'

    return " ".join(un(n) for n in (18, 19))


def donnees(lang: str) -> str:
    """Textes des démonstrations, lus par accueil.js."""
    d = DEMOS[lang]
    riwayat = (
        {"hafs": "حفص", "warsh": "ورش"} if lang == "ar" else {"hafs": "Hafs", "warsh": "Warsh"}
    )
    contenu = {
        "villes": VILLES.get(lang, {}),
        "lire": {
            "riwaya": d["riwaya"],
            "riwayat": riwayat,
            "theme": d["theme"],
            "mots": {
                cle: [t, r] if " " in r else [t, "", r]
                for (cle, r), t in zip(CLES_FATIHA, d["fatiha"], strict=True)
            },
            "motsWarsh": {"1:4:1": [d["roi"], "م ل ك"]},
            "racines": dict(zip(RACINES_FATIHA, d["racines"], strict=True)),
            "outils": dict(zip(OUTILS, d["outils"], strict=True)),
        },
        "ecouter": {
            "recitateurs": d["recitateurs"],
            "noms": dict(zip(["alafasy", "husary", "qazabri"], d["noms"], strict=True)),
            "riwayat": riwayat,
            "compte": d["compte"],
            "note": d["sans_son"],
        },
        "memoriser": {
            "sourate": d["kawthar"],
            "suivant": d["suivant"],
            "tout": d["tout"],
            "effacer": d["effacer"],
            "cache": d["cache"],
            "note": d["essai"],
        },
        "comprendre": {
            "racines": d["choix_racines"],
            "noms": {r: x[0] for r, x in d["constellation"].items()},
            "sens": {r: x[1] for r, x in d["constellation"].items()},
            "fois": d["fois"],
        },
        "ensemble": {"tasbih": d["tasbih"], "note": d["pensee"]},
    }
    texte = json.dumps(contenu, ensure_ascii=False, separators=(",", ":"))
    return texte.replace("</", "<\\/")


def prochaine(lang: str) -> str:
    """Coin de l'en-tête, comme dans l'app : la prochaine prière (accueil.js)."""
    t = TEXTES[lang]
    return (
        f'<p class="prochaine" hidden>{MOSQUEE}<span class="invisible">{t["prochaine"]}</span> '
        '<span class="quand"></span></p>'
    )


def section(lang: str, ident: str, moment: str, i: int) -> str:
    h2, p = TEXTES[lang]["sections"][ident]
    return f"""<section class="heure" id="{ident}" data-moment="{moment}">
<div class="passage"><div class="nom-priere">
<p class="priere">{PRIERES[lang][i]}</p>
<p class="horaire"></p>
</div></div>
<div class="scene">
<div class="propos">
<h2>{esc(h2)}</h2>
<p>{esc(p)}</p>
</div>
<div class="demo" data-demo="{ident}"></div>
</div>
</section>"""


def boutons(lang: str, app_store: str, play: str | None) -> str:
    """App Store, et Google Play dès que son lien existe."""
    t = TEXTES[lang]
    liens = [(app_store, t["bouton"])] + ([(play, t["bouton_play"])] if play else [])
    return (
        '<p class="boutons">'
        + " ".join(f'<a class="bouton" href="{u}">{esc(x)}</a>' for u, x in liens)
        + "</p>"
    )


def sol(lang: str, mail: str, app_store: str, play: str | None) -> str:
    """Fin de page : l'aube revient, l'origine du nom, la promesse, l'installation."""
    t = TEXTES[lang]
    aussi = "\n".join(f"<li>{esc(x)}</li>" for x in t["aussi"])
    # Les trois promesses ne se coupent qu'aux virgules.
    promesse = " ".join(
        f"<span>{esc(x)}</span>" for x in re.split(r"(?<=[,،]) ", t["promesse"])
    )
    traduction = (
        f'<p class="sens-verset">{esc(t["traduction"])}</p>\n' if t["traduction"] else ""
    )
    return f"""<div class="aube" data-moment="fajr"></div>
<div class="sol">
<section class="origine">
<p class="verset" lang="ar" dir="rtl">{verset()}</p>
{traduction}<p class="reference">{esc(t['reference'])}</p>
</section>
<section class="promesse">
<h2>{promesse}</h2>
<p>{t['promesse_texte']}</p>
<ul class="aussi">
{aussi}
</ul>
</section>
<section class="installer">
<div>
<h2>{esc(t['installer'])}</h2>
<p>{esc(t['installer_texte_play' if play else 'installer_texte'])}</p>
{boutons(lang, app_store, play)}
<p>{t['aide'].format(mail=f'<a href="mailto:{mail}">{mail}</a>')}</p>
</div>
<figure><img src="../assets/qr-app-store.svg" alt="" width="176" height="176" loading="lazy"><figcaption>{esc(t['qr'])}</figcaption></figure>
</section>
</div>"""


def corps(lang: str, mail: str, app_store: str, play: str | None) -> str:
    t = TEXTES[lang]
    mention = " ".join(f"<span>{esc(x)}</span>" for x in t["mention"][: 1 if play else 2])
    sections = "\n".join(section(lang, s, m, i) for i, (s, m) in enumerate(HEURES))
    couches = "\n".join(
        f'<div class="couche" data-m="{m}"></div>' for m in ("fajr", "day", "asr", "maghrib", "night")
    )
    # Le verset 83:19 attend celui de la récitation mondiale (sans JavaScript,
    # il reste).
    attente = "".join(
        f"<span>{x}</span> " for x in ("وَمَآ", "أَدۡرَىٰكَ", "مَا", "عِلِّيُّونَ")
    )
    return f"""<div class="ciel" aria-hidden="true">
{couches}
<div class="voile"></div>
<div class="voile-haut"></div>
<div class="voile-bas"></div>
</div>
<main id="contenu">
<section class="ouverture">
<p class="enseigne"><img src="../assets/calligraphie.webp" alt="عِلِّيُّون" width="720" height="506"><span>ILLIYUN</span></p>
<div class="mondial" id="mondial">
<svg class="sourate" aria-hidden="true"></svg>
<p class="mots" lang="ar" dir="rtl"><span class="ligne">{attente}<span class="rosace">١٩</span></span></p>
<p class="legende">{esc(t['mondial'])}</p>
</div>
<div class="accroche">
<h1>{esc(t['h1'])}</h1>
{boutons(lang, app_store, play)}
<p class="mention">{mention}</p>
</div>
</section>
<p class="declaration">{esc(t['propos'])}</p>
{sections}
{sol(lang, mail, app_store, play)}
</main>
<script type="application/json" id="donnees">{donnees(lang)}</script>"""


def pause(lang: str) -> str:
    """Bouton du pied de page : arrête ou reprend le ciel et les animations."""
    t = TEXTES[lang]
    return (
        f'<li><button type="button" class="pause" hidden data-reprise="{escape(t["reprise"])}">'
        f"{esc(t['pause'])}</button></li>"
    )
