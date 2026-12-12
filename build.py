"""Génère le site vitrine d'Illiyun (pages statiques, 3 langues).

    python build.py

Écrit fr/, ar/, en/ (index, privacy, delete-account, donate) et la page
racine index.html (choix de la langue). Rien à installer : Python 3 seul.
Modifier les textes ci-dessous, relancer, puis commiter les fichiers générés.
"""

from pathlib import Path

ROOT = Path(__file__).parent

# ── Réglages ─────────────────────────────────────────────────────────────
CONTACT_EMAIL = "contact@illiyun.app"
# Clé publique du widget Cloudflare Turnstile « Illiyun » (CAPTCHA de la
# connexion dans l'app ; widget limité au domaine illiyun.app). Publique par
# nature ; la clé secrète est dans Supabase, jamais ici.
TURNSTILE_SITE_KEY = "0x4AAAAAAF_9woeiSgPrcGGb"
# Liens des stores : None tant que l'app n'y est pas publiée.
PLAY_URL = None
APP_STORE_URL = None
# Responsable du traitement (loi 09-08) : à compléter (nom, ville).
CONTROLLER = {
    "fr": "Noure ZENATI, éditeur de l'application Illiyun (Rabat, Maroc)",
    "en": "Noure ZENATI, publisher of the Illiyun app (Rabat, Morocco)",
    "ar": "Noure ZENATI، ناشر تطبيق عِلِّيُّون (الرباط، المغرب)",
}
# Numéro de déclaration CNDP : None tant qu'il n'existe pas.
CNDP_DECLARATION = None
UPDATED = {
    "fr": "12 décembre 2026",
    "en": "12 December 2026",
    "ar": "12 ديسمبر 2026",
}

LANGS = ["fr", "ar", "en"]
LANG_NAMES = {"fr": "Français", "ar": "العربية", "en": "English"}

# Sourate al-Muṭaffifīn 83:18-19, d'où vient le nom de l'app (texte Hafs du
# Mushaf, police Uthmanic Hafs ; les numéros sont dessinés dans la rosace).
VERSE_WORDS = [
    "كـَلَّآ", "إِنَّ", "كِتَٰبَ", "ٱلۡأَبۡرَارِ", "لَفِي", "عِلِّيِّينَ", "#١٨",
    "وَمَآ", "أَدۡرَىٰكَ", "مَا", "عِلِّيُّونَ", "#١٩",
]

STAR = (
    '<svg class="star" viewBox="0 0 28 28" aria-hidden="true">'
    '<path fill="none" stroke="currentColor" stroke-width="1.4" '
    'd="M7 7h14v14H7zM14 4.1 23.9 14 14 23.9 4.1 14z"/></svg>'
)

# ── Textes communs ───────────────────────────────────────────────────────
T = {
    "fr": {
        "nav_privacy": "Confidentialité",
        "nav_delete": "Supprimer un compte",
        "nav_donate": "Soutenir",
        "nav_contact": "Contact",
        "credits": (
            "Texte du Coran et polices : Complexe du Roi Fahd (KFGQPC), "
            "Quran Foundation. Tafsirs et traductions : QuranEnc, Quran.com, "
            "QUL. Dictionnaires : al-Mufradāt (OpenITI), Lane's Lexicon. "
            "Récitations : EveryAyah, MP3Quran."
        ),
        "verse_ref": "Sourate al-Muṭaffifīn, versets 18 et 19",
        "home_title": "Illiyun, le Coran à lire et à comprendre",
        "home_desc": (
            "Application gratuite et sans publicité pour lire, écouter, "
            "comprendre et mémoriser le Coran, en Hafs ou en Warsh."
        ),
    },
    "en": {
        "nav_privacy": "Privacy",
        "nav_delete": "Delete an account",
        "nav_donate": "Support",
        "nav_contact": "Contact",
        "credits": (
            "Quran text and fonts: King Fahd Complex (KFGQPC), Quran "
            "Foundation. Tafsirs and translations: QuranEnc, Quran.com, QUL. "
            "Dictionaries: al-Mufradāt (OpenITI), Lane's Lexicon. "
            "Recitations: EveryAyah, MP3Quran."
        ),
        "verse_ref": "Surah al-Muṭaffifīn, verses 18 and 19",
        "home_title": "Illiyun, the Quran to read and understand",
        "home_desc": (
            "A free, ad-free app to read, listen to, understand and memorize "
            "the Quran, in Hafs or Warsh."
        ),
    },
    "ar": {
        "nav_privacy": "الخصوصية",
        "nav_delete": "حذف حساب",
        "nav_donate": "ادعم التطبيق",
        "nav_contact": "اتصل بنا",
        "credits": (
            "نص القرآن والخطوط: مجمع الملك فهد لطباعة المصحف الشريف، "
            "Quran Foundation. التفاسير والترجمات: QuranEnc وQuran.com وQUL. "
            "المعاجم: المفردات للراغب (OpenITI)، ومعجم لين. "
            "التلاوات: EveryAyah وMP3Quran."
        ),
        "verse_ref": "سورة المطففين، الآيتان 18 و19",
        "home_title": "عِلِّيُّون، القرآن قراءةً وفهمًا",
        "home_desc": (
            "تطبيق مجاني بلا إعلانات لقراءة القرآن والاستماع إليه وفهمه "
            "وحفظه، برواية حفص أو ورش."
        ),
    },
}

