"""Génère le site vitrine d'Illiyun (pages statiques, 5 langues : celles de l'app).

    python build.py

Écrit fr/, ar/, en/, es/, it/ (index, privacy, delete-account, donate) et la page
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
    "es": "Noure ZENATI, editor de la aplicación Illiyun (Rabat, Marruecos)",
    "it": "Noure ZENATI, editore dell'app Illiyun (Rabat, Marocco)",
}
# Numéro de déclaration CNDP : None tant qu'il n'existe pas.
CNDP_DECLARATION = None
UPDATED = {
    "fr": "20 décembre 2026",
    "en": "20 December 2026",
    "ar": "20 ديسمبر 2026",
    "es": "20 de diciembre de 2026",
    "it": "20 dicembre 2026",
}

# Mêmes langues que l'app (Nour, 2026-12-12) : arabe, français, anglais,
# espagnol, italien.
LANGS = ["fr", "ar", "en", "es", "it"]
LANG_NAMES = {
    "fr": "Français",
    "ar": "العربية",
    "en": "English",
    "es": "Español",
    "it": "Italiano",
}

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

T["es"] = {
    "nav_privacy": "Privacidad",
    "nav_delete": "Eliminar una cuenta",
    "nav_donate": "Apoyar",
    "nav_contact": "Contacto",
    "credits": (
        "Texto del Corán y fuentes: Complejo del Rey Fahd (KFGQPC), Quran "
        "Foundation. Tafsires y traducciones: QuranEnc, Quran.com, QUL. "
        "Diccionarios: al-Mufradāt (OpenITI), Lane's Lexicon. "
        "Recitaciones: EveryAyah, MP3Quran."
    ),
    "verse_ref": "Sura al-Muṭaffifīn, aleyas 18 y 19",
    "home_title": "Illiyun, el Corán para leer y comprender",
    "home_desc": (
        "Aplicación gratuita y sin publicidad para leer, escuchar, comprender "
        "y memorizar el Corán, en Hafs o en Warsh."
    ),
}
T["it"] = {
    "nav_privacy": "Privacy",
    "nav_delete": "Elimina un account",
    "nav_donate": "Sostieni",
    "nav_contact": "Contatti",
    "credits": (
        "Testo del Corano e caratteri: Complesso di Re Fahd (KFGQPC), Quran "
        "Foundation. Tafsir e traduzioni: QuranEnc, Quran.com, QUL. "
        "Dizionari: al-Mufradāt (OpenITI), Lane's Lexicon. "
        "Recitazioni: EveryAyah, MP3Quran."
    ),
    "verse_ref": "Sura al-Muṭaffifīn, versetti 18 e 19",
    "home_title": "Illiyun, il Corano da leggere e comprendere",
    "home_desc": (
        "App gratuita e senza pubblicità per leggere, ascoltare, comprendere "
        "e memorizzare il Corano, in Hafs o in Warsh."
    ),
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

HOME["es"] = {
    "h1": "Illiyun",
    "lead": (
        "Leer el Corán página a página, tal como está impreso, y luego "
        "comprender cada aleya y cada palabra."
    ),
    "status": "Pronto en la App Store y Google Play.",
    "play": "Descargar en Google Play",
    "appstore": "Descargar en la App Store",
    "body": f"""
<h2>Leer</h2>
<p>El mushaf de Medina en Hafs y el mushaf Warsh con la grafía magrebí, con la
maquetación exacta de cada página. Toca una palabra para abrir su definición;
una pulsación larga abre la aleya, su tafsir y su traducción.</p>
<p>Para descansar la vista: zoom con dos dedos, apariencia clara u oscura,
varios temas, colores del tajwīd y un modo para daltónicos. Las palabras que
has memorizado pueden mostrarse en color en la página.</p>

<h2>Escuchar</h2>
<p>Grandes recitadores en Hafs y en Warsh, entre ellos Omar Al-Qazabri, aleya
por aleya o de forma continua, con el texto siguiendo la voz palabra por
palabra. Repetición de un pasaje para aprender, velocidad ajustable,
temporizador y descarga para escuchar sin conexión.</p>

<h2>Comprender</h2>
<p>Para cada aleya, tafsires y traducciones en árabe, francés, inglés, español
e italiano. Cada palabra lleva a su traducción palabra por palabra, a su raíz
y al Léxico Illiyun, con las demás palabras de la misma raíz.</p>

