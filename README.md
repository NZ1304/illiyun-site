# Illiyun — site vitrine

Site statique de l'application Illiyun (عِلِّيُّون), dans les mêmes langues que l'app (fr / ar / en / es / it),
publié avec GitHub Pages. Aucun outil de build : Python 3 suffit.

## Adresses à ne jamais changer

Elles figurent dans le dossier CNDP, les fiches App Store et Google Play et l'app
elle-même (`src/utils/site.ts`, `TurnstileCaptcha.tsx`) :

| Page | Rôle |
|---|---|
| `index.html` | Redirige vers la langue du navigateur (une des cinq, sinon fr) |
| `fr/`, `ar/`, `en/`, `es/`, `it/` | Présentation de l'app |
| `*/privacy.html` | Politique de confidentialité (stores, loi 09-08) |
| `*/delete-account.html` | Demande de suppression de compte (exigée par Google Play pour les apps avec compte) |
| `*/donate.html` | Soutenir l'app (dons en ligne : à ouvrir) |
| `captcha.html` | CAPTCHA de la connexion dans l'app : ne pas y toucher |

Une refonte graphique ne change pas un mot des pages `privacy`, `delete-account` et
`donate`, ni leur date. Modifier leur texte : changer aussi `UPDATED`, et vérifier que
le dossier CNDP dit la même chose.

## Modifier

| Fichier | Contenu |
|---|---|
| `build.py` | Réglages, pages de texte (confidentialité, suppression, soutien), en-tête, pied, page racine, CAPTCHA |
| `textes.py` | Textes de l'accueil et de ses démonstrations, dans les cinq langues |
| `accueil.py` | Gabarit de l'accueil |
| `assets/style.css` | Couleurs, polices, éléments communs, pages de texte |
| `assets/accueil.css`, `assets/accueil.js` | Accueil : ciel, récitation mondiale, démonstrations |
| `outils/` | Fabrique les données et les médias à partir de l'app (voir plus bas) |

Après une modification :

```bash
python build.py
git add -A && git commit -m "..." && git pull --rebase && git push
```

Les pages HTML générées sont commitées (GitHub Pages les sert telles quelles). Pour
voir le site avant de publier : `python -m http.server`, puis `localhost:8000/fr/`.

## L'accueil

« Le Coran, de l'aube à la nuit » : la page suit une journée. À l'ouverture, le ciel de
l'app à l'heure de la ville du visiteur (déduite du fuseau horaire, dans le navigateur)
et le verset de la récitation mondiale, le même qu'au même instant dans l'app. En
descendant, une prière, un ciel et une fonction : Fajr et Lire, Dhuhr et Écouter, Asr
et Mémoriser, Maghrib et Comprendre, Isha et Réciter ensemble. L'aube revient, puis
l'origine du nom (83:18-19), la promesse et l'installation.

- Aucun cookie, aucune mesure, aucune requête vers un tiers : la page Confidentialité
  le dit, cela doit rester vrai. C'est pourquoi la démonstration « Écouter » est sans
  son (les récitations viennent d'EveryAyah).
- Mouvement réduit (réglage du téléphone) : images fixes. Le pied de page a aussi un
  bouton « Arrêter les animations ».
- N'annoncer que ce que contient la version publiée sur l'App Store.

Données tirées de l'app, à refaire si l'app change (commandes en tête de chaque
fichier ; il faut le dépôt `qurapp` à côté) :

| Outil | Écrit | À refaire quand |
|---|---|---|
| `outils/recitation.ts` | `assets/recitation/` | le calendrier de la récitation mondiale change (`sync-timeline.json`, `verseChunks.ts`) : sinon le site et l'app ne montrent plus le même verset |
| `outils/heures.ts` | `assets/heures.js` | le calcul des heures de prière change (`prayerTimes.ts`) |
| `outils/demos.py` | `assets/demos.json`, `assets/mushaf/`, deux polices | thèmes, minutages ou racines |
| `outils/ciel.py` | `assets/ciel/` | les vidéos du ciel |
| `outils/partage.html` | `assets/partage.jpg` (à capturer en 1200 × 630) | l'image des liens partagés |

## Reste à faire

- `PLAY_URL` (`build.py`) : lien Google Play, une fois l'app publiée. Le bouton apparaît et
  « Bientôt sur Google Play » disparaît partout.
- `CNDP_DECLARATION` (`build.py`) : numéro de déclaration CNDP, une fois obtenu (sinon la ligne n'apparaît pas).
- Page Soutenir : lien de don, une fois le moyen de paiement choisi. Attention : Google Play n'accepte les liens de don dans l'app que pour des organismes exonérés d'impôts ; sur le site, pas de restriction.

Déjà remplis : `APP_STORE_URL` (en ligne depuis le 11 décembre 2026), `CONTROLLER`
(responsable du traitement), `CONTACT_EMAIL` (`contact@illiyun.app`).

## Publication et domaine

GitHub Pages : dépôt `illiyun-site` → Settings → Pages → *Deploy from a branch*,
branche `main`, dossier `/ (root)`. Domaine **`illiyun.app`** (acheté le
25 octobre 2026), déclaré par le fichier `CNAME` à la racine (ne pas le supprimer).
L'ancienne adresse `https://nz1304.github.io/illiyun-site/` redirige vers le domaine.

Mise en place (une fois) :

1. Chez le registraire, entrées DNS du domaine :

   | Type | Nom | Valeur |
   |---|---|---|
   | A | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (4 entrées) |
   | AAAA | `@` | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` (4 entrées) |
   | CNAME | `www` | `nz1304.github.io` |

   Garder les entrées MX / TXT de la messagerie (`contact@illiyun.app`).
2. Settings → Pages → Custom domain : `illiyun.app` (déjà rempli par le fichier
   `CNAME`), attendre « DNS check successful ».
3. Cocher **Enforce HTTPS** dès que la case est disponible. Le domaine `.app`
   n'existe qu'en HTTPS (préchargé HSTS dans les navigateurs) : tant que GitHub
   n'a pas émis le certificat (quelques minutes à une heure après le DNS), le
   site n'est pas joignable.
4. Conseillé : GitHub → Settings (du compte) → Pages → *Add a verified domain*
   → `illiyun.app` (entrée TXT), pour que personne d'autre ne puisse le
   rattacher à un dépôt.

Adresses publiques : `https://illiyun.app/` ; confidentialité
`https://illiyun.app/fr/privacy.html` (`en/`, `ar/`, `es/`, `it/`) ; suppression de compte
`https://illiyun.app/fr/delete-account.html` (à donner à Google Play).

Plus tard : le même domaine comme adresse d'envoi des codes de connexion
(Brevo / Resend, entrées SPF / DKIM) à la place de Gmail.

## Polices et crédits

Tout est servi par le site. Polices (`assets/fonts/LICENCES.txt`) : Uthmanic Hafs,
Uthmanic Warsh et police de la page 1 du mushaf (Complexe du Roi Fahd) ; Cormorant
Garamond, Source Serif 4, Scheherazade New et Noto Naskh Arabic (OFL 1.1).
Minutage des mots : quran-align, Collin Fair (CC BY 4.0). Heures de prière : adhan-js
(MIT). Icône de mosquée : Tabler Icons (MIT).

Logo : celui de l'app. Calligraphie dorée (`calligraphie.webp`) et icône émeraude et or
pour le favicon et l'icône iPhone, tirées de `qurapp/assets/images`. `logo.png`
(ancien en-tête) reste en place pour les liens qui l'utiliseraient.