# ── Accueil ──────────────────────────────────────────────────────────────
HOME = {
    "fr": {
        "h1": "Illiyun",
        "lead": (
            "Lire le Coran page par page, tel qu'il est imprimé, puis "
            "comprendre chaque verset et chaque mot."
        ),
        "status": "Bientôt sur l'App Store et Google Play.",
        "play": "Télécharger sur Google Play",
        "appstore": "Télécharger sur l'App Store",
        "body": f"""
<h2>Lire</h2>
<p>Le mushaf de Médine en Hafs et le mushaf Warsh au pointage maghrébin, avec
la mise en page exacte de chaque page. Touchez un mot pour ouvrir sa
définition ; un appui long ouvre le verset, son tafsir et sa traduction.</p>
<p>Pour le confort des yeux : zoom à deux doigts, apparence claire ou sombre,
plusieurs thèmes, couleurs du tajwīd et mode daltonien. Les mots que vous avez
mémorisés peuvent s'afficher en couleur sur la page.</p>

<h2>Écouter</h2>
<p>De grands récitateurs en Hafs et en Warsh, dont Omar Al-Qazabri, verset par
verset ou en continu, avec le texte qui suit la voix mot à mot. Répétition d'un
passage pour apprendre, vitesse réglable, minuterie d'arrêt, et
téléchargement pour écouter sans connexion.</p>

<h2>Comprendre</h2>
<p>Pour chaque verset, des tafsirs et des traductions en arabe, français,
anglais, espagnol et italien. Chaque mot mène à sa traduction mot à mot, à sa
racine et au Lexique Illiyun, avec les autres mots de la même racine.</p>

<h2>Mémoriser</h2>
<p>Marquez chaque mot su ou difficile, masquez le texte pour vous tester,
récitez de mémoire, et suivez votre progression sourate par sourate. Vos
difficultés sont rassemblées pour y revenir.</p>

<h2>Le ciel et la récitation mondiale</h2>
<p>L'accueil s'ouvre sur un ciel animé qui suit les heures de prière de votre
ville, avec la prochaine prière toujours en vue. En plein écran, rejoignez la
récitation mondiale : le même verset, au même moment, pour tous les lecteurs
d'Illiyun, avec des boutons de tasbīḥ pour votre dhikr.</p>

<h2>Chercher et garder le fil</h2>
<p>Recherche d'un passage, d'un verset ou d'un mot, même tapé sans voyelles.
Reprise de la lecture là où vous vous êtes arrêté, signets en couleur, notes
personnelles sur les versets, mot du jour, et partage d'un verset en image.
Aucun compte n'est nécessaire.</p>

{STAR}

<h2>Gratuit, sans publicité</h2>
<p>Illiyun n'a ni publicité, ni fonction payante, ni mesure d'audience. Si
vous souhaitez participer à ses frais, la page <a href="donate.html">Soutenir</a>
explique comment.</p>
""",
    },
    "en": {
        "h1": "Illiyun",
        "lead": (
            "Read the Quran page by page, as it is printed, then understand "
            "each verse and each word."
        ),
        "status": "Coming soon to the App Store and Google Play.",
        "play": "Get it on Google Play",
        "appstore": "Download on the App Store",
        "body": f"""
<h2>Read</h2>
<p>The Madinah mushaf in Hafs and the Warsh mushaf in Maghrebi script, with the
exact layout of every page. Tap a word to open its definition; a long press
opens the verse, its tafsir and its translation.</p>
<p>For tired eyes: pinch zoom, light or dark appearance, several themes,
tajweed colours and a colour-blind mode. The words you have memorized can be
shown in colour on the page.</p>

<h2>Listen</h2>
<p>Great reciters in Hafs and Warsh, including Omar Al-Qazabri, verse by verse
or continuously, with the text following the voice word by word. Repeat a
passage to learn it, adjust the speed, set a sleep timer, and download to
listen offline.</p>

<h2>Understand</h2>
<p>For each verse, tafsirs and translations in Arabic, French, English,
Spanish and Italian. Each word leads to its word-by-word translation, its root
and the Illiyun Lexicon, with the other words of the same root.</p>

<h2>Memorize</h2>
<p>Mark each word known or difficult, hide the text to test yourself, recite
from memory, and follow your progress surah by surah. Your difficulties are
gathered in one place to come back to.</p>

<h2>The sky and the worldwide recitation</h2>
<p>The home screen opens on an animated sky that follows the prayer times of
your city, with the next prayer always in view. In full screen, join the
worldwide recitation: the same verse, at the same moment, for every Illiyun
reader, with tasbih buttons for your dhikr.</p>

<h2>Search and keep your place</h2>
<p>Search for a passage, a verse or a word, even typed without vowels. Resume
where you stopped, colour bookmarks, personal notes on verses, a word of the
day, and share a verse as an image. No account needed.</p>

{STAR}

<h2>Free, without ads</h2>
<p>Illiyun has no ads, no paid features and no audience tracking. If you would
like to help with its costs, the <a href="donate.html">Support</a> page
explains how.</p>
""",
    },
    "ar": {
        "h1": "عِلِّيُّون",
        "lead": (
            "اقرأ القرآن صفحةً صفحة كما هو في المصحف المطبوع، ثم افهم كل آية "
            "وكل كلمة."
        ),
        "status": "قريبًا على App Store وGoogle Play.",
        "play": "حمّله من Google Play",
        "appstore": "حمّله من App Store",
        "body": f"""
<h2>القراءة</h2>
<p>مصحف المدينة برواية حفص، ومصحف ورش بالضبط المغربي، بترتيب كل صفحة كما هو في
المطبوع. المس كلمةً لتفتح معناها، واضغط مطوّلًا لتفتح الآية وتفسيرها
وترجمتها.</p>
<p>ولراحة العين: تكبير بإصبعين، ومظهر فاتح أو داكن، وعدة سمات، وألوان التجويد،
ووضع لعمى الألوان. ويمكن أن تظهر الكلمات التي حفظتها ملوّنةً على الصفحة.</p>

<h2>الاستماع</h2>
<p>كبار القرّاء برواية حفص وورش، ومنهم عمر القزابري، آيةً آية أو متتابعًا، والنص
يتبع الصوت كلمةً كلمة. تكرار مقطع للحفظ، وضبط السرعة، ومؤقّت للإيقاف، والتنزيل
للاستماع دون اتصال.</p>

<h2>الفهم</h2>
<p>لكل آية تفاسير وترجمات بالعربية والفرنسية والإنجليزية والإسبانية
والإيطالية. وكل كلمة تقود إلى ترجمتها كلمةً كلمة، وإلى جذرها، وإلى معجم
عِلِّيُّون مع سائر كلمات الجذر نفسه.</p>

<h2>الحفظ</h2>
<p>علِّم كل كلمة محفوظة أو صعبة، وأخفِ النص لتختبر نفسك، وسمِّع غيبًا، وتابع
تقدّمك سورةً سورة. وتُجمع مواضع الصعوبة في مكان واحد لترجع إليها.</p>

<h2>السماء والتلاوة العالمية</h2>
<p>تُفتح الصفحة الرئيسية على سماء متحركة تتبع أوقات الصلاة في مدينتك، والصلاة
القادمة ظاهرة دائمًا. وفي ملء الشاشة، انضم إلى التلاوة العالمية: الآية نفسها في
اللحظة نفسها لكل قرّاء عِلِّيُّون، مع أزرار للتسبيح والذكر.</p>

<h2>البحث ومتابعة القراءة</h2>
<p>ابحث عن مقطع أو آية أو كلمة، ولو كتبتها دون تشكيل. استئناف القراءة من حيث
توقفت، وعلامات ملوّنة، وملاحظات شخصية على الآيات، وكلمة اليوم، ومشاركة الآية
كصورة. لا حاجة إلى حساب.</p>

{STAR}

<h2>مجاني بلا إعلانات</h2>
<p>ليس في عِلِّيُّون إعلانات ولا ميزات مدفوعة ولا تتبّع للزوار. إن أردت المساهمة
في نفقاته، فصفحة <a href="donate.html">ادعم التطبيق</a> تشرح الطريقة.</p>
""",
    },
}