<h2>Memorizar</h2>
<p>Marca cada palabra como sabida o difícil, oculta el texto para ponerte a
prueba, recita de memoria y sigue tu progreso sura por sura. Tus dificultades
se reúnen en un solo lugar para volver a ellas.</p>

<h2>El cielo y la recitación mundial</h2>
<p>La pantalla de inicio se abre sobre un cielo animado que sigue los horarios
de oración de tu ciudad, con la próxima oración siempre a la vista. En
pantalla completa, únete a la recitación mundial: la misma aleya, en el mismo
momento, para todos los lectores de Illiyun, con botones de tasbīḥ para tu
dhikr.</p>

<h2>Buscar y no perder el hilo</h2>
<p>Busca un pasaje, una aleya o una palabra, incluso escrita sin vocales.
Retoma la lectura donde la dejaste, marcadores de colores, notas personales en
las aleyas, palabra del día y comparte una aleya como imagen. No hace falta
ninguna cuenta.</p>

{STAR}

<h2>Gratis y sin publicidad</h2>
<p>Illiyun no tiene publicidad, ni funciones de pago, ni medición de audiencia.
Si quieres contribuir a sus gastos, la página <a href="donate.html">Apoyar</a>
explica cómo.</p>
""",
}
HOME["it"] = {
    "h1": "Illiyun",
    "lead": (
        "Leggere il Corano pagina per pagina, così com'è stampato, e poi "
        "comprendere ogni versetto e ogni parola."
    ),
    "status": "Presto su App Store e Google Play.",
    "play": "Scarica su Google Play",
    "appstore": "Scarica su App Store",
    "body": f"""
<h2>Leggere</h2>
<p>Il mushaf di Medina in Hafs e il mushaf Warsh in grafia magrebina, con
l'impaginazione esatta di ogni pagina. Tocca una parola per aprirne la
definizione; una pressione prolungata apre il versetto, il suo tafsir e la
sua traduzione.</p>
<p>Per il riposo degli occhi: zoom con due dita, aspetto chiaro o scuro, vari
temi, colori del tajwīd e una modalità per daltonici. Le parole che hai
memorizzato possono essere mostrate a colori sulla pagina.</p>

<h2>Ascoltare</h2>
<p>Grandi recitatori in Hafs e in Warsh, tra cui Omar Al-Qazabri, versetto per
versetto o di seguito, con il testo che segue la voce parola per parola.
Ripetizione di un passo per impararlo, velocità regolabile, timer di
spegnimento e download per ascoltare offline.</p>

<h2>Comprendere</h2>
<p>Per ogni versetto, tafsir e traduzioni in arabo, francese, inglese,
spagnolo e italiano. Ogni parola porta alla sua traduzione parola per parola,
alla sua radice e al Lessico Illiyun, con le altre parole della stessa
radice.</p>

<h2>Memorizzare</h2>
<p>Segna ogni parola come saputa o difficile, nascondi il testo per metterti
alla prova, recita a memoria e segui i tuoi progressi sura per sura. Le tue
difficoltà sono raccolte in un unico posto per tornarci.</p>

<h2>Il cielo e la recitazione mondiale</h2>
<p>La schermata iniziale si apre su un cielo animato che segue gli orari di
preghiera della tua città, con la prossima preghiera sempre in vista. A
schermo intero, unisciti alla recitazione mondiale: lo stesso versetto, nello
stesso momento, per tutti i lettori di Illiyun, con pulsanti di tasbīḥ per il
tuo dhikr.</p>

<h2>Cercare e non perdere il filo</h2>
<p>Cerca un passo, un versetto o una parola, anche scritta senza vocali.
Riprendi la lettura dove l'avevi lasciata, segnalibri colorati, note personali
sui versetti, parola del giorno e condividi un versetto come immagine. Nessun
account necessario.</p>

{STAR}

