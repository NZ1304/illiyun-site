// Heures de prière du visiteur : le calcul de l'app, tel quel
// (src/sky/prayerTimes.ts, marges officielles du Maroc comprises), pour que le
// site et l'app ne se contredisent jamais. Tout se passe dans le navigateur :
// la ville est celle du fuseau horaire, rien n'est demandé ni envoyé.
//
//   cd <dépôt qurapp>            (après npm ci)
//   npx esbuild <dépôt illiyun-site>/outils/heures.ts --bundle --minify \
//     --target=es2019 --alias:app=. --charset=utf8 \
//     "--banner:js=/* Heures de prière de l'app Illiyun, avec adhan-js 4.4.6
//      (c) 2016 Batoul Apps, licence MIT : https://github.com/batoulapps/adhan-js */" \
//     --outfile=<dépôt illiyun-site>/assets/heures.js
import FUSEAUX from "app/assets/sky/timezones.json";
import { prayerMomentAt, prayerTimesFor, nextPrayerAt } from "app/src/sky/prayerTimes";
import { sunPosition } from "app/src/sky/sun";

type Fuseau = [number, number, string, string, string];

function lieu() {
  let zone = "";
  try {
    zone = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
  } catch {}
  const f = (FUSEAUX as unknown as Record<string, Fuseau>)[zone];
  if (f) return { zone, lat: f[0], lon: f[1], nom: f[2], ar: f[3], pays: f[4] };
  // Fuseau inconnu : 15° de longitude par heure, comme l'app.
  const lon = Math.max(-180, Math.min(180, (-new Date().getTimezoneOffset() / 60) * 15));
  return { zone, lat: 30, lon, nom: null, ar: null, pays: null };
}

const ici = lieu();

/** Horaires du jour (Date) ; null si le calcul échoue ou sans ville. */
const jour = (d = new Date()) =>
  ici.nom ? prayerTimesFor(d, ici.lat, ici.lon, ici.pays) : null;

/** Moment du ciel : fajr, day, asr, maghrib, night. */
function moment(d = new Date()) {
  const m = prayerMomentAt(d, ici.lat, ici.lon, ici.pays);
  if (m) return m;
  const s = sunPosition(d, ici.lat, ici.lon);
  if (s.elevation >= -0.833) return "day";
  if (s.morning) return s.elevation >= -19 ? "fajr" : "night";
  return s.elevation >= -17 ? "maghrib" : "night";
}

const prochaine = (d = new Date()) =>
  ici.nom ? nextPrayerAt(d, ici.lat, ici.lon, ici.pays) : null;

(globalThis as Record<string, unknown>).Heures = { ici, jour, moment, prochaine };