# ── Confidentialité ──────────────────────────────────────────────────────
def privacy(lang: str) -> tuple[str, str]:
    e = CONTACT_EMAIL
    mail = f'<a href="mailto:{e}">{e}</a>'
    cndp = CNDP_DECLARATION
    if lang == "fr":
        cndp_line = (
            f"<p>Déclaration auprès de la CNDP : {cndp}.</p>" if cndp else ""
        )
        return "Politique de confidentialité", f"""
<h1 class="page-title">Politique de confidentialité</h1>
<p class="updated">Mise à jour : {UPDATED['fr']}</p>

<h2>En bref</h2>
<p>Illiyun fonctionne sans compte. Sans compte, vos réglages, vos signets et vos
dernières pages restent sur votre téléphone. Il n'y a ni publicité, ni mesure
d'audience, ni revente de données. Dans la version actuelle de l'app, les
comptes ne sont pas encore ouverts et aucune statistique d'usage n'est
envoyée.</p>

<h2>Sans compte</h2>
<ul>
<li><strong>Sur votre téléphone :</strong> réglages, signets, notes, dernière
page lue, suivi de la mémorisation (versets marqués, dates de
révision). Ces données ne quittent pas l'appareil et
disparaissent quand vous désinstallez l'app.</li>
<li><strong>Téléchargements :</strong> l'app télécharge des fichiers (pages du
mushaf Warsh, tafsirs, dictionnaire, polices du mushaf, récitations audio)
depuis GitHub, Quran Foundation et EveryAyah. Comme pour toute page web, ces services voient l'adresse IP de
votre téléphone. Aucun identifiant n'est envoyé.</li>
<li><strong>Recherche :</strong> la recherche dans le Coran se fait sur le
téléphone ; le texte cherché n'est envoyé nulle part.</li>
<li><strong>Lecteurs en ce moment :</strong> pour afficher combien de
personnes lisent Illiyun, et combien sont sur la même page, l'app envoie toutes
les minutes, tant qu'elle est ouverte, un identifiant tiré au hasard à chaque
lancement (sans lien avec vous ni avec un compte), la riwaya et la page lue.
Ces données sont hébergées par Supabase (Union européenne) et effacées quelques
minutes après la fermeture de l'app ; aucun historique n'est gardé. Cet envoi
fait partie du fonctionnement de l'app ; le nombre affiché peut être masqué
dans les options du ciel et de Lire.</li>
<li><strong>Statistiques anonymes</strong> (pas encore actives dans la version
actuelle de l'app) : pour savoir comment l'app est
utilisée et l'améliorer, elle envoie au plus une fois par heure des compteurs :
pages lues, temps de lecture et d'écoute, sourates et récitateurs, recherches
(leur nombre, jamais le texte cherché), fonctions utilisées, erreurs, et une
fois par jour le thème, l'apparence, la langue, la version de l'app et le
système (iOS ou Android). Avec eux part un identifiant d'appareil tiré au
hasard, sans lien avec vous ni avec un compte, qui sert seulement à compter les
appareils actifs et ceux qui reviennent. Rien sur vos signets, vos mots
mémorisés ou votre compte. Hébergé par Supabase (Union européenne) ; les jours
d'activité de l'identifiant sont effacés après 60 jours, l'identifiant après
120 jours sans venue ; seuls des totaux par jour sont gardés. Vous pouvez le
désactiver : Réglages → À propos → « Statistiques anonymes ».</li>
<li><strong>Protection contre les abus :</strong> pour empêcher qu'un
programme n'envoie en boucle de faux « lecteurs » ou de fausses statistiques,
le serveur compte les envois par adresse IP. L'adresse elle-même n'est jamais
enregistrée : seule une empreinte chiffrée et non réversible (avec une clé
secrète) est gardée, au plus 2 heures, puis effacée.</li>
<li><strong>Rapports de plantage :</strong> si l'app plante ou rencontre une
erreur, un rapport anonyme est envoyé à Sentry (hébergé dans l'Union
européenne, Francfort) : l'erreur, le modèle et la version du téléphone, la
version de l'app, la riwaya et la langue choisies. Il ne contient ni compte, ni
e-mail, ni texte saisi, ni capture d'écran. Gardé 90 jours au plus. Vous pouvez
le désactiver : Réglages → À propos → « Envoyer les rapports de plantage ».</li>
<li><strong>Récitation de mémoire</strong> (onglet Mémoriser, si la fonction est
disponible) : la voix est traitée par le service de reconnaissance vocale de votre téléphone
(Google sur Android). Illiyun n'enregistre pas l'audio.</li>
<li><strong>Ville du ciel et des horaires de prière :</strong> le ciel de
l'accueil suit le soleil de votre ville, et les horaires de prière sont
calculés pour elle, sur le téléphone. Par défaut, elle est déduite du fuseau horaire du téléphone, sans rien
demander. Vous pouvez aussi choisir votre ville dans une liste, ou appuyer sur
« Me localiser » : la position approximative du téléphone est alors lue une
fois, pour trouver la ville la plus proche. Seule la ville est gardée, sur le
téléphone ; la position n'est envoyée nulle part.</li>
</ul>

<h2>Avec un compte (facultatif)</h2>
<p>Les comptes ne sont pas encore ouverts dans la version actuelle de l'app ;
ce qui suit s'appliquera à leur ouverture.</p>
<p>Le compte sert à retrouver vos réglages et vos signets sur un
autre téléphone. Il conserve :</p>
<ul>
<li>votre adresse e-mail, qui sert à vous connecter avec un code à usage
unique (pas de mot de passe) ;</li>
<li>le nom que vous avez choisi pour la salutation de l'accueil, si vous en
avez saisi un (facultatif) ;</li>
<li>vos réglages, vos signets, vos dernières pages lues, votre suivi de
mémorisation (état des versets, dates de révision des pages) et vos notes
personnelles sur les versets, avec leur date de modification.</li>
</ul>
<p>Mots difficiles : chaque nuit, les marques de mémorisation des comptes
(mots marqués sus ou difficiles) sont additionnées pour repérer les mots que
beaucoup de mémorisateurs ont du mal à retenir. Seul le résultat est gardé :
pour chaque mot, le nombre de comptes et la part de marques « difficile ». Un
mot n'apparaît que si au moins 10 comptes l'ont marqué ; il est impossible
d'y retrouver les marques d'une personne. Ce résultat pourra être affiché à
tous les utilisateurs de l'app. Les marques des téléphones sans compte ne
sont jamais envoyées.</p>
<p>Ces données sont hébergées par Supabase, dans l'Union européenne (Francfort,
Allemagne). Les codes de connexion sont envoyés par un service d'envoi
d'e-mails. Avant l'envoi du code, une vérification anti-robots de Cloudflare
(Turnstile) s'affiche : elle voit l'adresse IP et des informations techniques
du téléphone le temps de la vérification, sans cookie publicitaire ni
suivi. Elles sont gardées tant que le compte existe et effacées à sa
suppression.</p>

<h2>Vos droits</h2>
<p>Vous pouvez accéder à vos données, les corriger ou les faire supprimer
(loi marocaine 09-08 et règles équivalentes). Pour supprimer votre compte, voir
<a href="delete-account.html">Supprimer un compte</a>. Pour toute autre demande :
{mail}.</p>

<h2>Responsable</h2>
<p>Le responsable du traitement est {CONTROLLER['fr']}. Contact : {mail}.</p>
{cndp_line}

<h2>Ce site</h2>
<p>Ce site ne dépose aucun cookie et ne mesure pas son audience. Il est hébergé
par GitHub Pages, qui reçoit l'adresse IP des visiteurs pour servir les
pages.</p>

<h2>Changements</h2>
<p>Toute modification de cette politique sera publiée sur cette page, avec sa
date.</p>
"""
    if lang == "en":
        cndp_line = (
            f"<p>Declaration to the CNDP (Morocco): {cndp}.</p>" if cndp else ""
        )
        return "Privacy policy", f"""
<h1 class="page-title">Privacy policy</h1>
<p class="updated">Updated: {UPDATED['en']}</p>

<h2>In short</h2>
<p>Illiyun works without an account. Without one, your settings, bookmarks and
last pages stay on your phone. There are no ads, no audience tracking and no
sale of data. In the current version of the app, accounts are not open yet and
no usage statistics are sent.</p>

<h2>Without an account</h2>
<ul>
<li><strong>On your phone:</strong> settings, bookmarks, notes, last page read,
memorization tracking (marked verses, review dates). This data never leaves the device and is removed when you
uninstall the app.</li>
<li><strong>Downloads:</strong> the app downloads files (Warsh mushaf pages,
tafsirs, dictionary, mushaf fonts, audio recitations) from GitHub, Quran
Foundation and EveryAyah. As with any
web page, these services see your phone's IP address. No identifier is
sent.</li>
<li><strong>Search:</strong> searching the Quran happens on the phone; the text
you search for is sent nowhere.</li>
<li><strong>Readers right now:</strong> to show how many people are reading
Illiyun, and how many are on the same page, the app sends every minute, while it
is open, an identifier drawn at random at each launch (not linked to you or to
an account), the riwaya and the page being read. This data is hosted by
Supabase (European Union) and erased a few minutes after the app is closed; no
history is kept. This is part of how the app works; the number shown can be
hidden in the sky and Read options.</li>
<li><strong>Anonymous statistics</strong> (not active yet in the current version
of the app): to know how the app is used and
improve it, it sends counters at most once an hour: pages read, reading and
listening time, surahs and reciters, searches (how many, never what you
searched for), features used, errors, and once a day the theme, appearance,
language, app version and system (iOS or Android). With them goes a device
identifier drawn at random, not linked to you or to an account, used only to
count active and returning devices. Nothing about your bookmarks, memorized
words or account. Hosted by Supabase (European Union); the identifier's active
days are erased after 60 days, the identifier after 120 days without use; only
daily totals are kept. You can turn it off: Settings → About → “Anonymous
statistics”.</li>
<li><strong>Abuse protection:</strong> to stop a program from sending fake
“readers” or fake statistics in a loop, the server counts requests per IP
address. The address itself is never stored: only an encrypted, non-reversible
fingerprint (made with a secret key) is kept, for 2 hours at most, then
erased.</li>
<li><strong>Crash reports:</strong> if the app crashes or hits an error, an
anonymous report is sent to Sentry (hosted in the European Union, Frankfurt):
the error, the phone model and system version, the app version, and the chosen
riwaya and language. It contains no account, email, typed text or screenshot.
Kept for 90 days at most. You can turn it off: Settings → About → “Send crash
reports”.</li>
<li><strong>Recite from memory</strong> (Memorize tab, where available): your
voice is
processed by your phone's speech recognition service (Google on Android).
Illiyun does not record the audio.</li>
<li><strong>City of the sky and prayer times:</strong> the home sky follows the
sun of your city, and prayer times are calculated for it, on the phone.
By default it is inferred from the phone's time zone, without asking anything.
You can also choose your city from a list, or tap “Locate me”: the phone's
approximate position is then read once, to find the nearest city. Only the city
is kept, on the phone; the position is sent nowhere.</li>
</ul>

<h2>With an account (optional)</h2>
<p>Accounts are not open yet in the current version of the app; the following
will apply once they are.</p>
<p>The account brings your settings and bookmarks to another phone. It
stores:</p>
<ul>
<li>your email address, used to sign in with a one-time code (no
password);</li>
<li>the name you chose for the home screen greeting, if you entered one
(optional);</li>
<li>your settings, bookmarks, last pages read, memorization tracking (verse
states, page review dates) and your personal notes on verses, with the time
they changed.</li>
</ul>
<p>Difficult words: every night, the memorization marks of accounts (words
marked known or difficult) are added up to find the words many memorizers
find hard to retain. Only the result is kept: for each word, the number of
accounts and the share of « difficult » marks. A word only appears once at
least 10 accounts have marked it; no one's own marks can be found in it. This
result may be shown to every user of the app. Marks on phones without an
account are never sent.</p>
<p>This data is hosted by Supabase in the European Union (Frankfurt, Germany).
Sign-in codes are sent by an email delivery service. Before the code is
sent, a Cloudflare anti-bot check (Turnstile) is shown: it sees the IP address
and technical information about the phone during the check, with no
advertising cookie or tracking. The data is kept while the
account exists and erased when it is deleted.</p>

<h2>Your rights</h2>
<p>You can access, correct or erase your data (Moroccan law 09-08 and
equivalent rules). To delete your account, see
<a href="delete-account.html">Delete an account</a>. For any other request:
{mail}.</p>

<h2>Controller</h2>
<p>The data controller is {CONTROLLER['en']}. Contact: {mail}.</p>
{cndp_line}

<h2>This website</h2>
<p>This website sets no cookies and does not track its visitors. It is hosted
by GitHub Pages, which receives visitors' IP addresses to serve the pages.</p>

<h2>Changes</h2>
<p>Any change to this policy will be published on this page, with its
date.</p>
"""
    cndp_line = (
        f"<p>رقم التصريح لدى اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع "
        f"الشخصي: {cndp}.</p>"
        if cndp
        else ""
    )
    return "سياسة الخصوصية", f"""
<h1 class="page-title">سياسة الخصوصية</h1>
<p class="updated">آخر تحديث: {UPDATED['ar']}</p>

<h2>باختصار</h2>
<p>يعمل عِلِّيُّون دون حساب. ومن غير حساب تبقى إعداداتك وعلاماتك وآخر صفحاتك على
هاتفك. لا إعلانات، ولا تتبّع للمستخدمين، ولا بيع للمعطيات. وفي الإصدار الحالي من
التطبيق لم تُفتح الحسابات بعد، ولا تُرسَل أي إحصاءات استخدام.</p>

<h2>من غير حساب</h2>
<ul>
<li><strong>على هاتفك:</strong> الإعدادات، والعلامات، والملاحظات، وآخر صفحة
قرأتها، ومتابعة الحفظ (الآيات المعلَّمة ومواعيد المراجعة). لا تغادر هذه المعطيات الجهاز، وتُمحى عند حذف التطبيق.</li>
<li><strong>التنزيلات:</strong> ينزّل التطبيق ملفات (صفحات مصحف ورش، والتفاسير،
والمعجم، وخطوط المصحف، والتلاوات الصوتية) من GitHub ومن Quran Foundation ومن
EveryAyah. وكما في أي صفحة ويب،
ترى هذه الخدمات عنوان IP لهاتفك. ولا يُرسَل أي مُعرِّف.</li>
<li><strong>البحث:</strong> يجري البحث في القرآن على الهاتف نفسه، ولا يُرسَل
النص الذي تبحث عنه إلى أي جهة.</li>
<li><strong>القرّاء الآن:</strong> لعرض عدد من يقرؤون في عِلِّيُّون ومن هم على
الصفحة نفسها، يرسل التطبيق كل دقيقة، ما دام مفتوحًا، مُعرِّفًا عشوائيًا يتجدد مع
كل تشغيل (لا صلة له بك ولا بحساب)، والرواية والصفحة المقروءة. وتُستضاف هذه
المعطيات لدى Supabase (الاتحاد الأوروبي) وتُمحى بعد دقائق من إغلاق التطبيق، ولا
يُحفظ أي سجل. وهذا جزء من عمل التطبيق؛ ويمكن إخفاء العدد المعروض من خيارات السماء
وخيارات القراءة.</li>
<li><strong>إحصاءات مجهولة</strong> (غير مفعّلة بعد في الإصدار الحالي من
التطبيق): لمعرفة كيف يُستخدم التطبيق وتحسينه،
يرسل مرة في الساعة على الأكثر عدّادات: الصفحات المقروءة، ومدة القراءة
والاستماع، والسور والقرّاء، وعمليات البحث (عددها فقط، لا النص المبحوث عنه)،
والميزات المستخدمة، والأخطاء، ومرة في اليوم المظهر والوضع واللغة وإصدار
التطبيق والنظام (iOS أو Android). ويُرسَل معها مُعرِّف جهاز عشوائي لا صلة له بك
ولا بحساب، لا يُستعمل إلا لعدّ الأجهزة النشطة والعائدة. ولا شيء عن علاماتك أو
كلماتك المحفوظة أو حسابك. تُستضاف لدى Supabase (الاتحاد الأوروبي)؛ وتُمحى أيام
نشاط المُعرِّف بعد 60 يومًا، والمُعرِّف بعد 120 يومًا دون استخدام، ولا تُحفظ إلا
مجاميع يومية. ويمكنك إيقافها: الإعدادات ← حول ← «إحصاءات مجهولة».</li>
<li><strong>الحماية من إساءة الاستخدام:</strong> لمنع برنامج من إرسال «قرّاء»
وهميين أو إحصاءات وهمية بشكل متكرر، يعدّ الخادم الطلبات الواردة من كل عنوان IP.
ولا يُحفظ العنوان نفسه أبدًا: تُحفظ بصمة مشفّرة لا يمكن عكسها (بمفتاح سرّي) مدة
ساعتين على الأكثر، ثم تُمحى.</li>
<li><strong>تقارير الأعطال:</strong> إذا توقف التطبيق أو صادف خطأً، يُرسَل
تقرير مجهول الهوية إلى Sentry (مستضاف في الاتحاد الأوروبي، فرانكفورت): الخطأ،
وطراز الهاتف وإصدار نظامه، وإصدار التطبيق، والرواية واللغة المختارتان. ولا يحتوي
على حساب ولا بريد إلكتروني ولا نص مكتوب ولا لقطة شاشة. ويُحفظ 90 يومًا على الأكثر.
ويمكنك إيقافه: الإعدادات ← حول التطبيق ← «إرسال تقارير الأعطال».</li>
<li><strong>التسميع غيبًا</strong> (قسم الحفظ، إن كان متاحًا): يعالج صوتَك نظامُ التعرّف
على الكلام في هاتفك (Google على أندرويد). ولا يسجّل عِلِّيُّون الصوت.</li>
<li><strong>مدينة السماء وأوقات الصلاة:</strong> تتبع سماء الصفحة الرئيسية شمس
مدينتك، وتُحسب أوقات الصلاة لها على الهاتف نفسه. وتُستنتج
افتراضيًا من المنطقة الزمنية للهاتف دون طلب أي شيء. ويمكنك أيضًا اختيار مدينتك من
قائمة، أو الضغط على «حدِّد موقعي»: فيُقرأ الموقع التقريبي للهاتف مرة واحدة لمعرفة
أقرب مدينة. ولا تُحفظ إلا المدينة، على الهاتف؛ ولا يُرسَل الموقع إلى أي جهة.</li>
</ul>

<h2>مع حساب (اختياري)</h2>
<p>لم تُفتح الحسابات بعد في الإصدار الحالي من التطبيق؛ وما يلي يسري عند
فتحها.</p>
<p>يُتيح لك الحساب أن تجد إعداداتك وعلاماتك على هاتف آخر. وهو يحفظ:</p>
<ul>
<li>بريدك الإلكتروني، ويُستعمل للدخول برمز يُستعمل مرة واحدة (دون كلمة
مرور)؛</li>
<li>الاسم الذي اخترته لتحية الصفحة الرئيسية، إن كتبت اسمًا (اختياري)؛</li>
<li>إعداداتك وعلاماتك وآخر صفحاتك ومتابعة حفظك (حالة الآيات ومواعيد مراجعة
الصفحات) وملاحظاتك الشخصية على الآيات، مع تاريخ تعديلها.</li>
</ul>
<p>الكلمات الصعبة: كل ليلة تُجمَع علامات الحفظ في الحسابات (الكلمات المعلَّمة
محفوظةً أو صعبةً) لمعرفة الكلمات التي يجد كثير من الحفّاظ صعوبة في حفظها. ولا
يُحفظ إلا النتيجة: لكل كلمة عدد الحسابات ونسبة علامات «صعبة». ولا تظهر كلمة
إلا إذا علَّمها 10 حسابات على الأقل، ولا يمكن أن يُعرف منها ما علَّمه شخص
بعينه. وقد تُعرَض هذه النتيجة على جميع مستخدمي التطبيق. أما علامات الهواتف
التي ليس فيها حساب فلا تُرسَل أبدًا.</p>
<p>تُستضاف هذه المعطيات لدى Supabase في الاتحاد الأوروبي (فرانكفورت، ألمانيا).
وتُرسَل رموز الدخول عبر خدمة لإرسال البريد. وقبل إرسال الرمز يظهر تحقق من
Cloudflare ‏(Turnstile) للتمييز بين الإنسان والبرامج الآلية: يرى عنوان IP
ومعلومات تقنية عن الهاتف أثناء التحقق فقط، دون ملفات تعريف إعلانية ولا تتبّع. وتُحفظ ما دام الحساب قائمًا، وتُمحى
عند حذفه.</p>

<h2>حقوقك</h2>
<p>يحق لك الاطلاع على معطياتك وتصحيحها وطلب محوها (القانون المغربي 09-08 وما
يماثله). لحذف حسابك، انظر صفحة <a href="delete-account.html">حذف حساب</a>.
ولأي طلب آخر: {mail}.</p>

<h2>المسؤول</h2>
<p>المسؤول عن المعالجة هو {CONTROLLER['ar']}. للتواصل: {mail}.</p>
{cndp_line}

<h2>هذا الموقع</h2>
<p>لا يضع هذا الموقع أي ملفات تعريف ارتباط ولا يتتبّع زواره. وهو مستضاف على
GitHub Pages، التي تتلقى عناوين IP للزوار لعرض الصفحات.</p>

<h2>التعديلات</h2>
<p>يُنشر أي تعديل لهذه السياسة في هذه الصفحة مع تاريخه.</p>
"""