<h2>Gratuito, senza pubblicità</h2>
<p>Illiyun non ha pubblicità, né funzioni a pagamento, né misurazione del
pubblico. Se desideri contribuire alle sue spese, la pagina
<a href="donate.html">Sostieni</a> spiega come.</p>
""",
}


# ── Confidentialité ──────────────────────────────────────────────────────
def privacy(lang: str) -> tuple[str, str]:
    e = CONTACT_EMAIL
    mail = f'<a href="mailto:{e}">{e}</a>'
    cndp = CNDP_DECLARATION
    if lang == "fr":
        cndp_line = (
            f"<p>Autorisation de la CNDP n° {cndp}.</p>" if cndp else "<p>Ce traitement a fait l'objet d'une demande d'autorisation auprès de la CNDP (Commission nationale de contrôle de la protection des données à caractère personnel), en cours d'instruction.</p>"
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
e-mail, ni texte saisi, ni capture d'écran. Gardé 30 jours. Vous pouvez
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

<h2>Consentement et transferts à l'étranger</h2>
<p>Les notes et la progression de mémorisation touchent à la pratique
religieuse : ce sont des données sensibles au sens de la loi 09-08. Elles ne
sont envoyées qu'avec un compte, et la création du compte demande de cocher
une case de consentement exprès, sous une mention d'information. Les données
des comptes sont hébergées dans l'Union européenne (Supabase, Francfort ; codes
de connexion envoyés par Resend depuis Dublin ; plantages chez Sentry,
Francfort). Ces prestataires sont établis aux États-Unis ou à Singapour et
peuvent traiter des données hors de l'Union européenne, dans le cadre de
contrats de sous-traitance qui reprennent les clauses contractuelles types de
la Commission européenne. Un compte supprimé est effacé 30 jours après la
demande (délai pendant lequel la suppression peut être annulée).</p>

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
            f"<p>CNDP (Morocco) authorization no. {cndp}.</p>" if cndp else "<p>This processing has been submitted to the CNDP (Morocco's data protection authority) for authorization; the request is under review.</p>"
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
Kept for 30 days. You can turn it off: Settings → About → “Send crash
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

<h2>Consent and transfers abroad</h2>
<p>Notes and memorization progress relate to religious practice: they are
sensitive data under Moroccan law 09-08. They are only sent with an account,
and creating an account requires ticking an express consent box, shown under a
privacy notice. Account data is hosted in the European Union (Supabase,
Frankfurt; sign-in codes sent by Resend from Dublin; crash reports at Sentry,
Frankfurt). These providers are established in the United States or Singapore
and may process data outside the European Union, under processing agreements
that include the European Commission's standard contractual clauses. A deleted
account is erased 30 days after the request (the deletion can be cancelled
during that time).</p>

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
        else "<p>قُدّم طلب ترخيص هذه المعالجة إلى اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع الشخصي، وهو قيد الدراسة.</p>"
    )
    if lang == "es":
        cndp_line = (
            f"<p>Autorización de la CNDP (Marruecos) n.º {cndp}.</p>" if cndp else "<p>Este tratamiento se ha presentado a la CNDP (autoridad marroquí de protección de datos) para su autorización; la solicitud está en estudio.</p>"
        )
        return "Política de privacidad", f"""
<h1 class="page-title">Política de privacidad</h1>
<p class="updated">Actualización: {UPDATED['es']}</p>

<h2>En resumen</h2>
<p>Illiyun funciona sin cuenta. Sin cuenta, tus ajustes, tus marcadores y tus
últimas páginas se quedan en tu teléfono. No hay publicidad, ni medición de
audiencia, ni venta de datos. En la versión actual de la app, las cuentas aún
no están abiertas y no se envía ninguna estadística de uso.</p>

