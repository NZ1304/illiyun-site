// Récitation mondiale : données de l'accueil du site, tirées de l'app.
//
//   cd <dépôt qurapp>            (après npm ci)
//   npx tsx <dépôt illiyun-site>/outils/recitation.ts
//
// Écrit assets/recitation/ :
//   heures.json : durée de chaque verset (Hafs), dans l'ordre du mushaf ;
//   001.json … 114.json : mots du verset, découpage en morceaux (celui de
//   l'app, src/components/home/verseChunks.ts), nom de la sourate en thuluth.
// Le site affiche ainsi le même verset, au même moment, que le ciel de l'app.
import { mkdirSync, readFileSync, writeFileSync } from "fs";
import path from "path";

const APP = process.cwd();
const SORTIE = path.resolve(__dirname, "../assets/recitation");

async function main() {
  const { chunkSizes } = await import(path.join(APP, "src/components/home/verseChunks.ts"));
  const { subpathBoxes } = await import(path.join(APP, "src/mushaf/warshHeaders.ts"));
  const lire = (f: string) => JSON.parse(readFileSync(path.join(APP, f), "utf8"));
  const coran = lire("assets/quran/quran-bundle.json");
  const horaire = lire("assets/quran/sync-timeline.json");
  const titres = lire("assets/quran/surah-headers.json").surahs;
  const noms = coran.chapters.chapters as { id: number; name_simple: string; name_arabic: string }[];

  const versets = new Map<string, string[]>();
  for (const p of Object.keys(coran.pages).sort((a, b) => +a - +b))
    for (const v of coran.pages[p].verses) {
      const mots = versets.get(v.verse_key) ?? [];
      // « ۞ وَإِذِ » est un seul mot : son espace devient insécable, les
      // mots restent séparés par une espace ordinaire.
      for (const w of v.words)
        if (w.char_type_name === "word") mots.push(w.text_qpc_hafs.trim().replace(/\s+/g, "\u00a0"));
      versets.set(v.verse_key, mots);
    }
  const cles = horaire.hafs.keys.split(",") as string[];
  if (cles.length !== 6236 || cles.some((k, i) => k !== [...versets.keys()][i]))
    throw new Error("ordre des versets inattendu");

  mkdirSync(SORTIE, { recursive: true });
  const parSourate = noms.map((c) => cles.filter((k) => k.startsWith(`${c.id}:`)));
  writeFileSync(
    path.join(SORTIE, "heures.json"),
    JSON.stringify({ versets: parSourate.map((l) => l.length), ms: horaire.hafs.ms }),
  );

  const PAUSE = /[\u06D6-\u06DB]/;
  let total = 0;
  for (const c of noms) {
    const trace = titres[String(c.id)].text as string;
    const boite = subpathBoxes(trace).reduce(
      (a: number[], b: number[]) => [
        Math.min(a[0], b[0]), Math.min(a[1], b[1]),
        Math.max(a[2], b[2]), Math.max(a[3], b[3]),
      ],
      [Infinity, Infinity, -Infinity, -Infinity],
    );
    const v = parSourate[c.id - 1].map((k) => {
      const mots = versets.get(k)!;
      const pauses = new Set<number>();
      mots.forEach((w, i) => PAUSE.test(w) && pauses.add(i));
      const tailles = chunkSizes(mots, pauses) as number[];
      if (mots.join(" ").split(" ").length !== tailles.reduce((a, b) => a + b, 0))
        throw new Error(`découpage inattendu : ${k}`);
      return [mots.join(" "), tailles];
    });
    const texte = JSON.stringify({
      nom: c.name_simple,
      ar: c.name_arabic,
      titre: { b: boite.map(Math.round), d: trace },
      v,
    });
    total += texte.length;
    writeFileSync(path.join(SORTIE, `${String(c.id).padStart(3, "0")}.json`), texte);
  }
  console.log(`114 sourates, ${(total / 1024) | 0} Kio (caractères)`);
}
main();