# ── Suppression de compte ────────────────────────────────────────────────
def delete_account(lang: str) -> tuple[str, str]:
    e = CONTACT_EMAIL
    if lang == "fr":
        subject = "Suppression de compte Illiyun"
        mail = f'<a href="mailto:{e}?subject={subject.replace(" ", "%20")}">{e}</a>'
        return "Supprimer un compte", f"""
<h1 class="page-title">Supprimer votre compte Illiyun</h1>
<p class="updated">Mise à jour : {UPDATED['fr']}</p>

<p>Le compte Illiyun est facultatif. Le supprimer efface définitivement, sur nos
serveurs : votre adresse e-mail, votre nom (s'il a été saisi), vos réglages synchronisés, vos signets, vos
dernières pages lues, votre suivi de mémorisation et vos notes. Rien n'est
conservé.</p>

<h2>Depuis l'application</h2>
<ol>
<li>Ouvrez les réglages : <span class="path">Settings</span>, ou
<bdi class="path" lang="ar">الإعدادات</bdi> si l'application est en
arabe.</li>
<li>Dans la section <span class="path">Account</span>
(<bdi class="path" lang="ar">الحساب</bdi>), touchez
<span class="path">Delete my account</span>
(<bdi class="path" lang="ar">حذف حسابي</bdi>).</li>
<li>Pour confirmer, tapez l'adresse e-mail de votre compte, puis touchez
<span class="path">Delete</span> (<bdi class="path" lang="ar">حذف</bdi>).</li>
<li>La suppression est programmée dans <strong>30 jours</strong> : jusque-là,
rien n'est effacé et vous pouvez l'annuler en vous reconnectant
(<span class="path">Cancel deletion</span>). Ensuite, tout est effacé
définitivement.</li>
</ol>

<h2>Sans l'application</h2>
<p>Écrivez à {mail} depuis l'adresse e-mail de votre compte, avec pour objet
« {subject} ». Votre compte et ses données sont supprimés dans un délai de
30 jours, et vous recevez une confirmation par e-mail.</p>

<h2>Sur votre téléphone</h2>
<p class="note">Les réglages et signets enregistrés sur le téléphone restent
sur l'appareil, même sans compte. Ils disparaissent quand vous désinstallez
l'application.</p>
"""
    if lang == "en":
        subject = "Illiyun account deletion"
        mail = f'<a href="mailto:{e}?subject={subject.replace(" ", "%20")}">{e}</a>'
        return "Delete an account", f"""
<h1 class="page-title">Delete your Illiyun account</h1>
<p class="updated">Updated: {UPDATED['en']}</p>

<p>An Illiyun account is optional. Deleting it permanently erases, on our
servers: your email address, your name (if entered), your synced settings, your bookmarks, your last
pages read, your memorization tracking and your notes. Nothing is kept.</p>

<h2>From the app</h2>
<ol>
<li>Open <span class="path">Settings</span>.</li>
<li>In the <span class="path">Account</span> section, tap
<span class="path">Delete my account</span>.</li>
<li>To confirm, type your account's email address, then tap
<span class="path">Delete</span>.</li>
<li>Deletion is scheduled <strong>30 days</strong> later: until then nothing is
erased and you can cancel it by signing in again
(<span class="path">Cancel deletion</span>). After that, everything is erased
for good.</li>
</ol>

<h2>Without the app</h2>
<p>Write to {mail} from your account's email address, with the subject
“{subject}”. Your account and its data are deleted within 30 days, and you
receive a confirmation by email.</p>

<h2>On your phone</h2>
<p class="note">Settings and bookmarks saved on the phone stay on the device,
even without an account. They are removed when you uninstall the app.</p>
"""
    subject = "حذف حساب عليون"
    mail = f'<a href="mailto:{e}?subject={subject.replace(" ", "%20")}">{e}</a>'
    return "حذف حساب", f"""
<h1 class="page-title">حذف حسابك في عِلِّيُّون</h1>
<p class="updated">آخر تحديث: {UPDATED['ar']}</p>

<p>الحساب في عِلِّيُّون اختياري. وحذفه يمحو نهائيًا من خوادمنا: بريدك الإلكتروني،
واسمك (إن كتبته)، وإعداداتك المتزامنة، وعلاماتك، وآخر صفحاتك، ومتابعة حفظك، وملاحظاتك. ولا يُحتفظ بشيء.</p>

<h2>من التطبيق</h2>
<ol>
<li>افتح <span class="path">الإعدادات</span>.</li>
<li>في قسم <span class="path">الحساب</span>، المس
<span class="path">حذف حسابي</span>.</li>
<li>للتأكيد، اكتب البريد الإلكتروني لحسابك ثم اضغط
<bdi class="path" lang="ar">حذف</bdi>.</li>
<li>يُبرمَج الحذف بعد <strong>30 يومًا</strong>: لا يُمحى شيء قبل ذلك، ويمكنك
إلغاؤه بتسجيل الدخول من جديد (<bdi class="path" lang="ar">إلغاء الحذف</bdi>).
وبعدها يُمحى كل شيء نهائيًا.</li>
</ol>

<h2>من غير التطبيق</h2>
<p>راسلنا على {mail} من البريد الإلكتروني المرتبط بحسابك، بعنوان
«{subject}». يُحذف حسابك ومعطياته في أجل أقصاه 30 يومًا، وتصلك رسالة تأكيد.</p>

<h2>على هاتفك</h2>
<p class="note">تبقى الإعدادات والعلامات المحفوظة على الهاتف في الجهاز، حتى دون
حساب، وتُمحى عند حذف التطبيق.</p>
"""