<h2>Sin cuenta</h2>
<ul>
<li><strong>En tu teléfono:</strong> ajustes, marcadores, notas, última página
leída, seguimiento de la memorización (aleyas marcadas, fechas de repaso).
Estos datos no salen del dispositivo y desaparecen al desinstalar la app.</li>
<li><strong>Descargas:</strong> la app descarga archivos (páginas del mushaf
Warsh, tafsires, diccionario, fuentes del mushaf, recitaciones) desde GitHub,
Quran Foundation y EveryAyah. Como con cualquier página web, estos servicios ven
la dirección IP de tu teléfono. No se envía ningún identificador.</li>
<li><strong>Búsqueda:</strong> la búsqueda en el Corán se hace en el teléfono;
el texto buscado no se envía a ninguna parte.</li>
<li><strong>Lectores en este momento:</strong> para mostrar cuántas personas
leen Illiyun, y cuántas están en la misma página, la app envía cada minuto,
mientras está abierta, un identificador aleatorio generado en cada inicio (sin
relación contigo ni con una cuenta), la riwaya y la página leída. Estos datos
se alojan en Supabase (Unión Europea) y se borran unos minutos después de
cerrar la app; no se guarda ningún historial. Este envío forma parte del
funcionamiento de la app; el número mostrado puede ocultarse en las opciones
del cielo y de Leer.</li>
<li><strong>Estadísticas anónimas</strong> (aún no activas en la versión actual
de la app): para saber cómo se usa la app y mejorarla, envía como máximo una
vez por hora unos contadores: páginas leídas, tiempo de lectura y de escucha,
suras y recitadores, búsquedas (su número, nunca el texto buscado), funciones
usadas, errores y, una vez al día, el tema, la apariencia, el idioma, la
versión de la app y el sistema (iOS o Android). Con ellos va un identificador
de dispositivo aleatorio, sin relación contigo ni con una cuenta, que solo
sirve para contar los dispositivos activos y los que vuelven. Nada sobre tus
marcadores, tus palabras memorizadas o tu cuenta. Alojado en Supabase (Unión
Europea); los días de actividad del identificador se borran a los 60 días y el
identificador a los 120 días sin uso; solo se guardan totales diarios. Puedes
desactivarlo: Ajustes → Acerca de → «Estadísticas anónimas».</li>
<li><strong>Protección contra abusos:</strong> para impedir que un programa
envíe en bucle «lectores» o estadísticas falsos, el servidor cuenta los envíos
por dirección IP. La dirección nunca se guarda: solo se conserva una huella
cifrada e irreversible (con una clave secreta), durante 2 horas como máximo, y
luego se borra.</li>
<li><strong>Informes de fallos:</strong> si la app falla o encuentra un error,
se envía un informe anónimo a Sentry (alojado en la Unión Europea, Fráncfort):
el error, el modelo y la versión del teléfono, la versión de la app, la riwaya
y el idioma elegidos. No contiene cuenta, correo, texto escrito ni captura de
pantalla. Se guarda 30 días. Puedes desactivarlo: Ajustes → Acerca
de → «Enviar informes de fallos».</li>
<li><strong>Recitar de memoria</strong> (pestaña Memorizar, si la función está
disponible): la voz la procesa el servicio de reconocimiento de voz de tu
teléfono (Google en Android). Illiyun no graba el audio.</li>
<li><strong>Ciudad del cielo y horarios de oración:</strong> el cielo de la
pantalla de inicio sigue el sol de tu ciudad, y los horarios de oración se
calculan para ella, en el teléfono. Por defecto se deduce de la zona horaria
del teléfono, sin pedir nada. También puedes elegir tu ciudad en una lista o
pulsar «Localizarme»: entonces se lee una vez la posición aproximada del
teléfono para encontrar la ciudad más cercana. Solo se guarda la ciudad, en el
teléfono; la posición no se envía a ninguna parte.</li>
</ul>

<h2>Con una cuenta (opcional)</h2>
<p>Las cuentas aún no están abiertas en la versión actual de la app; lo
siguiente se aplicará cuando lo estén.</p>
<p>La cuenta sirve para recuperar tus ajustes y tus marcadores en otro
teléfono. Conserva:</p>
<ul>
<li>tu dirección de correo, que sirve para conectarte con un código de un solo
uso (sin contraseña);</li>
<li>el nombre que elegiste para el saludo de la pantalla de inicio, si
escribiste uno (opcional);</li>
<li>tus ajustes, tus marcadores, tus últimas páginas leídas, tu seguimiento de
la memorización (estado de las aleyas, fechas de repaso de las páginas) y tus
notas personales sobre las aleyas, con su fecha de modificación.</li>
</ul>
<p>Palabras difíciles: cada noche se suman las marcas de memorización de las
cuentas (palabras marcadas como sabidas o difíciles) para detectar las
palabras que a muchos les cuesta retener. Solo se guarda el resultado: para
cada palabra, el número de cuentas y la proporción de marcas «difícil». Una
palabra solo aparece si al menos 10 cuentas la han marcado; es imposible
encontrar en él las marcas de una persona. Este resultado podrá mostrarse a
todos los usuarios de la app. Las marcas de los teléfonos sin cuenta nunca se
envían.</p>
<p>Estos datos se alojan en Supabase, en la Unión Europea (Fráncfort,
Alemania). Los códigos de conexión los envía un servicio de envío de correos.
Antes de enviar el código se muestra una verificación antirrobots de
Cloudflare (Turnstile): ve la dirección IP e información técnica del teléfono
durante la verificación, sin cookies publicitarias ni seguimiento. Los datos se
conservan mientras existe la cuenta y se borran al eliminarla.</p>

