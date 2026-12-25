"""Données des démonstrations de l'accueil, tirées de l'app et de ses données publiques.

    python outils/demos.py <dépôt qurapp>

Écrit :
  assets/demos.json           page 1 du mushaf (Hafs), ad-Duha et ses minutages,
                              al-Kawthar, mots de quelques racines ;
  assets/mushaf/warsh-1.json  page 1 du mushaf Warsh (tracés de chaque mot) ;
  assets/fonts/qcf-p1.woff2   police de la page 1 (Complexe du Roi Fahd) ;
  assets/fonts/UthmanicWarsh.woff2.
Demande fonttools et brotli (pip install fonttools brotli).
"""
import gzip
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
from pathlib import Path

APP = Path(sys.argv[1])
SITE = Path(__file__).resolve().parent.parent
DONNEES = "https://github.com/NZ1304/qurapp-data/releases/download"

# Récitateurs montrés dans « Écouter » : dossier des minutages, riwaya.
RECITATEURS = [
    ("alafasy", "Alafasy_128kbps", "hafs"),
    ("husary", "Husary_64kbps", "hafs"),
    ("qazabri", "mp3quran__omar-kazabri", "warsh"),
]
# Racines montrées dans « Comprendre » et mots retenus (lemmes de l'app).
RACINES = {
    "ع ل و": ["عِلِّيِّين", "عَلِيّ", "أَعْلَىٰ", "تَعَٰلَىٰ", "عُلُوّ", "عَالِيَة", "تَعَالَ"],
    "ر ح م": ["رَحْمَة", "رَّحْمَٰن", "رَّحِيم", "أَرْحَام", "رَّحِمَ", "أَرْحَم", "مَرْحَمَة"],
    "ن و ر": ["نُور", "نَار", "مُّنِير"],
}
# L'app compte sous « تَعَٰلَىٰ » les 6 emplois du verbe « عَلَا » (17:4, 17:7, 23:91,
# 27:31, 28:4, 44:19) : 20 au lieu de 14.
COMPTES = {"تَعَٰلَىٰ": 14}


def lire(url: str):
    with urllib.request.urlopen(url) as r:
        brut = r.read()
    return json.loads(gzip.decompress(brut) if brut[:2] == b"\x1f\x8b" else brut)


def police(source: Path, cible: str) -> None:
    from fontTools.ttLib import TTFont

    f = TTFont(source)
    f.flavor = "woff2"
    f.save(SITE / "assets/fonts" / cible)


def themes() -> list[dict]:
    """Les 14 thèmes de l'app (outils/themes.ts, compilé par esbuild)."""
    with tempfile.TemporaryDirectory() as d:
        faux = Path(d) / "rn.js"
        faux.write_text('export const Platform={select:(o)=>o.default??o.web??o.ios,OS:"web"};')
        sortie = Path(d) / "themes.js"
        subprocess.run(
            ["npx", "--yes", "esbuild", str(SITE / "outils/themes.ts"), "--bundle",
             "--platform=node", "--alias:app=.", "--alias:@=./src",
             f"--alias:react-native={faux}", "--loader:.css=empty",
             "--log-level=error", f"--outfile={sortie}"],
            cwd=APP, check=True,
        )
        return json.loads(subprocess.check_output(["node", str(sortie)]))