# ── Soutenir ─────────────────────────────────────────────────────────────
def donate(lang: str) -> tuple[str, str]:
    mail = f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
    if lang == "fr":
        return "Soutenir", f"""
<h1 class="page-title">Soutenir Illiyun</h1>
<p>Illiyun est gratuit, sans publicité et sans fonction payante, et le restera.
Les dons servent à le faire fonctionner et à l'améliorer : serveurs, envoi des
e-mails de connexion, publication sur les boutiques d'applications, travail sur
de nouvelles fonctions.</p>
<p>Les dons en ligne ouvriront prochainement sur cette page. D'ici là, pour
proposer votre aide, écrivez à {mail}.</p>
<p class="note">Faire connaître l'application autour de vous, ou signaler une
erreur dans le texte, est aussi une aide précieuse.</p>
"""
    if lang == "en":
        return "Support", f"""
<h1 class="page-title">Support Illiyun</h1>
<p>Illiyun is free, without ads and without paid features, and will stay that
way. Donations keep it running and improving: servers, sign-in emails, app
store publication, work on new features.</p>
<p>Online donations will open on this page soon. Until then, to offer your
help, write to {mail}.</p>
<p class="note">Telling others about the app, or reporting a mistake in the
text, is valuable help too.</p>
"""
    return "ادعم التطبيق", f"""
<h1 class="page-title">ادعم عِلِّيُّون</h1>
<p>عِلِّيُّون مجاني بلا إعلانات ولا ميزات مدفوعة، وسيبقى كذلك. وتعين التبرعات على
تشغيله وتحسينه: الخوادم، ورسائل الدخول، والنشر في متاجر التطبيقات، والعمل على
ميزات جديدة.</p>
<p>سيُفتح باب التبرع عبر الإنترنت قريبًا في هذه الصفحة. وإلى ذلك الحين، إن أردت
المساعدة فراسلنا على {mail}.</p>
<p class="note">والتعريف بالتطبيق لمن حولك، أو التنبيه على خطأ في النص، عونٌ
ثمين كذلك.</p>
"""