<h2>Consentimiento y transferencias al extranjero</h2>
<p>Las notas y el progreso de memorización tienen que ver con la práctica
religiosa: son datos sensibles según la ley marroquí 09-08. Solo se envían con
una cuenta, y crear la cuenta exige marcar una casilla de consentimiento
expreso, bajo un aviso de información. Los datos de las cuentas se alojan en
la Unión Europea (Supabase, Fráncfort; códigos de conexión enviados por Resend
desde Dublín; errores en Sentry, Fráncfort). Estos proveedores están
establecidos en Estados Unidos o Singapur y pueden tratar datos fuera de la
Unión Europea, con contratos de encargo que incluyen las cláusulas
contractuales tipo de la Comisión Europea. Una cuenta eliminada se borra 30
días después de la solicitud (plazo durante el que se puede cancelar).</p>

<h2>Tus derechos</h2>
<p>Puedes acceder a tus datos, corregirlos o pedir que se borren (ley marroquí
09-08 y normas equivalentes). Para eliminar tu cuenta, consulta
<a href="delete-account.html">Eliminar una cuenta</a>. Para cualquier otra
solicitud: {mail}.</p>

<h2>Responsable</h2>
<p>El responsable del tratamiento es {CONTROLLER['es']}. Contacto: {mail}.</p>
{cndp_line}

<h2>Este sitio</h2>
<p>Este sitio no instala cookies ni mide su audiencia. Está alojado en GitHub
Pages, que recibe la dirección IP de los visitantes para servir las
páginas.</p>

<h2>Cambios</h2>
<p>Cualquier cambio de esta política se publicará en esta página, con su
fecha.</p>
"""
    if lang == "it":
        cndp_line = (
            f"<p>Autorizzazione della CNDP (Marocco) n. {cndp}.</p>" if cndp else "<p>Questo trattamento è stato sottoposto alla CNDP (autorità marocchina per la protezione dei dati) per l'autorizzazione; la richiesta è in esame.</p>"
        )
        return "Informativa sulla privacy", f"""
<h1 class="page-title">Informativa sulla privacy</h1>
<p class="updated">Aggiornamento: {UPDATED['it']}</p>

<h2>In breve</h2>
<p>Illiyun funziona senza account. Senza account, le tue impostazioni, i tuoi
segnalibri e le tue ultime pagine restano sul telefono. Non c'è pubblicità, né
misurazione del pubblico, né vendita di dati. Nella versione attuale dell'app
gli account non sono ancora aperti e non viene inviata alcuna statistica
d'uso.</p>

