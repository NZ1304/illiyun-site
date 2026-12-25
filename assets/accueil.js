/* Illiyun — accueil du site. Sans dépendance, sans cookie, sans requête vers
   un tiers : tout est calculé dans le navigateur ou servi par illiyun.app. */
(function () {
  "use strict";

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const RACINE = document.currentScript
    ? new URL(".", document.currentScript.src).href
    : "../assets/";
  /** Animations réduites (`oui`) : réglage du système, ou bouton du pied de
      page, qui arrête aussi le verset de la récitation mondiale (`arret`). */
  const SOBRE = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const CALME = { oui: SOBRE, arret: false };
  const LANGUE = document.documentElement.lang || "fr";
  // Heures et nombres : la variante du visiteur (en-GB, en-US…) ; en arabe,
  // les chiffres latins, comme au Maroc.
  const REGION =
    LANGUE === "ar"
      ? "ar-MA-u-nu-latn"
      : (navigator.languages || []).find((l) => l.slice(0, 2) === LANGUE) || LANGUE;
  const TEXTE = JSON.parse(document.getElementById("donnees").textContent);
  const borne = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
  const json = async (nom) => {
    const r = await fetch(RACINE + nom);
    if (!r.ok) throw new Error(nom + " " + r.status);
    return r.json();
  };

  /* ── Ciel ──────────────────────────────────────────────────────────────
     Cinq couches, une par moment. À l'ouverture : le ciel de la ville du
     visiteur à cette heure (calcul de l'app, heures.js). En descendant, la
     journée passe : chaque section a le sien, et le ciel se voile derrière
     les textes, comme sur l'accueil de l'app. */
  // Couleur du voile, force derrière les textes, force au zénith (derrière le
  // nom de la prière et l'en-tête : texte blanc ≥ 4,5:1, l'horizon reste pur).
  const VOILE = {
    fajr: [[24, 23, 60], 0.66, 0.5],
    day: [[3, 38, 74], 0.72, 0.36],
    asr: [[26, 44, 62], 0.72, 0.62],
    maghrib: [[28, 18, 52], 0.68, 0.3],
    night: [[4, 10, 24], 0.55, 0.2],
  };
  /** Le nom de la prière s'arrête à cette hauteur du ciel (accueil.css). */
  const ZENITH = 0.17;

  function ciel() {
    const H = window.Heures;
    let ici = "night";
    try {
      ici = H.moment();
    } catch {}
    document.documentElement.dataset.ciel = ici;
    const couches = {};
    for (const el of $$(".couche"))
      couches[el.dataset.m] = { el, img: null, video: null, o: -1 };
    const large = matchMedia("(min-aspect-ratio: 9/10)");
    const cnx = navigator.connection || {};
    const econome = cnx.saveData || /(^|-)2g$/.test(cnx.effectiveType || "");
    let charge = document.readyState === "complete";
    let refus = false;

    function image(m) {
      const c = couches[m];
      const f = large.matches ? "l" : "p";
      if (c.img && c.f === f) return;
      c.f = f;
      const img = new Image();
      img.alt = "";
      img.decoding = "async";
      img.src = `${RACINE}ciel/${m}-${f}.jpg`;
      if (c.img) c.img.replaceWith(img);
      else c.el.prepend(img);
      c.img = img;
      if (c.video) {
        c.video.remove();
        c.video = null;
      }
    }

    function video(m, joue) {
      const c = couches[m];
      if (!joue || CALME.oui) {
        if (c.video && !c.video.paused) c.video.pause();
        return;
      }
      if (econome || !charge) return;
      if (!c.video) {
        const v = document.createElement("video");
        v.muted = true;
        v.loop = true;
        v.playsInline = true;
        v.setAttribute("muted", "");
        v.setAttribute("playsinline", "");
        v.disableRemotePlayback = true;
        v.src = `${RACINE}ciel/${m}-${c.f}.mp4`;
        v.addEventListener("playing", () => v.classList.add("prete"), { once: true });
        c.el.append(v);
        c.video = v;
      }
      // Lecture refusée (économie d'énergie) : l'image reste, sans insister.
      if (c.video.paused && !refus)
        c.video.play().catch((e) => {
          if (e.name === "NotAllowedError") refus = true;
        });
    }

    const sections = $$("[data-moment]").map((el) => ({
      el,
      m: el.dataset.moment,
      scene: $(".scene", el),
      passage: $(".passage", el),
      nom: $(".nom-priere", el),
    }));
    // La phrase d'ouverture passe devant le soleil ou la lune : léger voile.
    const phrase = $(".declaration");
    const voile = $(".voile");
    const zenith = $(".voile-haut");
    const bas = $(".voile-bas");
    let mesures = [];
    let h = innerHeight;

    function mesurer() {
      h = innerHeight;
      mesures = sections.map((s) => {
        const a = s.el.getBoundingClientRect().top + scrollY;
        const b = s.scene ? s.scene.getBoundingClientRect() : { top: Infinity, bottom: -Infinity };
        return {
          m: s.m,
          debut: a,
          haut: b.top + scrollY,
          fin: b.bottom + scrollY,
          nom: s.nom,
          passage: s.passage ? s.passage.getBoundingClientRect().top + scrollY : 0,
        };
      });
      const p = phrase.getBoundingClientRect();
      const texte = Math.min(p.height, 260);
      const milieu = p.top + scrollY + p.height / 2;
      mesures.unshift({ m: ici, debut: -h, haut: milieu - texte / 2, fin: milieu + texte / 2, part: 0.62 });
      peindre();
    }

    function peindre() {
      const y = scrollY;
      const centre = y + h / 2;
      // Quel ciel : passage de l'un à l'autre quand la frontière des deux
      // sections traverse le milieu de l'écran.
      let dessous = ici;
      let dessus = ici;
      let t = 1;
      for (const s of mesures) {
        const p = borne((centre - (s.debut + h * 0.08)) / (h * 0.5) + 0.5);
        if (p <= 0) break;
        dessous = p >= 1 ? s.m : dessus;
        dessus = s.m;
        t = p;
      }
      if (dessous === dessus) t = 1;
      for (const m in couches) {
        const c = couches[m];
        const o = m === dessus ? (dessous === dessus ? 1 : t) : m === dessous ? 1 : 0;
        if (o !== c.o) {
          c.o = o;
          c.el.style.opacity = o;
          c.el.style.visibility = o > 0 ? "visible" : "hidden";
          c.el.style.zIndex = m === dessus ? 1 : 0;
        }
        if (o > 0) image(m);
        video(m, o > 0.02 && !document.hidden);
      }
      // Voile derrière les textes.
      let force = 0;
      let actif = null;
      for (const s of mesures) {
        const entre = borne((y + h * 1.1 - s.haut) / (h * 0.3));
        const sort = borne((s.fin - (y + h * 0.06)) / (h * 0.42));
        const v = Math.min(entre, sort) * (s.part || 1);
        if (v > force) {
          force = v;
          actif = s.m;
        }
      }
      if (actif) {
        const [c, max] = VOILE[actif];
        voile.style.backgroundColor = `rgb(${c})`;
        voile.style.opacity = force * max;
      } else voile.style.opacity = 0;
      // Le nom de la prière se lève au-dessus de l'horizon, avec son ciel.
      const ouverture = 1 - borne(y / (h * 0.7));
      let leve = ouverture;
      let quand = ici;
      for (const s of mesures) {
        if (!s.nom) continue;
        const o = borne((h * (ZENITH + 0.3) - Math.max(h * ZENITH, s.passage - y)) / (h * 0.2));
        s.nom.style.opacity = o;
        if (o > 0 && s.fin > y && o >= leve) {
          leve = o;
          quand = s.m;
        }
      }
      zenith.style.color = `rgb(${VOILE[quand][0]})`;
      zenith.style.opacity = leve * VOILE[quand][2] * (1 - 0.6 * force);
      bas.style.opacity = ouverture;
    }

    let demande = false;
    addEventListener(
      "scroll",
      () => {
        if (demande) return;
        demande = true;
        requestAnimationFrame(() => {
          demande = false;
          peindre();
        });
      },
      { passive: true },
    );
    addEventListener("resize", mesurer);
    large.addEventListener("change", () => {
      for (const m in couches) if (couches[m].img) image(m);
      mesurer();
    });
    document.addEventListener("visibilitychange", peindre);
    addEventListener("calme", peindre);
    if (document.fonts) document.fonts.ready.then(mesurer);
    new ResizeObserver(mesurer).observe($("main"));
    mesurer();

    // Le reste attend que la page soit là.
    const suite = () => {
      charge = true;
      peindre();
      const reste = Object.keys(couches);
      const tour = () => {
        const m = reste.shift();
        if (!m) return;
        image(m);
        setTimeout(tour, 250);
      };
      if (!econome) setTimeout(tour, 1200);
    };
    if (charge) suite();
    else addEventListener("load", suite, { once: true });
  }

  /* ── Heures de prière ── */
  function heures() {
    const H = window.Heures;
    const j = H && H.jour();
    if (!j) return;
    const noms = { lire: "fajr", ecouter: "dhuhr", memoriser: "asr", comprendre: "maghrib", ensemble: "isha" };
    const douze = new Intl.DateTimeFormat(REGION, { hour: "numeric" }).resolvedOptions().hour12;
    const f = new Intl.DateTimeFormat(REGION, { hour: douze ? "numeric" : "2-digit", minute: "2-digit" });
    const ville = TEXTE.villes[H.ici.zone] || (LANGUE === "ar" && H.ici.ar) || H.ici.nom;
    const nom = Object.fromEntries(
      Object.entries(noms).map(([id, p]) => [p, $(`#${id} .priere`).textContent]),
    );
    const coin = $(".prochaine");
    const annoncer = () => {
      const n = H.prochaine();
      if (!n) return;
      $(".quand", coin).textContent = `${nom[n.name]} ${f.format(n.at)}`;
      coin.title = ville;
      coin.hidden = false;
    };
    annoncer();
    setInterval(annoncer, 30000);
    for (const id in noms) {
      const p = $(`#${id} .horaire`);
      if (p) p.textContent = `${f.format(j[noms[id]])}${LANGUE === "ar" ? "، " : ", "}${ville}`;
    }
  }

  /* ── Récitation mondiale ───────────────────────────────────────────────
     Le Coran entier en 24 heures exactes, al-Fātiḥa à 00:00 UTC : même
     calendrier et même découpage que le ciel de l'app (sharedFlow.ts,
     verseChunks.ts, VerseFlow.tsx). Ici le site et l'app montrent donc le
     même verset au même moment. */
  const JOUR = 864e5;
  const RYTHME = { entree: 420, ecart: 300, tenue: 1400, parMot: 250, sortie: 550, vide: 220 };
  const dureeMorceau = (n) =>
    RYTHME.entree + RYTHME.ecart * Math.max(0, n - 1) + RYTHME.tenue + RYTHME.parMot * n + RYTHME.sortie + RYTHME.vide;
  const chiffres = (n) => String(n).replace(/\d/g, (d) => "٠١٢٣٤٥٦٧٨٩"[d]);

  async function mondial() {
    const boite = $("#mondial");
    const ligne = $(".ligne", boite);
    const titre = $(".sourate", boite);
    const { versets, ms } = await json("recitation/heures.json");
    const cles = [];
    versets.forEach((n, s) => {
      for (let a = 1; a <= n; a++) cles.push([s + 1, a]);
    });
    const total = ms.reduce((a, b) => a + b, 0);
    const debuts = new Float64Array(ms.length + 1);
    for (let i = 0; i < ms.length; i++) debuts[i + 1] = debuts[i] + (ms[i] * JOUR) / total;
    debuts[ms.length] = JOUR;

    const enCache = new Map();
    const sourate = (s) => {
      if (!enCache.has(s))
        enCache.set(s, json(`recitation/${String(s).padStart(3, "0")}.json`));
      return enCache.get(s);
    };

    function versetA(t) {
      const minuit = Math.floor(t / JOUR) * JOUR;
      const x = t - minuit;
      let lo = 0;
      let hi = ms.length - 1;
      while (lo < hi) {
        const mi = (lo + hi + 1) >> 1;
        if (debuts[mi] <= x) lo = mi;
        else hi = mi - 1;
      }
      return { s: cles[lo][0], a: cles[lo][1], de: minuit + debuts[lo], a_: minuit + debuts[lo + 1] };
    }

    let sourateAffichee = 0;
    async function morceau(apres) {
      const t = Math.max(Date.now(), apres + 1);
      const p = versetA(t);
      const f = await sourate(p.s);
      const [texte, tailles] = f.v[p.a - 1];
      const mots = texte.split(" ");
      const der = tailles.length - 1;
      const bases = tailles.map((n, i) => dureeMorceau(n + (i === der ? 1 : 0)));
      const k = (p.a_ - p.de) / bases.reduce((a, b) => a + b, 0);
      let de = p.de;
      let i = 0;
      while (i < der && de + bases[i] * k <= t) de += bases[i++] * k;
      const d = tailles.slice(0, i).reduce((a, b) => a + b, 0);
      return {
        f,
        s: p.s,
        a: p.a,
        mots: mots.slice(d, d + tailles[i]),
        numero: i === der ? chiffres(p.a) : null,
        de,
        fin: i === der ? p.a_ : de + bases[i] * k,
        k,
      };
    }

    function ajuster() {
      ligne.style.fontSize = "";
      const dispo = boite.clientWidth * 0.98;
      const boites = [...ligne.children].map((e) => e.getBoundingClientRect());
      const large = Math.max(...boites.map((r) => r.right)) - Math.min(...boites.map((r) => r.left));
      if (large > dispo)
        ligne.style.fontSize = `${(parseFloat(getComputedStyle(ligne).fontSize) * dispo) / large}px`;
    }
    addEventListener("resize", ajuster);

    if (document.fonts) await document.fonts.load('48px "Uthmanic Hafs"', "ٱلۡحَمۡدُ").catch(() => {});
    boite.classList.add("vivant");
    let fin = 0;
    for (;;) {
      if (document.hidden || CALME.arret) {
        // À l'arrêt, le verset en cours reste affiché.
        if (CALME.arret)
          for (const e of ligne.children) {
            e.getAnimations().forEach((a) => a.cancel());
            e.style.opacity = 1;
          }
        await new Promise((r) => {
          document.addEventListener("visibilitychange", r, { once: true });
          addEventListener("calme", r, { once: true });
        });
        fin = 0;
        continue;
      }
      let m;
      try {
        m = await morceau(fin);
      } catch {
        await attendre(4000);
        continue;
      }
      if (m.s !== sourateAffichee) {
        const [x0, y0, x1, y1] = m.f.titre.b;
        titre.setAttribute("viewBox", `${x0} ${y0} ${x1 - x0} ${y1 - y0}`);
        titre.innerHTML = `<path d="${m.f.titre.d}"/>`;
        sourateAffichee = m.s;
      }
      ligne.textContent = "";
      const items = m.mots.map((x) => [x, ""]);
      if (m.numero) items.push([m.numero, "rosace"]);
      for (const [x, c] of items) {
        const e = document.createElement("span");
        e.textContent = x;
        if (c) e.className = c;
        e.style.opacity = 0;
        ligne.append(e, " ");
      }
      ajuster();
      const maintenant = Date.now();
      const passe = maintenant - m.de;
      const calme = CALME.oui;
      const enRoute = passe > 350;
      [...ligne.children].forEach((e, i) => {
        const duree = calme ? 0 : enRoute ? 250 : RYTHME.entree * m.k;
        const delai = calme || enRoute ? 0 : i * RYTHME.ecart * m.k;
        e.animate([{ opacity: 0 }, { opacity: 1 }], { duration: duree, delay: delai, fill: "forwards", easing: "ease-out" });
      });
      const sortie = calme ? 0 : (RYTHME.sortie + RYTHME.vide) * m.k;
      await attendre(Math.max(0, m.fin - sortie - Date.now()));
      if (!CALME.oui && !document.hidden)
        for (const e of ligne.children)
          e.animate([{ opacity: 1 }, { opacity: 0 }], { duration: RYTHME.sortie * m.k, fill: "forwards", easing: "ease-in" });
      await attendre(Math.max(0, m.fin - Date.now()));
      fin = m.fin;
    }
  }

  /* ── Démonstrations : chacune se prépare à l'approche ── */
  const svgNS = "http://www.w3.org/2000/svg";
  function cree(nom, attrs = {}, ...enfants) {
    const svg = ["svg", "path", "g", "circle", "line", "rect"].includes(nom);
    const e = svg ? document.createElementNS(svgNS, nom) : document.createElement(nom);
    for (const k in attrs) {
      const v = attrs[k];
      if (v == null || v === false) continue;
      if (k === "class") e.setAttribute("class", v);
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else e.setAttribute(k, v === true ? "" : v);
    }
    e.append(...enfants.filter((x) => x != null));
    return e;
  }
  /** Anime : pas(ms) à chaque image, seulement quand l'élément est à l'écran ;
      pas(null) au départ. Animations arrêtées : repos(), une image fixe. */
  function animer(el, pas, repos) {
    let demande = 0;
    let vu = false;
    const tour = (ms) => {
      pas(ms);
      demande = requestAnimationFrame(tour);
    };
    const regler = () => {
      cancelAnimationFrame(demande);
      if (CALME.oui) repos();
      else if (vu && !document.hidden) {
        pas(null);
        demande = requestAnimationFrame(tour);
      }
    };
    new IntersectionObserver(
      (l) => {
        vu = l[l.length - 1].isIntersecting;
        regler();
      },
      { rootMargin: "80px 0px" },
    ).observe(el);
    addEventListener("calme", regler);
    document.addEventListener("visibilitychange", regler);
    regler();
  }

  /* Lire : la page 1 du mushaf, Hafs (police de la page) ou Warsh (tracés). */
  async function lire(el, T, D) {
    const feuille = cree("div", { class: "feuille", lang: "ar", dir: "rtl" });
    const cadre = cree("svg", { class: "cadre", "aria-hidden": "true" });
    const page = cree("div", { class: "page" }, cadre, feuille);
    const sens = cree("div", { class: "sens", "aria-live": "polite" });
    const mushaf = cree("div", { class: "mushaf" }, page, sens);

    const b = D.banniere;
    const banniere = cree("svg", { class: "banniere", viewBox: b.viewBox.join(" "), "aria-hidden": "true" });
    for (const [d, role] of b.traces) banniere.append(cree("path", { d, class: role }));
    banniere.append(cree("path", { d: b.nom, class: "nom" }));

    let choisi = null;
    function choisir(bouton, cle, dessin) {
      if (choisi) choisi.removeAttribute("aria-pressed");
      choisi = bouton;
      bouton.setAttribute("aria-pressed", "true");
      const m = (riwaya === "warsh" && T.motsWarsh[cle]) || T.mots[cle];
      sens.replaceChildren(
        cree("p", { class: "mot", lang: "ar", dir: "rtl" }, dessin),
        cree("p", { class: "trad" }, m[0]),
        m[1]
          ? cree("p", { class: "racine" }, cree("span", { lang: "ar", dir: "rtl" }, m[1]), " " + T.racines[m[1]])
          : cree("p", { class: "racine" }, T.outils[m[2]]),
      );
    }

    const hafs = cree("div", { class: "lignes hafs" });
    for (const l of D.page) {
      const p = cree("p", {});
      for (const [glyphe, mot, cle] of l)
        p.append(
          mot
            ? cree("button", { type: "button", "aria-label": mot, "data-cle": cle, onclick: (e) => choisir(e.currentTarget, cle, mot) }, glyphe)
            : cree("span", { class: "rosace", "aria-hidden": "true" }, glyphe),
        );
      hafs.append(p);
    }
    feuille.append(banniere, hafs);

    let warsh = null;
    async function pageWarsh() {
      if (warsh) return warsh;
      const w = await json("mushaf/warsh-1.json");
      const svg = cree("svg", { class: "lignes warsh", "fill-rule": w.regle });
      const decor = cree("g", { class: "decor" });
      decor.innerHTML = w.decor;
      svg.append(decor);
      for (const d of w.autres) svg.append(cree("path", { d }));
      for (const [cle, [x0, y0, x1, y1], d] of w.mots) {
        const dessin = () => {
          const m = 4;
          return cree("svg", { class: "mot-warsh", viewBox: `${x0 - m} ${y0 - m} ${x1 - x0 + 2 * m} ${y1 - y0 + 2 * m}`, "fill-rule": w.regle }, cree("path", { d }));
        };
        const g = cree("g", { class: "m", role: "button", tabindex: "0", "data-cle": cle, "aria-label": T.mots[cle] ? T.mots[cle][0] : "" });
        g.append(cree("rect", { x: x0 - 2, y: y0 - 2, width: x1 - x0 + 4, height: y1 - y0 + 4, rx: 4 }), cree("path", { d }));
        const agir = () => T.mots[cle] && choisir(g, cle, dessin());
        g.addEventListener("click", agir);
        g.addEventListener("keydown", (e) => {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            agir();
          }
        });
        svg.append(g);
      }
      warsh = svg;
      return svg;
    }

    let riwaya = "hafs";
    const onglets = ["hafs", "warsh"].map((r) =>
      cree("button", { type: "button", "aria-pressed": r === riwaya ? "true" : "false", onclick: () => basculer(r) }, T.riwayat[r]),
    );
    async function basculer(r) {
      if (r === riwaya) return;
      const cle = choisi && choisi.dataset.cle;
      const vue = r === "warsh" ? await pageWarsh() : hafs;
      riwaya = r;
      page.dataset.riwaya = r;
      onglets.forEach((o, i) => o.setAttribute("aria-pressed", ["hafs", "warsh"][i] === r ? "true" : "false"));
      feuille.replaceChildren(banniere, vue);
      if (r === "warsh" && !vue.hasAttribute("viewBox")) {
        const g = vue.getBBox();
        vue.setAttribute("viewBox", `${g.x - 2} ${g.y - 2} ${g.width + 4} ${g.height + 4}`);
      }
      const meme = cle && $(`[data-cle="${cle}"]`, vue);
      if (meme) meme.dispatchEvent(new MouseEvent("click", { bubbles: false }));
      if (!CALME.oui) feuille.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 380, easing: "ease-out" });
    }

    const nomTheme = cree("span", { class: "nom-theme" });
    const themes = cree("div", { class: "themes", role: "group", "aria-label": T.theme });
    function theme(t, bouton) {
      for (const k of ["page", "mot", "choisi", "rosace", "or", "fil", "carte", "doux", "bande", "motif"])
        mushaf.style.setProperty("--" + k, t[k]);
      mushaf.dataset.base = t.base;
      nomTheme.textContent = LANGUE === "ar" ? t.ar : t.fr;
      $$("button", themes).forEach((x) => x.setAttribute("aria-pressed", x === bouton ? "true" : "false"));
    }
    for (const t of D.themes) {
      const nom = LANGUE === "ar" ? t.ar : t.fr;
      const bt = cree("button", { type: "button", title: nom, "aria-label": nom, style: `--a:${t.page};--b:${t.fil};--c:${t.or}`, onclick: () => theme(t, bt) });
      themes.append(bt);
    }

    el.append(
      mushaf,
      cree("div", { class: "options" },
        cree("div", { class: "bascule", role: "group", "aria-label": T.riwaya }, ...onglets),
        cree("div", { class: "choix-theme" }, cree("p", {}, T.theme + " ", nomTheme), themes)),
    );
    theme(D.themes[0], themes.firstChild);

    // Cadre de la page : la tresse de l'app (MushafFrame.tsx).
    const tresser = () => tresse(cadre, page.clientWidth, page.clientHeight);
    new ResizeObserver(tresser).observe(page);

    const police = new FontFace("QCF page 1", `url("${RACINE}fonts/qcf-p1.woff2") format("woff2")`);
    await police.load();
    document.fonts.add(police);
    hafs.classList.add("prete");
    choisir($('[data-cle="1:3:1"]', hafs), "1:3:1", $('[data-cle="1:3:1"]', hafs).getAttribute("aria-label"));
  }

  function tresse(svg, w, h) {
    const B = 12;
    const arr = (n) => Math.round(n * 100) / 100;
    const bords = [
      [(t, y) => [t, y], w],
      [(t, y) => [w - y, t], h],
      [(t, y) => [w - t, h - y], w],
      [(t, y) => [y, h - t], h],
    ];
    let a = "";
    let o = "";
    let dessus = "";
    for (const [place, l] of bords) {
      const n = Math.max(1, Math.round((l - 2 * B) / (B * 1.4)));
      const p = (l - 2 * B) / n;
      const onde = (phase, t0, t1) => {
        let d = "";
        for (let t = t0; t <= t1 + 0.01; t += 0.75) {
          const tt = Math.min(t, t1);
          const [x, y] = place(tt, B / 2 + 3 * Math.sin((2 * Math.PI * (tt - B)) / p + phase));
          d += `${d ? "L" : "M"}${arr(x)} ${arr(y)}`;
        }
        return d;
      };
      a += onde(Math.PI, B, l - B);
      o += onde(0, B, l - B);
      for (let i = 2; B + (p / 2) * i < l - B - 0.1; i += 2) dessus += onde(Math.PI, B + (p / 2) * i - 1.6, B + (p / 2) * i + 1.6);
    }
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    const fil = (d, c) => [cree("path", { d, class: "liseré" }), cree("path", { d, class: c })];
    const coin = (x, y) => {
      const r = 4.9;
      const k = r * Math.SQRT1_2;
      return cree("g", {},
        cree("rect", { x: x - 5.375, y: y - 5.375, width: 10.75, height: 10.75, class: "plein" }),
        cree("path", { d: `M${x - k} ${y - k}h${2 * k}v${2 * k}h${-2 * k}zM${x} ${y - r}l${r} ${r}l${-r} ${r}l${-r} ${-r}z`, class: "etoile" }),
        cree("circle", { cx: x, cy: y, r: 1.2, class: "point" }));
    };
    svg.replaceChildren(
      ...fil(a, "fil"), ...fil(o, "or"), ...fil(dessus, "fil"),
      cree("rect", { x: 0.75, y: 0.75, width: w - 1.5, height: h - 1.5, class: "filet" }),
      cree("rect", { x: B - 0.5, y: B - 0.5, width: w - 2 * B + 1, height: h - 2 * B + 1, class: "filet fin" }),
      coin(B / 2, B / 2), coin(w - B / 2, B / 2), coin(B / 2, h - B / 2), coin(w - B / 2, h - B / 2),
    );
  }

  /* Écouter : le lecteur de l'app, sans le son. Les mots suivent les
     minutages réels de chaque récitateur (ad-Ḍuḥā, 93). */
  async function ecouter(el, T, D) {
    const PAUSE = 420;
    const C = 2 * Math.PI * 96;
    const arc = cree("circle", { cx: 100, cy: 100, r: 96, class: "arc", "stroke-dasharray": `0 ${C}` });
    const titre = cree("svg", { class: "nom", "aria-hidden": "true" });
    const compte = cree("p", { class: "compte" });
    const verset = cree("p", { class: "verset", lang: "ar", dir: "rtl" });
    const onde = cree("div", { class: "onde", "aria-hidden": "true" });
    const BARRES = 56;
    for (let i = 0; i < BARRES; i++) onde.append(cree("i"));
    const voix = cree("div", { class: "voix", role: "group", "aria-label": T.recitateurs });
    el.append(
      cree("div", { class: "lecteur surface" },
        cree("div", { class: "disque" },
          cree("svg", { viewBox: "0 0 200 200", "aria-hidden": "true" }, cree("circle", { cx: 100, cy: 100, r: 96, class: "rail" }), arc),
          titre),
        compte, verset, onde, voix),
      cree("p", { class: "legende-demo" }, T.note),
    );
    json("recitation/093.json").then((f) => {
      const [x0, y0, x1, y1] = f.titre.b;
      titre.setAttribute("viewBox", `${x0} ${y0} ${x1 - x0} ${y1 - y0}`);
      titre.append(cree("path", { d: f.titre.d }));
    });

    let v = null; // voix en cours
    let n = -1; // verset affiché
    let t = 0; // temps dans la sourate (ms)
    let mots = [];
    let allumes = -1;
    function charger(id, bouton) {
      const x = D.voix[id];
      const debuts = [];
      let fin = 0;
      x.t.forEach((m) => {
        debuts.push(fin);
        fin += m[m.length - 1] + PAUSE;
      });
      v = { id, texte: D.duha[x.riwaya], riwaya: x.riwaya, t: x.t, debuts, fin };
      $$("button", voix).forEach((b) => b.setAttribute("aria-pressed", b === bouton ? "true" : "false"));
      // Même verset d'un récitateur à l'autre : on compare leur pas.
      t = n > 0 ? debuts[Math.min(n, debuts.length - 1)] : 0;
      n = -1;
      rendre();
    }
    function rendre() {
      let i = v.debuts.length - 1;
      while (i > 0 && v.debuts[i] > t) i--;
      if (i !== n) {
        n = i;
        allumes = -1;
        verset.className = "verset " + v.riwaya;
        mots = v.texte[i].map((x) => cree("span", {}, x));
        verset.replaceChildren(...mots.flatMap((e, j) => (j ? [" ", e] : [e])));
        compte.textContent = T.compte.replace("{n}", i + 1).replace("{total}", v.texte.length);
        const m = v.t[i];
        const duree = m[m.length - 1];
        [...onde.children].forEach((b, k) => {
          const x = ((k + 0.5) / BARRES) * duree;
          let force = 0.12;
          for (let j = 0; j < m.length; j += 2)
            if (x >= m[j] && x <= m[j + 1]) force = 0.35 + 0.65 * Math.sin((Math.PI * (x - m[j])) / (m[j + 1] - m[j])) ** 0.6;
          const g = Math.sin((k + 1) * 12.9898 + i * 7.1) * 43758.5453;
          b.style.setProperty("--h", (force * (0.62 + 0.38 * (g - Math.floor(g)))).toFixed(3));
        });
      }
      const m = v.t[i];
      const x = t - v.debuts[i];
      let c = 0;
      for (let j = 0; j < m.length; j += 2) if (m[j] <= x + 60) c++;
      if (c !== allumes) {
        allumes = c;
        mots.forEach((e, j) => e.classList.toggle("dit", j < c));
      }
      const jusque = (x / m[m.length - 1]) * BARRES;
      [...onde.children].forEach((b, k) => b.classList.toggle("passee", k < jusque));
      arc.setAttribute("stroke-dasharray", `${(C * t) / v.fin} ${C}`);
    }
    for (const id in D.voix) {
      const nom = T.noms[id];
      const b = cree("button", { type: "button", onclick: () => charger(id, b) },
        cree("span", { class: "nom-voix" }, nom), cree("span", { class: "riwaya-voix" }, T.riwayat[D.voix[id].riwaya]));
      voix.append(b);
    }
    charger(Object.keys(D.voix)[0], voix.firstChild);
    let avant = 0;
    animer(
      el,
      (ms) => {
        if (ms && avant) t += Math.min(100, ms - avant);
        avant = ms || 0;
        if (t >= v.fin) t = 0;
        rendre();
      },
      () => {
        // Le verset entier, allumé.
        const m = v.t[Math.max(0, n)];
        t = v.debuts[Math.max(0, n)] + m[m.length - 2];
        rendre();
      },
    );
  }

  /* Mémoriser : la sourate se dévoile mot à mot et l'anneau se remplit. */
  async function memoriser(el, T, D) {
    const versets = D.kawthar;
    const total = versets.flat().length;
    // 0 caché, 1 su, 2 difficile ; le premier verset est déjà su.
    const etat = versets.map((v, i) => v.map(() => (i ? 0 : 1)));
    const toile = cree("canvas", { "aria-hidden": "true" });
    const pct = cree("span", { class: "pct" });
    const sous = cree("span", { class: "sous" }, T.sourate);
    const boites = versets.map((v, i) => {
      const p = cree("p", { lang: "ar", dir: "rtl" });
      v.forEach((mot, j) => {
        const b = cree("button", { type: "button", onclick: () => basculer(i, j) }, mot);
        p.append(b, " ");
      });
      p.append(cree("span", { class: "rosace", "aria-hidden": "true" }, chiffres(i + 1)));
      return p;
    });
    const suivant = cree("button", { type: "button", class: "plein", onclick: () => reveler() }, T.suivant);
    const tout = cree("button", { type: "button", onclick: () => toutReveler() }, T.tout);
    const effacer = cree("button", { type: "button", class: "icone", title: T.effacer, "aria-label": T.effacer, onclick: () => remettre() },
      cree("svg", { viewBox: "0 0 24 24", "aria-hidden": "true" }, cree("path", { d: "M4 4v5h5M4.6 9A8 8 0 1 1 4 13" })));
    const cadre = cree("div", { class: "hifz surface" },
      cree("div", { class: "anneau", role: "img", "aria-label": T.sourate }, toile, cree("p", { class: "centre" }, pct, sous)),
      cree("div", { class: "versets" }, ...boites),
      cree("div", { class: "actions-hifz" }, suivant, tout, effacer));
    el.append(cadre, cree("p", { class: "legende-demo" }, T.note));

    let montre = 0; // part affichée, qui rejoint la part réelle
    let or = 0; // instant de l'arrivée à 100 %
    const part = () => etat.flat().filter((x) => x === 1).length / total;
    function maj() {
      versets.forEach((v, i) =>
        v.forEach((_, j) => {
          const b = boites[i].children[j];
          const e = etat[i][j];
          b.className = ["cache", "su", "dur"][e];
          b.setAttribute("aria-label", e ? versets[i][j] : T.cache);
        }),
      );
      const reste = etat.flat().some((x) => !x);
      suivant.disabled = tout.disabled = !reste;
      const p = part();
      if (p >= 1 && !or) or = performance.now();
      if (p < 1) or = 0;
      cadre.classList.toggle("complet", p >= 1);
      pct.textContent = new Intl.NumberFormat(REGION, { style: "percent" }).format(p);
      if (CALME.oui) {
        montre = p;
        dessiner(0);
      }
    }
    function basculer(i, j) {
      if (!etat[i][j]) return reveler();
      etat[i][j] = etat[i][j] === 1 ? 2 : 1;
      maj();
    }
    function reveler() {
      for (const v of etat)
        for (let j = 0; j < v.length; j++)
          if (!v[j]) {
            v[j] = 1;
            maj();
            return true;
          }
      return false;
    }
    let cascade = 0;
    function toutReveler() {
      clearInterval(cascade);
      if (CALME.oui) {
        while (reveler());
        return;
      }
      cascade = setInterval(() => reveler() || clearInterval(cascade), 110);
    }
    function remettre() {
      clearInterval(cascade);
      etat.forEach((v) => v.fill(0));
      maj();
    }

    // L'anneau de l'app (HifzGlowRing.tsx) : vert qui s'allume avec le
    // pourcentage, or et éclats platine à 100 %.
    const g = toile.getContext("2d");
    const VERT = [[58, 138, 110], [123, 224, 168]];
    const OR = [222, 172, 58];
    const PLATINE = [[90, 160, 255], [160, 110, 255], [255, 200, 80], [120, 190, 255], [185, 120, 255], [255, 215, 110]];
    const FROID = [[100, 170, 255], [185, 110, 255], [225, 238, 255], [130, 220, 255]];
    const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
    const hasard = (n) => {
      const x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
      return x - Math.floor(x);
    };
    const coupes = [];
    versets.reduce((d, v) => (coupes.push([d / total, (d + v.length) / total]), d + v.length), 0);
    let cote = 0;
    function dessiner(ms) {
      const ech = Math.min(2, devicePixelRatio || 1);
      const taille = toile.clientWidth;
      if (!taille) return;
      if (cote !== taille * ech) {
        cote = taille * ech;
        toile.width = toile.height = cote;
      }
      g.setTransform(ech, 0, 0, ech, 0, 0);
      g.clearRect(0, 0, taille, taille);
      const c = taille / 2;
      const R = taille * 0.35;
      const e = taille * 0.085;
      const plein = montre >= 0.999;
      const k = borne((montre - 0.01) / 0.98);
      const coul = plein ? OR : VERT[0].map((x, i) => Math.round(x + (VERT[1][i] - x) * k));
      const TAU = Math.PI * 2;
      const angle = (u) => -Math.PI / 2 + u * TAU;
      const souffle = 0.5 + 0.5 * Math.sin(ms / 770);
      // lumière du centre
      const lum = g.createRadialGradient(c, c, 0, c, c, R);
      lum.addColorStop(0, rgba(plein ? [255, 236, 190] : coul, 0.12 + 0.3 * montre));
      lum.addColorStop(0.5, rgba(coul, 0.04 + 0.12 * montre));
      lum.addColorStop(1, rgba(coul, 0));
      g.fillStyle = lum;
      g.beginPath();
      g.arc(c, c, R, 0, TAU);
      g.fill();
      // ondes régulières
      if (ms) {
        g.lineWidth = 1;
        for (let i = 0; i < 3; i++) {
          const u = (ms / 4200 + i / 3) % 1;
          g.strokeStyle = rgba(coul, 0.2 * (1 - u) * (0.3 + montre));
          g.beginPath();
          g.arc(c, c, u * (R - e / 2 - 4), 0, TAU);
          g.stroke();
        }
      }
      // anneau vide
      g.lineWidth = e;
      g.strokeStyle = "rgba(255,255,255,0.08)";
      g.beginPath();
      g.arc(c, c, R, 0, TAU);
      g.stroke();
      // parts sues
      const fin = montre;
      if (fin > 0.002) {
        g.save();
        g.globalCompositeOperation = "lighter";
        const halos = plein
          ? [[34, [150, 120, 255], 0.2], [18, [130, 200, 255], 0.18], [7, [255, 190, 70], 0.32]]
          : [[8 + 26 * montre, coul, 0.1 + 0.22 * montre], [4 + 10 * montre, coul, 0.14 + 0.3 * montre]];
        for (const [l, cc, a] of halos) {
          const r = R + e / 2;
          const d = g.createRadialGradient(c, c, r - 3, c, c, r + l);
          d.addColorStop(0, rgba(cc, a * (0.8 + 0.2 * souffle)));
          d.addColorStop(1, rgba(cc, 0));
          g.fillStyle = d;
          g.beginPath();
          g.arc(c, c, r + l, angle(0), angle(fin));
          g.arc(c, c, r - 2, angle(fin), angle(0), true);
          g.fill();
        }
        g.restore();
        g.lineWidth = e;
        g.strokeStyle = rgba(coul, 1);
        g.beginPath();
        g.arc(c, c, R, angle(0), angle(fin));
        g.stroke();
      }
      // coupures et numéros des versets
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.font = `600 ${Math.round(taille * 0.042)}px system-ui, sans-serif`;
      coupes.forEach(([a, b], i) => {
        const x = Math.cos(angle(a));
        const y = Math.sin(angle(a));
        g.strokeStyle = plein ? "rgba(95,62,8,0.9)" : "#0b1310";
        g.lineWidth = 2;
        g.beginPath();
        g.moveTo(c + x * (R - e / 2 - 1), c + y * (R - e / 2 - 1));
        g.lineTo(c + x * (R + e / 2 + 1), c + y * (R + e / 2 + 1));
        g.stroke();
        const m = angle((a + b) / 2);
        g.fillStyle = fin >= (a + b) / 2 ? "#14241d" : "rgba(255,255,255,0.6)";
        g.fillText(String(i + 1), c + Math.cos(m) * R, c + Math.sin(m) * R + 1);
      });
      // étincelles
      if (ms && fin > 0.05) {
        g.save();
        g.globalCompositeOperation = "lighter";
        const nb = plein ? 90 : Math.round(10 + 45 * montre);
        const pal = plein ? PLATINE : FROID;
        for (let i = 0; i < nb; i++) {
          const vie = 1300 + 1500 * hasard(i + 3);
          const n = Math.floor(ms / vie + hasard(i));
          const u = (ms / vie + hasard(i)) % 1;
          const a = angle(hasard(i * 7 + n) * fin);
          const r = R + e / 2 + 3 + (plein ? 30 : 8 + 20 * montre) * hasard(i * 3 + n) + 6 * u;
          const lueur = Math.sin(Math.PI * u) ** 2;
          const q = (0.7 + 1.5 * hasard(i * 11 + n)) * (plein ? 1.25 : 1);
          g.fillStyle = rgba(pal[i % pal.length], 0.9 * lueur);
          const x = c + Math.cos(a) * r;
          const y = c + Math.sin(a) * r;
          g.beginPath();
          g.moveTo(x, y - q * 1.7);
          g.lineTo(x + q, y);
          g.lineTo(x, y + q * 1.7);
          g.lineTo(x - q, y);
          g.fill();
        }
        // l'instant de l'or : une couronne d'éclats, une fois
        const u = or ? (performance.now() - or) / 1500 : 2;
        if (u < 1)
          for (let i = 0; i < 64; i++) {
            const a = (i / 64) * TAU + hasard(i) * 0.1;
            const r = R + e / 2 + (0.1 + hasard(i + 50)) * taille * 0.13 * (1 - (1 - u) ** 3);
            const q = 1.1 + 2 * hasard(i + 9);
            g.fillStyle = rgba(PLATINE[i % PLATINE.length], (1 - u) ** 1.4);
            g.beginPath();
            g.arc(c + Math.cos(a) * r, c + Math.sin(a) * r, q, 0, TAU);
            g.fill();
          }
        g.restore();
      }
    }
    maj();
    animer(
      el,
      (ms) => {
        const p = part();
        montre += (p - montre) * 0.14;
        if (Math.abs(p - montre) < 0.0015) montre = p;
        dessiner(ms || 0);
      },
      () => {
        montre = part();
        dessiner(0);
      },
    );
  }

  /* Comprendre : la racine au centre, les mots qui en viennent autour
     (RootConstellation.tsx), dans le ciel du Maghrib. */
  async function comprendre(el, T, D) {
    const NOYAU = 46;
    const fils = cree("svg", { class: "fils", "aria-hidden": "true" });
    const noyau = cree("button", { type: "button", class: "noyau", lang: "ar", dir: "rtl" });
    const scene = cree("div", { class: "constellation" }, fils, noyau);
    const fiche = cree("div", { class: "fiche", "aria-live": "polite" });
    const choix = cree("div", { class: "racines", role: "group", "aria-label": T.racines });
    el.append(choix, scene, fiche);

    const pluriel = new Intl.PluralRules(LANGUE);
    let astres = [];
    let naissance = 0;
    let racine = "";
    function montrer(i) {
      astres.forEach((a, j) => a.b.setAttribute("aria-pressed", j === i ? "true" : "false"));
      noyau.setAttribute("aria-pressed", i < 0 ? "true" : "false");
      const r = T.sens[racine];
      const n = i < 0 ? 0 : astres[i].n;
      fiche.replaceChildren(
        cree("p", { class: "mot", lang: "ar", dir: "rtl" }, i < 0 ? racine : astres[i].mot),
        cree("div", {},
          cree("p", { class: "trad" }, i < 0 ? r[0] : r[i + 1]),
          n ? cree("p", { class: "compte" }, (T.fois[pluriel.select(n)] || T.fois.other).replace("{n}", n)) : null),
      );
    }
    function choisir(r, bouton) {
      racine = r;
      $$("button", choix).forEach((b) => b.setAttribute("aria-pressed", b === bouton ? "true" : "false"));
      astres.forEach((a) => (a.b.remove(), a.fil.remove(), a.point.remove()));
      noyau.textContent = r;
      const mots = D.racines[r];
      astres = mots.map(([mot, n], i) => {
        const b = cree("button", { type: "button", class: "astre", lang: "ar", dir: "rtl", onclick: () => montrer(i) }, mot);
        const fil = cree("path", {});
        const point = cree("circle", { r: 2.2 });
        const x = Math.sin((i + 1) * 12.9898) * 43758.5453;
        const h = x - Math.floor(x);
        scene.append(b);
        fils.append(fil, point);
        return {
          b, fil, point, mot, n, h,
          angle: -Math.PI / 2 + (i / mots.length) * 2 * Math.PI,
          courbe: (i % 2 ? 1 : -1) * (6 + 7 * h),
        };
      });
      naissance = performance.now();
      montrer(0);
      placer(CALME.oui ? Infinity : naissance);
    }
    function placer(ms) {
      const w = scene.clientWidth;
      const h = scene.clientHeight;
      const cx = w / 2;
      const cy = h / 2;
      const rx = Math.min(w * 0.355, 190);
      const ry = h * 0.385;
      astres.forEach((a, i) => {
        const u = ms === Infinity ? 1 : borne((ms - naissance - i * 45) / 900);
        const e = 1 - (1 - u) ** 4;
        const f = ms === Infinity ? 0 : ms / 16000;
        const x = cx + rx * Math.cos(a.angle) * e + 4 * Math.sin(2 * Math.PI * (f * (1 + (i % 3)) + a.h));
        const y = cy + ry * Math.sin(a.angle) * e + 4 * Math.cos(2 * Math.PI * (f * (1 + ((i + 1) % 2)) + a.h * 7.3));
        a.b.style.transform = `translate(-50%, -50%) translate(${x}px, ${y}px)`;
        a.b.style.opacity = u;
        const dx = x - cx;
        const dy = y - cy;
        const l = Math.max(1, Math.hypot(dx, dy));
        const ux = dx / l;
        const uy = dy / l;
        const stop = Math.max(NOYAU + 8, l - (Math.abs(ux) * (a.b.offsetWidth / 2 + 6) + Math.abs(uy) * 24));
        const sx = cx + ux * (NOYAU + 3);
        const sy = cy + uy * (NOYAU + 3);
        const fx = cx + ux * stop;
        const fy = cy + uy * stop;
        a.fil.setAttribute("d", `M${sx} ${sy}Q${(sx + fx) / 2 - uy * a.courbe} ${(sy + fy) / 2 + ux * a.courbe} ${fx} ${fy}`);
        a.fil.style.opacity = u;
        a.point.setAttribute("cx", fx);
        a.point.setAttribute("cy", fy);
        a.point.style.opacity = u * (0.65 + 0.35 * Math.sin(ms === Infinity ? 1 : ms / 700 + i * 2));
      });
    }
    noyau.addEventListener("click", () => montrer(-1));
    for (const r in D.racines) {
      const b = cree("button", { type: "button", onclick: () => choisir(r, b) },
        cree("span", { lang: "ar", dir: "rtl" }, r), cree("span", {}, T.noms[r]));
      choix.append(b);
    }
    choisir(Object.keys(D.racines)[0], choix.firstChild);
    new ResizeObserver(() => CALME.oui && placer(Infinity)).observe(scene);
    animer(el, (ms) => ms && placer(ms), () => placer(Infinity));
  }

  /* Réciter ensemble : les pensées de tasbīḥ montent dans le ciel
     (TasbihLayer.tsx). Rien ne part sur le réseau. */
  const DHIKR = [
    ["سُبْحَانَ ٱللَّهِ", "Subhanallah", "47, 120, 196"],
    ["ٱلْحَمْدُ لِلَّهِ", "Alhamdulillah", "40, 118, 83"],
    ["أَسْتَغْفِرُ ٱللَّهَ", "Astaghfirullah", "122, 80, 196"],
    ["ٱللَّهُ أَكْبَرُ", "Allahu Akbar", "156, 116, 24"],
    ["لَا إِلَٰهَ إِلَّا ٱللَّهُ", "La ilaha illallah", "108, 116, 136"],
  ];
  async function ensemble(el, T) {
    const cieux = cree("div", { class: "pensees", "aria-hidden": "true" });
    const rang = cree("div", { class: "dhikr", role: "group", "aria-label": T.tasbih });
    const teinte = $(".ciel").appendChild(cree("div", { class: "teinte" }));
    el.append(cree("div", { class: "tasbih" }, cieux, rang), cree("p", { class: "legende-demo" }, T.note));
    const comptes = DHIKR.map(() => 0);
    const vives = DHIKR.map(() => null);
    let retomber = 0;
    DHIKR.forEach(([ar, lat, rgb], i) => {
      const compte = cree("span", { class: "total" });
      const b = cree("button", { type: "button", onclick: () => toucher(i, b, compte) },
        cree("span", { class: "ar", lang: "ar", dir: "rtl" }, ar),
        LANGUE === "ar" ? null : cree("span", { class: "lat" }, lat), compte);
      rang.append(b);
    });
    function toucher(i, bouton, compte) {
      const n = ++comptes[i];
      compte.textContent = n;
      compte.classList.toggle("dore", n >= 33);
      if (navigator.vibrate) navigator.vibrate(8);
      const rgb = DHIKR[i][2];
      teinte.style.color = `rgb(${rgb})`;
      teinte.style.opacity = 1;
      clearTimeout(retomber);
      retomber = setTimeout(() => (teinte.style.opacity = 0), 4000);
      let p = vives[i];
      if (!p) {
        const e = cree("p", { class: "pensee", lang: "ar", dir: "rtl", style: `--c:${rgb}` }, DHIKR[i][0], cree("b", {}, ""));
        const a = cieux.getBoundingClientRect();
        const r = bouton.getBoundingClientRect();
        const demi = 92;
        const x = Math.min(a.width - demi, Math.max(demi, r.left + r.width / 2 - a.left + (Math.random() - 0.5) * 50));
        const y = Math.min(r.top - a.top - 34, a.height - 34);
        e.style.left = `${x}px`;
        e.style.top = `${y}px`;
        cieux.append(e);
        p = vives[i] = { e, y, coups: 0, minuteur: 0 };
        if (!CALME.oui)
          e.animate([{ opacity: 0, transform: "translate(-50%, 40%) scale(0.8)" }, { opacity: 1, transform: "translate(-50%, -50%) scale(1)" }], { duration: 260, easing: "ease-out" });
      }
      p.coups++;
      p.e.lastChild.textContent = n;
      p.e.classList.toggle("doree", n >= 33);
      const force = 1 + 0.22 * (1 - Math.exp(-(p.coups - 1) / 10));
      p.e.style.transform = `translate(-50%, -50%) scale(${force})`;
      if (p.coups > 1 && !CALME.oui)
        p.e.animate([{ transform: `translate(-50%, -50%) scale(${force * 1.09})` }, { transform: `translate(-50%, -50%) scale(${force})` }], { duration: 220, easing: "ease-out" });
      clearTimeout(p.minuteur);
      p.minuteur = setTimeout(() => {
        vives[i] = null;
        const monte = CALME.oui ? 0 : p.y + 60;
        p.e
          .animate(
            [
              { transform: `translate(-50%, -50%) scale(${force})`, opacity: 1 },
              { transform: `translate(-50%, calc(-50% - ${monte * 0.72}px)) scale(${force})`, opacity: 1, offset: 0.7 },
              { transform: `translate(-50%, calc(-50% - ${monte}px)) scale(${force})`, opacity: 0 },
            ],
            { duration: CALME.oui ? 1500 : 5200, easing: "cubic-bezier(0.3, 0, 0.6, 1)", fill: "forwards" },
          )
          .finished.then(() => p.e.remove());
      }, 750);
    }
  }

  /* ── Mise en route ── */
  function demos() {
    let D = null;
    const faire = { lire, ecouter, memoriser, comprendre, ensemble };
    // On guette la scène : sur grand écran, « Lire » n'a pas de boîte à elle
    // (display: contents).
    const attente = new IntersectionObserver(
      (l) => {
        for (const x of l) {
          if (!x.isIntersecting) continue;
          attente.unobserve(x.target);
          D = D || json("demos.json");
          const el = $("[data-demo]", x.target);
          const nom = el.dataset.demo;
          D.then((d) => faire[nom](el, TEXTE[nom], d)).catch((e) => console.error(nom, e));
        }
      },
      { rootMargin: "120% 0px" },
    );
    $$(".scene").forEach((e) => attente.observe(e));
  }

  /* Bouton « Arrêter les animations » du pied de page. */
  function pause() {
    const b = $(".pause");
    const textes = [b.textContent, b.dataset.reprise];
    b.hidden = false;
    b.addEventListener("click", () => {
      CALME.arret = !CALME.arret;
      CALME.oui = SOBRE || CALME.arret;
      b.textContent = textes[CALME.arret ? 1 : 0];
      dispatchEvent(new Event("calme"));
    });
  }

  /* Menu des langues : se ferme en touchant ailleurs ou avec Échap. */
  function langues() {
    const menu = $(".langues");
    addEventListener("click", (e) => {
      if (menu.open && !menu.contains(e.target)) menu.open = false;
    });
    addEventListener("keydown", (e) => {
      if (e.key !== "Escape" || !menu.open) return;
      menu.open = false;
      $("summary", menu).focus();
    });
  }

  ciel();
  heures();
  demos();
  pause();
  langues();
  mondial().catch(() => {
    // Données absentes : le verset écrit dans la page reste, sans la légende.
    $(".legende").hidden = true;
    $("#mondial").classList.add("vivant");
  });
})();