# ── Gabarit ──────────────────────────────────────────────────────────────
def verse_html() -> str:
    parts = []
    for w in VERSE_WORDS:
        if w.startswith("#"):
            parts.append(f'<span class="w mark">{w[1:]}</span>')
        else:
            parts.append(f'<span class="w">{w}</span>')
    return " ".join(parts)


def page(lang: str, slug: str, title: str, body: str, hero: str = "") -> str:
    t = T[lang]
    rtl = ' dir="rtl"' if lang == "ar" else ""
    langs = "\n".join(
        f'<li><a href="../{l}/{slug}" lang="{l}"'
        + (' aria-current="true"' if l == lang else "")
        + f">{LANG_NAMES[l]}</a></li>"
        for l in LANGS
    )
    full_title = t["home_title"] if slug == "index.html" else f"{title} — Illiyun"
    return f"""<!doctype html>
<html lang="{lang}"{rtl}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{t['home_desc']}">
<meta name="theme-color" content="#0b5d4b">
<link rel="icon" href="../assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="top">
<div class="wrap">
<a class="brand" href="index.html"><img src="../assets/favicon.png" alt="" width="28" height="28">{'عِلِّيُّون' if lang == 'ar' else 'Illiyun'}</a>
<ul class="langs">
{langs}
</ul>
</div>
</header>
{hero}
<main>
<div class="wrap">
{body}
</div>
</main>
<footer>
<div class="wrap">
<nav aria-label="{t['nav_contact']}">
<ul>
<li><a href="privacy.html">{t['nav_privacy']}</a></li>
<li><a href="delete-account.html">{t['nav_delete']}</a></li>
<li><a href="donate.html">{t['nav_donate']}</a></li>
<li><a href="mailto:{CONTACT_EMAIL}">{t['nav_contact']}</a></li>
</ul>
</nav>
<p class="credits">{t['credits']}</p>
</div>
</footer>
{'<script src="../assets/flow.js" defer></script>' if hero else ''}
</body>
</html>
"""