<h2>Senza account</h2>
<ul>
<li><strong>Sul tuo telefono:</strong> impostazioni, segnalibri, note, ultima
pagina letta, monitoraggio della memorizzazione (versetti segnati, date di
ripasso). Questi dati non lasciano il dispositivo e scompaiono quando
disinstalli l'app.</li>
<li><strong>Download:</strong> l'app scarica file (pagine del mushaf Warsh,
tafsir, dizionario, caratteri del mushaf, recitazioni) da GitHub, Quran
Foundation ed EveryAyah. Come per qualsiasi pagina web, questi servizi vedono
l'indirizzo IP del tuo telefono. Non viene inviato alcun identificativo.</li>
<li><strong>Ricerca:</strong> la ricerca nel Corano avviene sul telefono; il
testo cercato non viene inviato da nessuna parte.</li>
<li><strong>Lettori in questo momento:</strong> per mostrare quante persone
leggono Illiyun, e quante sono sulla stessa pagina, l'app invia ogni minuto,
finché è aperta, un identificativo casuale generato a ogni avvio (senza legame
con te né con un account), la riwaya e la pagina letta. Questi dati sono
ospitati da Supabase (Unione Europea) e cancellati pochi minuti dopo la
chiusura dell'app; non viene conservata alcuna cronologia. Questo invio fa
parte del funzionamento dell'app; il numero mostrato può essere nascosto nelle
opzioni del cielo e di Leggi.</li>
<li><strong>Statistiche anonime</strong> (non ancora attive nella versione
attuale dell'app): per sapere come viene usata l'app e migliorarla, invia al
massimo una volta all'ora dei contatori: pagine lette, tempo di lettura e di
ascolto, sure e recitatori, ricerche (il loro numero, mai il testo cercato),
funzioni usate, errori e, una volta al giorno, il tema, l'aspetto, la lingua,
la versione dell'app e il sistema (iOS o Android). Insieme a essi parte un
identificativo del dispositivo casuale, senza legame con te né con un account,
che serve solo a contare i dispositivi attivi e quelli che tornano. Nulla sui
tuoi segnalibri, sulle parole memorizzate o sul tuo account. Ospitato da
Supabase (Unione Europea); i giorni di attività dell'identificativo sono
cancellati dopo 60 giorni, l'identificativo dopo 120 giorni di inattività;
vengono conservati solo totali giornalieri. Puoi disattivarlo: Impostazioni →
Informazioni → «Statistiche anonime».</li>
<li><strong>Protezione dagli abusi:</strong> per impedire a un programma di
inviare a ripetizione falsi «lettori» o false statistiche, il server conta gli
invii per indirizzo IP. L'indirizzo non viene mai registrato: si conserva solo
un'impronta cifrata e non reversibile (con una chiave segreta), per al massimo
2 ore, poi viene cancellata.</li>
<li><strong>Segnalazioni di arresto anomalo:</strong> se l'app si blocca o
incontra un errore, viene inviata una segnalazione anonima a Sentry (ospitato
nell'Unione Europea, Francoforte): l'errore, il modello e la versione del
telefono, la versione dell'app, la riwaya e la lingua scelte. Non contiene
account, e-mail, testo digitato né screenshot. Conservata 30 giorni.
Puoi disattivarla: Impostazioni → Informazioni → «Invia segnalazioni di
arresto anomalo».</li>
<li><strong>Recita a memoria</strong> (scheda Memorizza, se la funzione è
disponibile): la voce è elaborata dal servizio di riconoscimento vocale del
telefono (Google su Android). Illiyun non registra l'audio.</li>
<li><strong>Città del cielo e orari di preghiera:</strong> il cielo della
schermata iniziale segue il sole della tua città, e gli orari di preghiera sono
calcolati per essa, sul telefono. Per impostazione predefinita è dedotta dal
fuso orario del telefono, senza chiedere nulla. Puoi anche scegliere la tua
città da un elenco o toccare «Trova la mia posizione»: la posizione
approssimativa del telefono viene letta una volta per trovare la città più
vicina. Si conserva solo la città, sul telefono; la posizione non viene inviata
da nessuna parte.</li>
</ul>

<h2>Con un account (facoltativo)</h2>
<p>Gli account non sono ancora aperti nella versione attuale dell'app; quanto
segue si applicherà alla loro apertura.</p>
<p>L'account serve a ritrovare le tue impostazioni e i tuoi segnalibri su un
altro telefono. Conserva:</p>
<ul>
<li>il tuo indirizzo e-mail, che serve ad accedere con un codice monouso
(senza password);</li>
<li>il nome che hai scelto per il saluto della schermata iniziale, se ne hai
inserito uno (facoltativo);</li>
<li>le tue impostazioni, i segnalibri, le ultime pagine lette, il monitoraggio
della memorizzazione (stato dei versetti, date di ripasso delle pagine) e le
tue note personali sui versetti, con la data di modifica.</li>
</ul>
<p>Parole difficili: ogni notte i segni di memorizzazione degli account (parole
segnate come sapute o difficili) vengono sommati per individuare le parole che
molti faticano a ricordare. Si conserva solo il risultato: per ogni parola, il
numero di account e la quota di segni «difficile». Una parola compare solo se
almeno 10 account l'hanno segnata; è impossibile ritrovarvi i segni di una
persona. Questo risultato potrà essere mostrato a tutti gli utenti dell'app. I
segni dei telefoni senza account non vengono mai inviati.</p>
<p>Questi dati sono ospitati da Supabase nell'Unione Europea (Francoforte,
Germania). I codici di accesso sono inviati da un servizio di invio e-mail.
Prima dell'invio del codice compare una verifica anti-robot di Cloudflare
(Turnstile): vede l'indirizzo IP e informazioni tecniche del telefono durante
la verifica, senza cookie pubblicitari né tracciamento. I dati sono conservati
finché l'account esiste e cancellati alla sua eliminazione.</p>

<h2>Consenso e trasferimenti all'estero</h2>
<p>Le note e i progressi di memorizzazione riguardano la pratica religiosa:
sono dati sensibili ai sensi della legge marocchina 09-08. Vengono inviati
solo con un account, e la creazione dell'account richiede di spuntare una
casella di consenso esplicito, sotto un'informativa. I dati degli account sono
ospitati nell'Unione europea (Supabase, Francoforte; codici di accesso inviati
da Resend da Dublino; errori su Sentry, Francoforte). Questi fornitori hanno
sede negli Stati Uniti o a Singapore e possono trattare dati fuori
dall'Unione europea, con contratti di trattamento che includono le clausole
contrattuali tipo della Commissione europea. Un account eliminato viene
cancellato 30 giorni dopo la richiesta (periodo in cui la cancellazione può
essere annullata).</p>

