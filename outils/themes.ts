// Couleurs du mushaf dans les 14 thèmes de l'app, pour la démonstration « Lire ».
// Lu par outils/demos.py (qui appelle esbuild), écrit une ligne JSON.
import { THEME_IDS, THEMES } from "app/src/constants/themes";

const couleurs = THEME_IDS.map((id) => {
  const t = THEMES[id];
  const c = t.colors;
  return {
    id,
    base: t.base,
    fr: t.name.fr,
    ar: t.name.ar,
    page: c.background,
    mot: c.mushafWord,
    choisi: c.mushafWordHighlight,
    rosace: c.mushafEndMarker,
    or: c.ornament,
    fil: c.primary,
    carte: c.backgroundElement,
    doux: c.textSecondary,
    bande: c.surahBannerBg,
    motif: c.surahMotifBg,
  };
});
console.log(JSON.stringify(couleurs));