def home(lang: str) -> str:
    h = HOME[lang]
    t = T[lang]
    links = [
        f'<a href="{url}" style="color:inherit">{label}</a>'
        for url, label in ((APP_STORE_URL, h["appstore"]), (PLAY_URL, h["play"]))
        if url
    ]
    cta = (
        f'<p class="status">{" · ".join(links)}</p>'
        if links
        else f'<p class="status">{h["status"]}</p>'
    )
    hero = f"""<section class="hero">
<div class="wrap">
<img class="hero-logo" src="../assets/logo.png" alt="" width="180" height="180">
<p class="verse" lang="ar">{verse_html()}</p>
<p class="verse-ref">{t['verse_ref']}</p>
<h1>{h['h1']}</h1>
<p class="lead">{h['lead']}</p>
{cta}
</div>
</section>"""
    return page(lang, "index.html", h["h1"], h["body"], hero)


def root_index() -> str:
    links = " ".join(
        f'<a href="{l}/" lang="{l}">{LANG_NAMES[l]}</a>' for l in LANGS
    )
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Illiyun — عِلِّيُّون</title>
<meta http-equiv="refresh" content="2; url=fr/">
<script>
// Langue du navigateur : arabe, anglais, sinon français.
(function () {{
  var l = (navigator.language || "fr").slice(0, 2);
  location.replace(l === "ar" ? "ar/" : l === "en" ? "en/" : "fr/");
}})();
</script>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<main><div class="wrap"><p>{links}</p></div></main>
</body>
</html>
"""


def captcha_page() -> str:
    """Page du CAPTCHA, ouverte par l'app (WebView) pendant la connexion.

    Turnstile n'accepte que les pages du domaine déclaré (illiyun.app) : la
    page est donc servie par ce site. Elle renvoie le jeton à l'app par
    ReactNativeWebView.postMessage ; l'app l'envoie à Supabase avec la
    demande de code. Paramètres : ?lang=fr|ar|en|es|it|nl|de&theme=light|dark.
    Aucun cookie, aucune mesure ; rien n'est gardé.
    """
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Illiyun</title>
<style>
html, body {{ margin: 0; padding: 0; background: transparent; }}
body {{ display: flex; justify-content: center; align-items: center; min-height: 72px; }}
#w {{ width: 100%; max-width: 360px; }}
</style>
<script>
(function () {{
  var q = new URLSearchParams(location.search);
  var LANGS = ["ar", "fr", "en", "es", "it", "nl", "de"];
  var lang = LANGS.indexOf(q.get("lang")) >= 0 ? q.get("lang") : "auto";
  var theme = q.get("theme") === "dark" ? "dark" : q.get("theme") === "light" ? "light" : "auto";
  function send(m) {{
    if (window.ReactNativeWebView) window.ReactNativeWebView.postMessage(JSON.stringify(m));
  }}
  window.onTurnstile = function () {{
    turnstile.render("#w", {{
      sitekey: "{TURNSTILE_SITE_KEY}",
      language: lang,
      theme: theme,
      size: "flexible",
      callback: function (t) {{ send({{ type: "token", token: t }}); }},
      "expired-callback": function () {{ send({{ type: "expired" }}); }},
      "error-callback": function (code) {{ send({{ type: "error", code: String(code) }}); }},
    }});
    send({{ type: "ready" }});
  }};
}})();
</script>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?onload=onTurnstile&render=explicit" async defer></script>
</head>
<body><div id="w"></div></body>
</html>
"""


def main() -> None:
    for lang in LANGS:
        out = ROOT / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(home(lang), encoding="utf-8")
        for slug, fn in (
            ("privacy.html", privacy),
            ("delete-account.html", delete_account),
            ("donate.html", donate),
        ):
            title, body = fn(lang)
            (out / slug).write_text(page(lang, slug, title, body), encoding="utf-8")
    (ROOT / "index.html").write_text(root_index(), encoding="utf-8")
    (ROOT / "captcha.html").write_text(captcha_page(), encoding="utf-8")
    print("Site généré :", ", ".join(LANGS))


if __name__ == "__main__":
    main()