<h2>I tuoi diritti</h2>
<p>Puoi accedere ai tuoi dati, correggerli o chiederne la cancellazione (legge
marocchina 09-08 e norme equivalenti). Per eliminare il tuo account, vedi
<a href="delete-account.html">Elimina un account</a>. Per qualsiasi altra
richiesta: {mail}.</p>

<h2>Titolare</h2>
<p>Il titolare del trattamento è {CONTROLLER['it']}. Contatto: {mail}.</p>
{cndp_line}

<h2>Questo sito</h2>
<p>Questo sito non installa cookie e non misura il suo pubblico. È ospitato da
GitHub Pages, che riceve l'indirizzo IP dei visitatori per servire le
pagine.</p>

<h2>Modifiche</h2>
<p>Qualsiasi modifica di questa informativa sarà pubblicata su questa pagina,
con la sua data.</p>
"""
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
على حساب ولا بريد إلكتروني ولا نص مكتوب ولا لقطة شاشة. ويُحفظ 30 يومًا.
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

<h2>الموافقة ونقل البيانات إلى الخارج</h2>
<p>تتعلق الملاحظات وتقدّم الحفظ بالممارسة الدينية، فهي معطيات حساسة بمفهوم
القانون المغربي 09-08. لا تُرسَل إلا مع حساب، ويتطلب إنشاء الحساب وضع علامة
في خانة موافقة صريحة تحت إشعار إعلامي. تُستضاف بيانات الحسابات داخل الاتحاد
الأوروبي (Supabase في فرانكفورت، ورموز الدخول ترسلها Resend من دبلن، وتقارير
الأعطال لدى Sentry في فرانكفورت). وهذه الجهات مؤسسة في الولايات المتحدة أو
سنغافورة وقد تعالج بيانات خارج الاتحاد الأوروبي، في إطار عقود معالجة تتضمن
البنود التعاقدية النموذجية للمفوضية الأوروبية. ويُمحى الحساب المحذوف بعد 30
يومًا من الطلب، ويمكن إلغاء الحذف خلال هذه المدة.</p>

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
    if lang == "es":
        subject = "Eliminación de cuenta Illiyun"
        mail = f'<a href="mailto:{e}?subject={subject.replace(" ", "%20")}">{e}</a>'
        return "Eliminar una cuenta", f"""
<h1 class="page-title">Eliminar tu cuenta de Illiyun</h1>
<p class="updated">Actualización: {UPDATED['es']}</p>

<p>La cuenta de Illiyun es opcional. Eliminarla borra definitivamente de
nuestros servidores: tu dirección de correo, tu nombre (si lo escribiste), tus
ajustes sincronizados, tus marcadores, tus últimas páginas leídas, tu
seguimiento de la memorización y tus notas. No se conserva nada.</p>