def main() -> None:
    coran = json.loads((APP / "assets/quran/quran-bundle.json").read_text("utf-8"))
    warsh = json.loads((APP / "assets/quran/warsh-bundle.json").read_text("utf-8"))
    formes = json.loads((APP / "assets/quran/root-forms-fr.json").read_text("utf-8"))["roots"]

    # Page 1, ligne par ligne : glyphe de la page, mot, clé.
    lignes: dict[int, list] = {}
    for v in coran["pages"]["1"]["verses"]:
        for i, w in enumerate(v["words"], 1):
            fin = w["char_type_name"] != "word"
            lignes.setdefault(w["line_number"], []).append(
                [w["code_v2"], None if fin else w["text_qpc_hafs"], v["verse_key"] + ("" if fin else f":{i}")]
            )

    def versets_hafs(s: int) -> list[list[str]]:
        out: dict[str, list[str]] = {}
        for p in sorted(coran["pages"], key=int):
            for v in coran["pages"][p]["verses"]:
                if v["verse_key"].split(":")[0] == str(s):
                    out.setdefault(v["verse_key"], []).extend(
                        w["text_qpc_hafs"] for w in v["words"] if w["char_type_name"] == "word"
                    )
        return list(out.values())

    def versets_warsh(s: int) -> list[list[str]]:
        out: dict[str, list[str]] = {}
        for page in warsh["pages"]:
            for cle, _, mots in page:
                if cle.split(":")[0] == str(s):
                    out.setdefault(cle, []).extend(m[0] for m in mots)
        return list(out.values())

    duha = {"hafs": versets_hafs(93), "warsh": versets_warsh(93)}
    voix = {}
    for ident, dossier, riwaya in RECITATEURS:
        t = lire(f"{DONNEES}/word-timings/{dossier}.json.gz")["verses"]
        liste = [t.get(f"93:{i + 1}") for i in range(len(duha[riwaya]))]
        for i, flat in enumerate(liste):
            if not flat or len(flat) != 2 * len(duha[riwaya][i]):
                raise SystemExit(f"minutage incomplet : {dossier} 93:{i + 1}")
        voix[ident] = {"riwaya": riwaya, "t": liste}

    racines = {}
    for r, lemmes in RACINES.items():
        # Ordre des signes d'une lettre : variable d'un clavier à l'autre.
        nfc = lambda t: unicodedata.normalize("NFC", t)  # noqa: E731
        connus = {nfc(l): (l, c) for l, c, _ in formes[r]}
        # Mot isolé : sans la chadda que l'article donne à la première lettre.
        seul = lambda t: re.sub("^(.)([\u064b-\u0650]?)\u0651", r"\1\2", t)  # noqa: E731
        racines[r] = [[seul(connus[nfc(l)][0]), COMPTES.get(l, connus[nfc(l)][1])] for l in lemmes]

    # En-tête de sourate du mushaf : rôle de chaque couleur du dessin.
    titres = json.loads((APP / "assets/quran/surah-headers.json").read_text("utf-8"))
    roles = {"#d8e9d8fd": "bande", "#ffffff": "motif"}
    banniere = {
        "viewBox": titres["viewBox"],
        "traces": [[d, roles.get(c, "or")] for d, c in titres["frames"][0]],
        "nom": titres["surahs"]["1"]["text"],
    }

    demos = {
        "banniere": banniere,
        "themes": themes(),
        "page": [lignes[k] for k in sorted(lignes)],
        "duha": duha,
        "voix": voix,
        "kawthar": versets_hafs(108),
        "racines": racines,
    }
    (SITE / "assets/demos.json").write_text(
        json.dumps(demos, ensure_ascii=False, separators=(",", ":")), "utf-8"
    )

    # Page 1 du mushaf Warsh : tracés seulement (nombres arrondis au dixième).
    p = lire(f"{DONNEES}/warsh-data/001.json.gz")
    # Rosaces : contenu seul, sans la balise <svg> qui l'entoure.
    decor = p["decor"]
    decor = decor[decor.index(">") + 1 : decor.rindex("</svg>")]
    (SITE / "assets/mushaf").mkdir(exist_ok=True)
    (SITE / "assets/mushaf/warsh-1.json").write_text(
        json.dumps(
            {
                "viewBox": p["viewBox"],
                "regle": p["fillRule"],
                "mots": [[w["hafsKey"], w["box"], w["d"]] for w in p["words"]],
                # L'en-tête de sourate est celui de la page Hafs.
                "autres": [o["d"] for o in p["other"] if o["kind"] != "header"],
                "decor": decor,
            },
            ensure_ascii=False,
            separators=(",", ":"),
        ),
        "utf-8",
    )
    police(APP / "assets/fonts/qcf/p1.ttf", "qcf-p1.woff2")
    police(APP / "assets/fonts/UthmanicWarsh-v3.ttf", "UthmanicWarsh.woff2")
    print("demos.json", (SITE / "assets/demos.json").stat().st_size, "octets")


if __name__ == "__main__":
    main()