<h2>Desde la aplicación</h2>
<ol>
<li>Abre <span class="path">Ajustes</span>.</li>
<li>En la sección <span class="path">Cuenta</span>, toca
<span class="path">Eliminar mi cuenta</span>.</li>
<li>Para confirmar, escribe la dirección de correo de tu cuenta y toca
<span class="path">Eliminar</span>.</li>
<li>La eliminación se programa para dentro de <strong>30 días</strong>: hasta
entonces no se borra nada y puedes cancelarla volviendo a conectarte
(<span class="path">Cancelar la eliminación</span>). Después, todo se borra
definitivamente.</li>
</ol>

<h2>Sin la aplicación</h2>
<p>Escribe a {mail} desde la dirección de correo de tu cuenta, con el asunto
«{subject}». Tu cuenta y sus datos se eliminan en un plazo de 30 días y
recibes una confirmación por correo.</p>

<h2>En tu teléfono</h2>
<p class="note">Los ajustes y marcadores guardados en el teléfono se quedan en
el dispositivo, incluso sin cuenta. Desaparecen al desinstalar la
aplicación.</p>
"""
    if lang == "it":
        subject = "Eliminazione account Illiyun"
        mail = f'<a href="mailto:{e}?subject={subject.replace(" ", "%20")}">{e}</a>'
        return "Elimina un account", f"""
<h1 class="page-title">Elimina il tuo account Illiyun</h1>
<p class="updated">Aggiornamento: {UPDATED['it']}</p>

<p>L'account Illiyun è facoltativo. Eliminarlo cancella definitivamente dai
nostri server: il tuo indirizzo e-mail, il tuo nome (se inserito), le
impostazioni sincronizzate, i segnalibri, le ultime pagine lette, il
monitoraggio della memorizzazione e le note. Non viene conservato nulla.</p>

<h2>Dall'app</h2>
<ol>
<li>Apri <span class="path">Impostazioni</span>.</li>
<li>Nella sezione <span class="path">Account</span>, tocca
<span class="path">Elimina il mio account</span>.</li>
<li>Per confermare, digita l'indirizzo e-mail del tuo account, poi tocca
<span class="path">Elimina</span>.</li>
<li>L'eliminazione è programmata tra <strong>30 giorni</strong>: fino ad
allora non viene cancellato nulla e puoi annullarla accedendo di nuovo
(<span class="path">Annulla l'eliminazione</span>). Dopo, tutto viene
cancellato definitivamente.</li>
</ol>

<h2>Senza l'app</h2>
<p>Scrivi a {mail} dall'indirizzo e-mail del tuo account, con oggetto
«{subject}». Il tuo account e i suoi dati vengono eliminati entro 30 giorni e
ricevi una conferma via e-mail.</p>

<h2>Sul tuo telefono</h2>
<p class="note">Le impostazioni e i segnalibri salvati sul telefono restano
sul dispositivo, anche senza account. Scompaiono quando disinstalli
l'app.</p>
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
    if lang == "es":
        return "Apoyar", f"""
<h1 class="page-title">Apoyar Illiyun</h1>
<p>Illiyun es gratuito, sin publicidad y sin funciones de pago, y seguirá
siéndolo. Las donaciones sirven para mantenerlo y mejorarlo: servidores, envío
de los correos de conexión, publicación en las tiendas de aplicaciones,
trabajo en nuevas funciones.</p>
<p>Las donaciones en línea se abrirán pronto en esta página. Mientras tanto,
para ofrecer tu ayuda, escribe a {mail}.</p>
<p class="note">Dar a conocer la aplicación a tu alrededor, o señalar un error
en el texto, también es una ayuda valiosa.</p>
"""
    if lang == "it":
        return "Sostieni", f"""
<h1 class="page-title">Sostieni Illiyun</h1>
<p>Illiyun è gratuito, senza pubblicità e senza funzioni a pagamento, e lo
resterà. Le donazioni servono a farlo funzionare e a migliorarlo: server,
invio delle e-mail di accesso, pubblicazione negli store, lavoro su nuove
funzioni.</p>
<p>Le donazioni online apriranno presto su questa pagina. Nel frattempo, per
offrire il tuo aiuto, scrivi a {mail}.</p>
<p class="note">Far conoscere l'app intorno a te, o segnalare un errore nel
testo, è anche un aiuto prezioso.</p>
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
// Langue du navigateur : une des langues du site, sinon français.
(function () {{
  var l = (navigator.language || "fr").slice(0, 2);
  var ok = {LANGS!r};
  location.replace((ok.indexOf(l) >= 0 ? l : "fr") + "/");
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
