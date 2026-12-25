"""Textes de l'accueil, dans les cinq langues du site.

TEXTES : la page. DEMOS : les démonstrations (mots de la Fātiḥa, sens des
racines, boutons). Après une modification : python build.py.
Les mots de l'interface reprennent ceux de l'app (src/i18n/locales).

Ne promettre ici que ce que contient la version publiée sur l'App Store, et
rien qui s'écarte de la page Confidentialité (elle fait partie du dossier CNDP).

« bouton_play » et « installer_texte_play » servent dès que PLAY_URL est
rempli dans build.py ; « Bientôt sur Google Play » disparaît alors.
"""

NB = "\u00a0"  # espace insécable
COLLE = "\u2060"  # après un trait d'union : le nom ne se coupe pas

PRIERES = {
    "fr": ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"],
    "en": ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"],
    "es": ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"],
    "it": ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"],
    "ar": ["الفجر", "الظهر", "العصر", "المغرب", "العشاء"],
}

TEXTES = {}

TEXTES["fr"] = {
    "titre": "Illiyun, le Coran de l'aube à la nuit",
    "h1": f"Le Coran, de{NB}l'aube à la{NB}nuit",
    "bouton": "Télécharger dans l'App Store",
    "mention": ["Gratuit, sans publicité.", f"Bientôt sur Google{NB}Play."],
    "propos": (
        "Une application pour lire, écouter, mémoriser et comprendre le Coran, "
        "en Hafs et en Warsh."
    ),
    "prochaine": "Prochaine prière",
    "mondial": "En ce moment dans la récitation mondiale",
    "sections": {
        "lire": (
            "Lire la page telle qu'elle est imprimée",
            f"Le mushaf de Médine en Hafs, le mushaf Warsh au pointage maghrébin{NB}: "
            "604 pages, chaque mot à sa place. Un toucher ouvre le sens du mot, un "
            "appui long ouvre le verset, son tafsir et sa traduction.",
        ),
        "ecouter": (
            "Écouter, et suivre chaque mot",
            f"De grands récitateurs en Hafs et en Warsh, dont Omar Al-{COLLE}Qazabri. Le "
            "texte s'allume avec la voix. Répétez un passage pour l'apprendre, "
            "réglez la vitesse, programmez l'arrêt, téléchargez pour écouter sans "
            "connexion.",
        ),
        "memoriser": (
            "Mémoriser, mot après mot",
            "La sourate se cache et vous la retrouvez de mémoire. Ce que vous savez "
            "passe au vert, et l'anneau se remplit jusqu'à l'or. Vous pouvez aussi "
            f"réciter à voix haute{NB}: le texte se dévoile à mesure que vous récitez.",
        ),
        "comprendre": (
            "Comprendre d'où vient un mot",
            "En arabe, trois lettres suffisent à fonder une famille. Illiyun relie "
            "chaque mot du Coran à sa racine et aux mots qui en sont nés, avec leur "
            "sens dans le Lexique, puis la traduction et les tafsirs du verset.",
        ),
        "ensemble": (
            "Réciter ensemble, au même instant",
            "Le ciel de l'accueil suit les heures de prière de votre ville. "
            f"Touchez-le{NB}: le Coran entier y passe en vingt-quatre heures, et tous "
            "les lecteurs du monde voient le même verset à la même seconde.",
        ),
    },
    "traduction": (
        f"«{NB}Mais non{NB}! Le livre des bons sera dans le ʿIlliyyin. Et qui te dira "
        f"ce qu'est le ʿIlliyyun{NB}?{NB}»"
    ),
    "reference": "Sourate al-Mutaffifin, versets 18 et 19",
    "promesse": "Sans publicité, sans compte, sans pistage",
    "promesse_texte": (
        "Vos signets, vos notes et vos progrès restent sur votre téléphone. "
        'Le détail est dans la page <a href="privacy.html">Confidentialité</a>.'
    ),
    "aussi": [
        "Couleurs du tajwid en Hafs, clair ou sombre, mode daltonien, zoom à deux doigts",
        "Recherche dans tout le Coran, par mot ou par racine, même sans connexion",
        "Versets semblables (mutashabihat), avec leurs différences en couleur",
        "Signets, notes personnelles, reprise là où vous vous êtes arrêté",
        "Mot du jour, et partage d'un verset en image",
        "Interface en français, arabe, anglais, espagnol et italien",
    ],
    "installer": "Installer Illiyun",
    "installer_texte": f"Gratuit, sur iPhone. Bientôt sur Google{NB}Play.",
    "bouton_play": "Disponible sur Google Play",
    "installer_texte_play": "Gratuit, sur iPhone et sur Android.",
    "qr": "À scanner avec l'iPhone",
    "aide": (
        f"Une question, une erreur dans le texte{NB}? Écrivez à {{mail}}. Pour participer "
        'aux frais de l\'application, voyez la page <a href="donate.html">Soutenir</a>.'
    ),
    "credits": "Minutage des mots : quran-align, Collin Fair (CC BY 4.0). Heures de prière : adhan-js (MIT).",
    "pause": "Arrêter les animations",
    "reprise": "Reprendre les animations",
}

TEXTES["en"] = {
    "titre": "Illiyun, the Quran from dawn to night",
    "h1": f"The Quran, from{NB}dawn to{NB}night",
    "bouton": "Download on the App Store",
    "mention": ["Free, no ads.", f"Coming soon to Google{NB}Play."],
    "propos": (
        "An app to read, listen to, memorize and understand the Quran, in Hafs "
        "and in Warsh."
    ),
    "prochaine": "Next prayer",
    "mondial": "Right now in the worldwide recitation",
    "sections": {
        "lire": (
            "Read the page as it is printed",
            "The Madinah mushaf in Hafs, the Warsh mushaf in Maghrebi script: 604 "
            "pages, every word in its place. One tap opens the meaning of a word; a "
            "long press opens the verse, its tafsir and its translation.",
        ),
        "ecouter": (
            "Listen, and follow every word",
            f"Great reciters in Hafs and in Warsh, including Omar Al-{COLLE}Qazabri. The "
            "text lights up with the voice. Repeat a passage to learn it, adjust "
            "the speed, set a sleep timer, download to listen offline.",
        ),
        "memoriser": (
            "Memorize, word after word",
            "The surah hides and you recall it from memory. What you know turns "
            "green, and the ring fills until it turns to gold. You can also recite "
            "aloud: the text appears as you recite.",
        ),
        "comprendre": (
            "Understand where a word comes from",
            "In Arabic, three letters are enough to found a family. Illiyun links "
            "each word of the Quran to its root and to the words born from it, with "
            "their meaning in the Lexicon, then the verse's translation and tafsirs.",
        ),
        "ensemble": (
            "Recite together, at the same moment",
            "The sky of the home screen follows the prayer times of your city. Touch "
            "it: the whole Quran passes through it in twenty-four hours, and every "
            "reader in the world sees the same verse at the same second.",
        ),
    },
    "traduction": (
        "“No! The record of the righteous is in ʿIlliyyin. And what will make you "
        "know what ʿIlliyyun is?”"
    ),
    "reference": "Surah al-Mutaffifin, verses 18 and 19",
    "promesse": "No ads, no account, no tracking",
    "promesse_texte": (
        "Your bookmarks, notes and progress stay on your phone. The details are on "
        'the <a href="privacy.html">Privacy</a> page.'
    ),
    "aussi": [
        "Tajweed colours in Hafs, light or dark, colour-blind mode, pinch to zoom",
        "Search the whole Quran, by word or by root, even offline",
        "Similar verses (mutashabihat), with their differences in colour",
        "Bookmarks, personal notes, and your reading right where you left it",
        "Word of the day, and any verse shared as an image",
        "Interface in English, Arabic, French, Spanish and Italian",
    ],
    "installer": "Install Illiyun",
    "installer_texte": f"Free, on iPhone. Coming soon to Google{NB}Play.",
    "bouton_play": "Get it on Google Play",
    "installer_texte_play": "Free, on iPhone and on Android.",
    "qr": "Scan with your iPhone",
    "aide": (
        "A question, a mistake in the text? Write to {mail}. To help with the app's "
        'costs, see the <a href="donate.html">Support</a> page.'
    ),
    "credits": "Word timings: quran-align, Collin Fair (CC BY 4.0). Prayer times: adhan-js (MIT).",
    "pause": "Stop animations",
    "reprise": "Resume animations",
}

TEXTES["ar"] = {
    "titre": "عِلِّيُّون، القرآن من الفجر إلى الليل",
    "h1": f"القرآن من{NB}الفجر إلى{NB}الليل",
    "bouton": "حمّله من App Store",
    "mention": ["مجاني وبلا إعلانات.", f"وقريبًا على Google{NB}Play."],
    "propos": (
        "تطبيق لقراءة القرآن والاستماع إليه وحفظه وفهمه، برواية حفص ورواية ورش."
    ),
    "prochaine": "الصلاة القادمة",
    "mondial": "الآن في التلاوة العالمية",
    "sections": {
        "lire": (
            "اقرأ الصفحة كما هي في المطبوع",
            "مصحف المدينة برواية حفص، ومصحف ورش بالضبط المغربي: 604 صفحات، وكل كلمة "
            "في موضعها. بلمسة يُفتح معنى الكلمة، وبضغطة مطوّلة تُفتح الآية وتفسيرها "
            "وترجمتها.",
        ),
        "ecouter": (
            "استمع وتابع كل كلمة",
            "كبار القرّاء برواية حفص وورش، ومنهم عمر القزابري، والنص يضيء مع الصوت. "
            "كرّر مقطعًا لتحفظه، واضبط السرعة، وحدّد وقت الإيقاف، ونزّل التلاوات "
            "لتستمع دون اتصال.",
        ),
        "memoriser": (
            "احفظ كلمةً بعد كلمة",
            "تختفي السورة فتستحضرها من حفظك. ما تحفظه يصير أخضر، والحلقة تمتلئ حتى "
            "تصير ذهبًا. ويمكنك أيضًا أن تتلو بصوتك، فينكشف النص مع تلاوتك.",
        ),
        "comprendre": (
            "افهم من أين جاءت الكلمة",
            "في العربية تكفي ثلاثة أحرف لتنشأ عائلة. يصل عِلِّيُّون كل كلمة في القرآن "
            "بجذرها وبما اشتُقّ منه، مع معانيها في المعجم، ثم تفاسير الآية وترجمتها.",
        ),
        "ensemble": (
            "التلاوة معًا في اللحظة نفسها",
            "سماء الصفحة الرئيسية تتبع أوقات الصلاة في مدينتك. المسها: يمرّ فيها "
            "القرآن كله في أربع وعشرين ساعة، ويرى القرّاء في العالم كله الآية نفسها في "
            "الثانية نفسها.",
        ),
    },
    "traduction": "",
    "reference": "سورة المطففين، الآيتان 18 و19",
    "promesse": "بلا إعلانات، بلا حساب، بلا تتبّع",
    "promesse_texte": (
        "تبقى علاماتك وملاحظاتك وتقدّمك على هاتفك. والتفاصيل في صفحة "
        '<a href="privacy.html">الخصوصية</a>.'
    ),
    "aussi": [
        "ألوان التجويد برواية حفص، ومظهر فاتح أو داكن، ووضع لعمى الألوان، وتكبير بإصبعين",
        "البحث في القرآن كله، بالكلمة أو بالجذر، ولو دون اتصال",
        "الآيات المتشابهات، مع إبراز الفروق بينها بالألوان",
        "علامات وملاحظات شخصية، واستئناف القراءة من حيث توقفت",
        "كلمة اليوم، ومشاركة الآية كصورة",
        "واجهة بالعربية والفرنسية والإنجليزية والإسبانية والإيطالية",
    ],
    "installer": "ثبّت عِلِّيُّون",
    "installer_texte": f"مجاني على iPhone، وقريبًا على Google{NB}Play.",
    "bouton_play": "متاح على Google Play",
    "installer_texte_play": "مجاني على iPhone وعلى Android.",
    "qr": "امسحه بكاميرا iPhone",
    "aide": (
        "سؤال أو خطأ في النص؟ راسلنا على {mail}. وللمساهمة في نفقات التطبيق، انظر "
        'صفحة <a href="donate.html">ادعم التطبيق</a>.'
    ),
    "credits": "توقيت الكلمات: quran-align‏ (Collin Fair، CC BY 4.0). أوقات الصلاة: adhan-js‏ (MIT).",
    "pause": "إيقاف الحركة",
    "reprise": "استئناف الحركة",
}

TEXTES["es"] = {
    "titre": "Illiyun, el Corán del alba a la noche",
    "h1": f"El Corán, del{NB}alba a la{NB}noche",
    "bouton": "Descargar en el App Store",
    "mention": ["Gratis, sin publicidad.", f"Pronto en Google{NB}Play."],
    "propos": (
        "Una aplicación para leer, escuchar, memorizar y comprender el Corán, en "
        "Hafs y en Warsh."
    ),
    "prochaine": "Próxima oración",
    "mondial": "Ahora mismo en la recitación mundial",
    "sections": {
        "lire": (
            "Leer la página tal como está impresa",
            "El mushaf de Medina en Hafs, el mushaf Warsh con la grafía magrebí: 604 "
            "páginas, cada palabra en su sitio. Un toque abre el sentido de la "
            "palabra; una pulsación larga abre la aleya, su tafsir y su traducción.",
        ),
        "ecouter": (
            "Escuchar y seguir cada palabra",
            f"Grandes recitadores en Hafs y en Warsh, entre ellos Omar Al-{COLLE}Qazabri. El "
            "texto se ilumina con la voz. Repite un pasaje para aprenderlo, ajusta la "
            "velocidad, programa la parada, descarga para escuchar sin conexión.",
        ),
        "memoriser": (
            "Memorizar, palabra tras palabra",
            "La sura se oculta y tú la recuerdas de memoria. Lo que sabes se vuelve "
            "verde y el anillo se llena hasta hacerse de oro. También puedes recitar "
            "en voz alta: el texto se descubre a medida que recitas.",
        ),
        "comprendre": (
            "Comprender de dónde viene una palabra",
            "En árabe, tres letras bastan para fundar una familia. Illiyun une cada "
            "palabra del Corán con su raíz y con las palabras nacidas de ella, con su "
            "sentido en el Léxico, y después la traducción y los tafsires de la aleya.",
        ),
        "ensemble": (
            "Recitar juntos, en el mismo instante",
            "El cielo de la pantalla de inicio sigue los horarios de oración de tu "
            "ciudad. Tócalo: el Corán entero pasa por él en veinticuatro horas, y "
            "todos los lectores del mundo ven la misma aleya en el mismo segundo.",
        ),
    },
    "traduction": (
        "«¡No! El libro de los piadosos está en ʿIlliyyin. ¿Y qué te hará saber qué "
        "es ʿIlliyyun?»"
    ),
    "reference": "Sura al-Mutaffifin, aleyas 18 y 19",
    "promesse": "Sin publicidad, sin cuenta, sin rastreo",
    "promesse_texte": (
        "Tus marcadores, tus notas y tu progreso se quedan en tu teléfono. Los "
        'detalles están en la página <a href="privacy.html">Privacidad</a>.'
    ),
    "aussi": [
        "Colores del tajwid en Hafs, claro u oscuro, modo para daltónicos, zoom con dos dedos",
        "Búsqueda en todo el Corán, por palabra o por raíz, incluso sin conexión",
        "Aleyas semejantes (mutashabihat), con sus diferencias en color",
        "Marcadores, notas personales, y la lectura donde la dejaste",
        "Palabra del día, y cualquier aleya compartida como imagen",
        "Interfaz en español, árabe, francés, inglés e italiano",
    ],
    "installer": "Instalar Illiyun",
    "installer_texte": f"Gratis, en iPhone. Pronto en Google{NB}Play.",
    "bouton_play": "Disponible en Google Play",
    "installer_texte_play": "Gratis, en iPhone y en Android.",
    "qr": "Escanéalo con el iPhone",
    "aide": (
        "¿Una pregunta, un error en el texto? Escribe a {mail}. Para contribuir a los "
        'gastos de la aplicación, consulta la página <a href="donate.html">Apoyar</a>.'
    ),
    "credits": "Sincronización de las palabras: quran-align, Collin Fair (CC BY 4.0). Horarios de oración: adhan-js (MIT).",
    "pause": "Detener las animaciones",
    "reprise": "Reanudar las animaciones",
}

TEXTES["it"] = {
    "titre": "Illiyun, il Corano dall'alba alla notte",
    "h1": f"Il Corano, dall'alba alla{NB}notte",
    "bouton": "Scarica su App Store",
    "mention": ["Gratuito, senza pubblicità.", f"Presto su Google{NB}Play."],
    "propos": (
        "Un'app per leggere, ascoltare, memorizzare e comprendere il Corano, in "
        "Hafs e in Warsh."
    ),
    "prochaine": "Prossima preghiera",
    "mondial": "In questo momento nella recitazione mondiale",
    "sections": {
        "lire": (
            "Leggere la pagina così com'è stampata",
            "Il mushaf di Medina in Hafs, il mushaf Warsh in grafia magrebina: 604 "
            "pagine, ogni parola al suo posto. Un tocco apre il senso della parola; "
            "una pressione prolungata apre il versetto, il suo tafsir e la sua "
            "traduzione.",
        ),
        "ecouter": (
            "Ascoltare e seguire ogni parola",
            f"Grandi recitatori in Hafs e in Warsh, tra cui Omar Al-{COLLE}Qazabri. Il testo "
            "si accende con la voce. Ripeti un passo per impararlo, regola la "
            "velocità, imposta lo spegnimento, scarica per ascoltare offline.",
        ),
        "memoriser": (
            "Memorizzare, parola dopo parola",
            "La sura si nasconde e tu la ritrovi a memoria. Ciò che sai diventa verde "
            "e l'anello si riempie fino a farsi d'oro. Puoi anche recitare ad alta "
            "voce: il testo si svela man mano che reciti.",
        ),
        "comprendre": (
            "Comprendere da dove viene una parola",
            "In arabo bastano tre lettere per fondare una famiglia. Illiyun collega "
            "ogni parola del Corano alla sua radice e alle parole nate da essa, nel "
            "Lessico Illiyun, poi la traduzione e i tafsir del versetto.",
        ),
        "ensemble": (
            "Recitare insieme, nello stesso istante",
            "Il cielo della schermata iniziale segue gli orari di preghiera della tua "
            "città. Toccalo: il Corano intero vi scorre in ventiquattro ore, e tutti i "
            "lettori del mondo vedono lo stesso versetto nello stesso secondo.",
        ),
    },
    "traduction": (
        "«No! Il libro dei pii è in ʿIlliyyin. E che cosa ti farà sapere che cos'è "
        "ʿIlliyyun?»"
    ),
    "reference": "Sura al-Mutaffifin, versetti 18 e 19",
    "promesse": "Senza pubblicità, senza account, senza tracciamento",
    "promesse_texte": (
        "I tuoi segnalibri, le tue note e i tuoi progressi restano sul telefono. I "
        'dettagli sono nella pagina <a href="privacy.html">Privacy</a>.'
    ),
    "aussi": [
        "Colori del tajwid in Hafs, chiaro o scuro, modalità per daltonici, zoom con due dita",
        "Ricerca in tutto il Corano, per parola o per radice, anche offline",
        "Versetti simili (mutashabihat), con le loro differenze a colori",
        "Segnalibri, note personali, e la lettura dove l'avevi lasciata",
        "Qualsiasi versetto condiviso come immagine",
        "Interfaccia in italiano, arabo, francese, inglese e spagnolo",
    ],
    "installer": "Installa Illiyun",
    "installer_texte": f"Gratuito, su iPhone. Presto su Google{NB}Play.",
    "bouton_play": "Disponibile su Google Play",
    "installer_texte_play": "Gratuito, su iPhone e su Android.",
    "qr": "Da scansionare con l'iPhone",
    "aide": (
        "Una domanda, un errore nel testo? Scrivi a {mail}. Per contribuire alle spese "
        'dell\'app, vedi la pagina <a href="donate.html">Sostieni</a>.'
    ),
    "credits": "Sincronizzazione delle parole: quran-align, Collin Fair (CC BY 4.0). Orari di preghiera: adhan-js (MIT).",
    "pause": "Ferma le animazioni",
    "reprise": "Riprendi le animazioni",
}

# ── Démonstrations ───────────────────────────────────────────────────────
# Mots de la Fātiḥa : clé (sourate:verset:mot, numérotation Hafs) et racine, ou
# nature du mot quand il n'a pas de racine.
CLES_FATIHA = [
    ("1:1:1", "س م و"), ("1:1:2", "أ ل ه"), ("1:1:3", "ر ح م"), ("1:1:4", "ر ح م"),
    ("1:2:1", "ح م د"), ("1:2:2", "أ ل ه"), ("1:2:3", "ر ب ب"), ("1:2:4", "ع ل م"),
    ("1:3:1", "ر ح م"), ("1:3:2", "ر ح م"),
    ("1:4:1", "م ل ك"), ("1:4:2", "ي و م"), ("1:4:3", "د ي ن"),
    ("1:5:1", "pronom"), ("1:5:2", "ع ب د"), ("1:5:3", "pronom"), ("1:5:4", "ع و ن"),
    ("1:6:1", "ه د ي"), ("1:6:2", "ص ر ط"), ("1:6:3", "ق و م"),
    ("1:7:1", "ص ر ط"), ("1:7:2", "relatif"), ("1:7:3", "ن ع م"), ("1:7:4", "preposition"),
    ("1:7:5", "غ ي ر"), ("1:7:6", "غ ض ب"), ("1:7:7", "preposition"), ("1:7:8", "negation"),
    ("1:7:9", "ض ل ل"),
]
RACINES_FATIHA = list(dict.fromkeys(r for _, r in CLES_FATIHA if " " in r))
OUTILS = ["pronom", "relatif", "preposition", "negation"]
RECITATEURS = ["Mishary Alafasy", f"Mahmoud Khalil Al-{COLLE}Husary", f"Omar Al-{COLLE}Qazabri"]

DEMOS = {}
DEMOS["fr"] = {
    "riwaya": "Riwaya",
    "theme": "Thème",
    "fatiha": [
        "Au nom", "d'Allah", "le Tout Miséricordieux", "le Très Miséricordieux",
        "La louange", "est à Allah", "Seigneur", "des mondes",
        "le Tout Miséricordieux", "le Très Miséricordieux",
        "Maître", "du Jour", "de la Rétribution",
        "C'est Toi seul", "que nous adorons", "et c'est Toi seul", "dont nous implorons l'aide",
        "Guide-nous", "sur le chemin", "droit",
        "le chemin", "de ceux", "que Tu as comblés de bienfaits", "(sur eux)",
        "non pas", "de ceux qui ont encouru la colère", "(contre eux)", "ni",
        "des égarés",
    ],
    # En Warsh, « maliki » (Roi) au lieu de « māliki » (Maître).
    "roi": "Roi",
    # Sens des racines, d'après le Lexique Illiyun, dans l'ordre de RACINES_FATIHA.
    "racines": [
        "Être haut, s'élever. De là le ciel, et le nom, qui fait connaître.",
        f"Adorer, servir. De là «{NB}ilāh{NB}», ce qui est adoré.",
        f"La miséricorde{NB}: tendresse et bienfait envers autrui.",
        f"Louer, dire du bien{NB}; le contraire du blâme.",
        f"Mener une chose pas à pas jusqu'à son achèvement{NB}; de là, la maîtrise et l'autorité.",
        f"Connaître une chose en vérité{NB}; aussi, la marque qui la fait reconnaître.",
        f"Posséder une chose et en disposer{NB}; la souveraineté.",
        f"Le jour, un temps{NB}; le plus souvent, du lever au coucher du soleil.",
        f"Obéissance et soumission{NB}; de là, la rétribution et le jugement.",
        f"Humilité et obéissance{NB}; de là, l'adoration.",
        f"L'aide et le soutien{NB}; de là, demander de l'aide et s'entraider.",
        f"Montrer le chemin avec douceur, guider{NB}; de là aussi, le cadeau.",
        "Le chemin, la route.",
        "Se tenir debout, être ferme et droit.",
        f"Une vie douce et aisée{NB}; faire du bien à autrui.",
        f"L'idée d'«{NB}autre{NB}» et de «{NB}différent{NB}».",
        "La colère, le contraire de la satisfaction.",
        "S'écarter du bon chemin, se perdre.",
    ],
    "outils": [
        "Pronom, sans racine.", "Pronom relatif, sans racine.",
        "Préposition, sans racine.", "Négation, sans racine.",
    ],
    "recitateurs": "Récitateurs",
    "noms": RECITATEURS,
    "compte": "Ad-Duha, verset {n} sur {total}",
    "sans_son": f"Ici sans le son{NB}: les mots suivent le rythme réel de chaque récitateur.",
    "kawthar": "Al-Kawthar",
    "suivant": "Mot suivant",
    "tout": "Mémorisé",
    "effacer": "Effacer",
    "cache": "Mot caché",
    "essai": (
        f"Al-Kawthar, la plus courte des sourates. À vous{NB}: dévoilez la suite. "
        "Touchez un mot dévoilé pour le marquer difficile."
    ),
    # Racines de la constellation : nom court, sens de la racine, puis sens de
    # chaque mot, dans l'ordre d'outils/demos.py. D'après le Lexique Illiyun.
    "constellation": {
        "ع ل و": ["Élévation", [
            "Être haut, s'élever, en lieu ou en rang.",
            "Un rang et un lieu élevés. C'est de ce mot que vient le nom Illiyun.",
            f"Le Très Haut, nom divin{NB}; haut en rang.",
            "Le plus haut, le plus noble.",
            "Être exalté, bien au-dessus de tout défaut.",
            f"Hauteur, élévation{NB}; aussi, l'arrogance.",
            "Élevée, haute.",
            f"«{NB}Viens{NB}!{NB}» À l'origine, un appel vers un lieu élevé.",
        ]],
        "ر ح م": ["Miséricorde", [
            f"La miséricorde{NB}: tendresse et bienfait envers autrui.",
            "La tendresse qui pousse à faire du bien.",
            "Celui dont la miséricorde embrasse toute chose. Ne se dit que de Dieu.",
            "Très miséricordieux.",
            f"Les matrices, où se forme l'enfant{NB}; puis les liens de parenté.",
            "Avoir pitié de quelqu'un, lui faire miséricorde.",
            "Le plus miséricordieux.",
            "La compassion.",
        ]],
        "ن و ر": ["Lumière", [
            "La lumière qui rend visible, et le feu qui brûle.",
            f"La lumière{NB}: une clarté répandue qui aide à voir.",
            "Le feu, une flamme visible.",
            "Qui éclaire, qui donne de la lumière.",
        ]],
    },
    "choix_racines": "Racines",
    "fois": {"one": "Une seule fois dans le Coran", "other": "{n} fois dans le Coran"},
    "tasbih": "Tasbih",
    "pensee": (
        f"Touchez un dhikr{NB}: il monte dans le ciel. Touchez-le encore, il grandit."
    ),
}

DEMOS["en"] = {
    "riwaya": "Riwaya",
    "theme": "Theme",
    "fatiha": [
        "In the name", "of Allah", "the Most Gracious", "the Most Merciful",
        "All praise", "is for Allah", "Lord", "of the worlds",
        "the Most Gracious", "the Most Merciful",
        "Master", "of the Day", "of Judgment",
        "You alone", "we worship", "and You alone", "we ask for help",
        "Guide us", "along the path", "that is straight",
        "the path", "of those", "You have blessed", "(upon them)",
        "not", "of those who incurred wrath", "(upon them)", "nor",
        "of those who went astray",
    ],
    "roi": "King",
    "racines": [
        "To be high, to rise. From it come the sky, and the name, which makes a thing known.",
        "To worship, to serve. From it, “ilāh”: that which is worshipped.",
        "Mercy: tenderness and kindness towards others.",
        "To praise, to speak well of; the opposite of blame.",
        "To lead a thing step by step to its completion; hence mastery and authority.",
        "To know a thing in truth; also, the mark by which it is recognized.",
        "To own a thing and dispose of it; sovereignty.",
        "The day, a time; most often, from sunrise to sunset.",
        "Obedience and submission; hence retribution and judgment.",
        "Humility and obedience; hence worship.",
        "Help and support; hence asking for help and helping one another.",
        "To show the way gently, to guide; hence also the gift.",
        "The path, the road.",
        "To stand, to be firm and upright.",
        "A gentle, easy life; doing good to others.",
        "The idea of “other” and “different”.",
        "Anger, the opposite of contentment.",
        "To stray from the right path, to be lost.",
    ],
    "outils": [
        "Pronoun, no root.", "Relative pronoun, no root.",
        "Preposition, no root.", "Negation, no root.",
    ],
    "recitateurs": "Reciters",
    "noms": RECITATEURS,
    "compte": "Ad-Duha, verse {n} of {total}",
    "sans_son": "No sound here: the words follow each reciter's real pace.",
    "kawthar": "Al-Kawthar",
    "suivant": "Next word",
    "tout": "Memorized",
    "effacer": "Clear",
    "cache": "Hidden word",
    "essai": (
        "Al-Kawthar, the shortest surah. Your turn: reveal the rest. Tap a revealed "
        "word to mark it difficult."
    ),
    "constellation": {
        "ع ل و": ["Height", [
            "To be high, to rise, in place or in rank.",
            "A high rank and a high place. The name Illiyun comes from this word.",
            "The Most High, a divine name; high in rank.",
            "The highest, the noblest.",
            "To be exalted, far above any flaw.",
            "Height, elevation; also, arrogance.",
            "Raised, high.",
            "“Come!” Originally, a call towards a high place.",
        ]],
        "ر ح م": ["Mercy", [
            "Mercy: tenderness and kindness towards others.",
            "The tenderness that moves one to do good.",
            "The One whose mercy encompasses everything. Said only of God.",
            "Very merciful.",
            "Wombs, where the child forms; then the ties of kinship.",
            "To have pity on someone, to show them mercy.",
            "The most merciful.",
            "Compassion.",
        ]],
        "ن و ر": ["Light", [
            "The light that makes things visible, and the fire that burns.",
            "Light: a spread-out brightness that helps us see.",
            "Fire, a visible flame.",
            "That which shines, which gives light.",
        ]],
    },
    "choix_racines": "Roots",
    "fois": {"one": "Only once in the Quran", "other": "{n} times in the Quran"},
    "tasbih": "Tasbih",
    "pensee": "Tap a dhikr: it rises into the sky. Tap it again and it grows.",
}

DEMOS["ar"] = {
    "riwaya": "الرواية",
    "theme": "السمة",
    # Sens des mots, d'après as-Sirāj (QuranEnc) et le Lexique Illiyun.
    "fatiha": [
        "أبتدئ مستعينًا باسم", "المعبود بحقّ", "الذي وسعت رحمته جميع الخلق", "الذي يرحم المؤمنين",
        "الثناء الجميل", "لله وحده", "المربّي لخلقه بنعمه", "كل من سوى الله تعالى",
        "الذي وسعت رحمته جميع الخلق", "الذي يرحم المؤمنين",
        "المالك المتصرّف", "يوم القيامة", "الجزاء والحساب",
        "أنت وحدك", "نخضع ونطيع", "وأنت وحدك", "نطلب العون",
        "دُلَّنا وثبّتنا", "الطريق", "الذي لا عوج فيه",
        "طريق", "أولئك القوم", "تفضّلت بنعمك", "على أولئك",
        "سوى", "من استحقّوا الغضب", "على أولئك", "ولا",
        "التائهين عن الحقّ",
    ],
    "roi": "ذو المُلك والسلطان",
    "racines": [
        "السُّموّ: الارتفاع والعلوّ، ومنه السماء، والاسم الذي يُعرَف به الشيء.",
        "العبادة والتألّه، ومنه الإله: المعبود.",
        "رقّة وإحسان إلى المرحوم.",
        "الثناء وذكر الخير، وهو ضدّ الذمّ.",
        "إنشاء الشيء حالًا فحالًا إلى التمام، ومنه السيادة.",
        "إدراك الشيء على حقيقته، والعَلَم أثرٌ يُعرف به الشيء.",
        "حيازة الشيء والتصرّف فيه، والسلطان.",
        "وقتٌ من الزمان، وأشهره ما بين طلوع الشمس وغروبها.",
        "الطاعة والانقياد، ومنه الجزاء والحساب.",
        "الخضوع والطاعة، ومنه العبادة.",
        "المساعدة، ومنه طلب العون والتعاون.",
        "الدلالة على الطريق بلطف، ومنه الهديّة.",
        "الطريق.",
        "الانتصاب والثبات والاستقامة.",
        "لين العيش وسعته، والإحسان إلى الغير.",
        "الآخر المختلف عن الشيء.",
        "ثورانٌ ضدّ الرضا.",
        "العدول عن الطريق الصحيح.",
    ],
    "outils": [
        "ضمير، لا جذر له.", "اسم موصول، لا جذر له.",
        "حرف جرّ، لا جذر له.", "حرف نفي، لا جذر له.",
    ],
    "recitateurs": "القرّاء",
    "noms": ["مشاري راشد العفاسي", "محمود خليل الحصري", "عمر القزابري"],
    "compte": "الضحى، الآية {n} من {total}",
    "sans_son": "هنا بلا صوت: تتبع الكلمات الإيقاع الحقيقي لكل قارئ.",
    "kawthar": "الكوثر",
    "suivant": "الكلمة التالية",
    "tout": "محفوظة",
    "effacer": "مسح",
    "cache": "كلمة مخفية",
    "essai": (
        "سورة الكوثر، أقصر سور القرآن. دورك الآن: اكشف الباقي. والمس كلمة مكشوفة "
        "لتعلّمها صعبة."
    ),
    "constellation": {
        "ع ل و": ["العلوّ", [
            "الارتفاع في المكان أو في القدر.",
            "مرتبة عالية ومكان عالٍ. ومن هذه الكلمة اسم التطبيق.",
            "العليّ: اسم لله؛ والرفيع القدر.",
            "الأرفع والأشرف.",
            "ارتفع وتنزّه عن كل نقص.",
            "الارتفاع، ضدّ السفل؛ والتكبّر أيضًا.",
            "مرتفعة رفيعة.",
            "أقبِلْ! وأصله دعاء إلى مكان مرتفع.",
        ]],
        "ر ح م": ["الرحمة", [
            "رقّة وإحسان إلى المرحوم.",
            "رقّة تقتضي الإحسان.",
            "الذي وسعت رحمته كل شيء، ولا يُطلق إلا على الله.",
            "كثير الرحمة.",
            "جمع رَحِم: موضع الجنين، ثم القرابة.",
            "عطف عليه وأحسن إليه.",
            "أشدّ رحمةً.",
            "رحمة وشفقة.",
        ]],
        "ن و ر": ["النور", [
            "الضوء الذي يُظهر الأشياء، واللهب الذي يُحرق.",
            "الضوء المنتشر الذي يعين على الإبصار.",
            "لهبٌ يُرى ويُحرق.",
            "مضيء يعطي النور.",
        ]],
    },
    "choix_racines": "الجذور",
    "fois": {
        "one": "مرة واحدة في القرآن",
        "two": "مرتان في القرآن",
        "few": "{n} مرات في القرآن",
        "other": "{n} مرة في القرآن",
    },
    "tasbih": "التسبيح",
    "pensee": "المس ذِكرًا: يصعد في السماء. والمسه مرة أخرى فيكبر.",
}

DEMOS["es"] = {
    "riwaya": "Riwaya",
    "theme": "Tema",
    "fatiha": [
        "En el nombre", "de Allah", "el Compasivo", "el Misericordioso",
        "La alabanza", "es para Allah", "Señor", "de los mundos",
        "el Compasivo", "el Misericordioso",
        "Dueño", "del Día", "del Juicio",
        "Solo a Ti", "adoramos", "y solo a Ti", "pedimos ayuda",
        "Guíanos", "por el camino", "recto",
        "el camino", "de aquellos", "a quienes has colmado de gracia", "(sobre ellos)",
        "no", "de los que incurrieron en la ira", "(contra ellos)", "ni",
        "de los extraviados",
    ],
    "roi": "Rey",
    "racines": [
        "Ser alto, elevarse. De ahí el cielo, y el nombre, que da a conocer.",
        "Adorar, servir. De ahí «ilāh», lo que es adorado.",
        "La misericordia: ternura y bondad hacia los demás.",
        "Alabar, hablar bien de alguien; lo contrario del reproche.",
        "Llevar una cosa paso a paso hasta su culminación; de ahí, el dominio y la autoridad.",
        "Conocer una cosa en verdad; también, la señal que la hace reconocer.",
        "Poseer una cosa y disponer de ella; la soberanía.",
        "El día, un tiempo; casi siempre, de la salida a la puesta del sol.",
        "Obediencia y sumisión; de ahí, la retribución y el juicio.",
        "Humildad y obediencia; de ahí, la adoración.",
        "La ayuda y el apoyo; de ahí, pedir ayuda y ayudarse.",
        "Mostrar el camino con suavidad, guiar; de ahí también, el regalo.",
        "El camino, la ruta.",
        "Estar de pie, ser firme y recto.",
        "Una vida suave y cómoda; hacer el bien a los demás.",
        "La idea de «otro» y de «diferente».",
        "La ira, lo contrario de la satisfacción.",
        "Apartarse del buen camino, perderse.",
    ],
    "outils": [
        "Pronombre, sin raíz.", "Pronombre relativo, sin raíz.",
        "Preposición, sin raíz.", "Negación, sin raíz.",
    ],
    "recitateurs": "Recitadores",
    "noms": RECITATEURS,
    "compte": "Ad-Duha, aleya {n} de {total}",
    "sans_son": "Aquí sin sonido: las palabras siguen el ritmo real de cada recitador.",
    "kawthar": "Al-Kawthar",
    "suivant": "Descubrir",
    "tout": "Memorizado",
    "effacer": "Borrar",
    "cache": "Palabra oculta",
    "essai": (
        "Al-Kawthar, la sura más corta. Te toca: descubre el resto. Toca una palabra "
        "descubierta para marcarla difícil."
    ),
    "constellation": {
        "ع ل و": ["Elevación", [
            "Estar alto, elevarse, en lugar o en rango.",
            "Un rango y un lugar elevados. De esta palabra viene el nombre Illiyun.",
            "El Altísimo, nombre divino; elevado en rango.",
            "El más alto, el más noble.",
            "Ser exaltado, muy por encima de todo defecto.",
            "Altura, elevación; también, la arrogancia.",
            "Elevada, alta.",
            "«¡Ven!» En su origen, una llamada hacia un lugar elevado.",
        ]],
        "ر ح م": ["Misericordia", [
            "La misericordia: ternura y bondad hacia los demás.",
            "La ternura que impulsa a hacer el bien.",
            "Aquel cuya misericordia abarca todas las cosas. Solo se dice de Dios.",
            "Muy misericordioso.",
            "Las matrices, donde se forma el niño; luego, los lazos de parentesco.",
            "Tener piedad de alguien, tratarlo con misericordia.",
            "El más misericordioso.",
            "La compasión.",
        ]],
        "ن و ر": ["Luz", [
            "La luz que hace visible y el fuego que quema.",
            "La luz: una claridad que se extiende y ayuda a ver.",
            "El fuego, una llama visible.",
            "Que ilumina, que da luz.",
        ]],
    },
    "choix_racines": "Raíces",
    "fois": {"one": "Una sola vez en el Corán", "other": "{n} veces en el Corán"},
    "tasbih": "Tasbih",
    "pensee": "Toca un dhikr: sube al cielo. Tócalo otra vez y crece.",
}

DEMOS["it"] = {
    "riwaya": "Riwaya",
    "theme": "Tema",
    "fatiha": [
        "Nel nome", "di Allah", "il Compassionevole", "il Misericordioso",
        "La lode", "è di Allah", "Signore", "dei mondi",
        "il Compassionevole", "il Misericordioso",
        "Padrone", "del Giorno", "del Giudizio",
        "Te solo", "adoriamo", "e a Te solo", "chiediamo aiuto",
        "Guidaci", "sulla via", "retta",
        "la via", "di coloro", "che hai colmato di grazia", "(su di loro)",
        "non", "di coloro che sono incorsi nell'ira", "(contro di loro)", "né",
        "degli sviati",
    ],
    "roi": "Re",
    "racines": [
        "Essere alto, elevarsi. Da qui il cielo, e il nome, che fa conoscere.",
        "Adorare, servire. Da qui «ilāh», ciò che è adorato.",
        "La misericordia: tenerezza e bontà verso gli altri.",
        "Lodare, dire bene di qualcuno; il contrario del biasimo.",
        "Condurre una cosa passo dopo passo al suo compimento; da qui, la padronanza e l'autorità.",
        "Conoscere una cosa in verità; anche, il segno che la fa riconoscere.",
        "Possedere una cosa e disporne; la sovranità.",
        "Il giorno, un tempo; di solito, dal sorgere al tramonto del sole.",
        "Obbedienza e sottomissione; da qui, la retribuzione e il giudizio.",
        "Umiltà e obbedienza; da qui, l'adorazione.",
        "L'aiuto e il sostegno; da qui, chiedere aiuto e aiutarsi.",
        "Mostrare la via con dolcezza, guidare; da qui anche il dono.",
        "La via, la strada.",
        "Stare in piedi, essere saldo e retto.",
        "Una vita dolce e agiata; fare del bene agli altri.",
        "L'idea di «altro» e di «diverso».",
        "L'ira, il contrario della soddisfazione.",
        "Allontanarsi dalla retta via, perdersi.",
    ],
    "outils": [
        "Pronome, senza radice.", "Pronome relativo, senza radice.",
        "Preposizione, senza radice.", "Negazione, senza radice.",
    ],
    "recitateurs": "Recitatori",
    "noms": RECITATEURS,
    "compte": "Ad-Duha, versetto {n} di {total}",
    "sans_son": "Qui senza suono: le parole seguono il ritmo reale di ogni recitatore.",
    "kawthar": "Al-Kawthar",
    "suivant": "Svela",
    "tout": "Memorizzato",
    "effacer": "Cancella",
    "cache": "Parola nascosta",
    "essai": (
        "Al-Kawthar, la sura più breve. Tocca a te: svela il resto. Tocca una parola "
        "svelata per segnarla difficile."
    ),
    "constellation": {
        "ع ل و": ["Elevazione", [
            "Essere alto, elevarsi, in luogo o in rango.",
            "Un rango e un luogo elevati. Da questa parola viene il nome Illiyun.",
            "L'Altissimo, nome divino; elevato in rango.",
            "Il più alto, il più nobile.",
            "Essere esaltato, ben al di sopra di ogni difetto.",
            "Altezza, elevazione; anche, l'arroganza.",
            "Elevata, alta.",
            "«Vieni!» In origine, un richiamo verso un luogo elevato.",
        ]],
        "ر ح م": ["Misericordia", [
            "La misericordia: tenerezza e bontà verso gli altri.",
            "La tenerezza che spinge a fare del bene.",
            "Colui la cui misericordia abbraccia ogni cosa. Si dice solo di Dio.",
            "Molto misericordioso.",
            "I grembi, dove si forma il bambino; poi, i legami di parentela.",
            "Avere pietà di qualcuno, usargli misericordia.",
            "Il più misericordioso.",
            "La compassione.",
        ]],
        "ن و ر": ["Luce", [
            "La luce che rende visibile e il fuoco che brucia.",
            "La luce: un chiarore diffuso che aiuta a vedere.",
            "Il fuoco, una fiamma visibile.",
            "Che illumina, che dà luce.",
        ]],
    },
    "choix_racines": "Radici",
    "fois": {"one": "Una sola volta nel Corano", "other": "{n} volte nel Corano"},
    "tasbih": "Tasbih",
    "pensee": "Tocca un dhikr: sale nel cielo. Toccalo ancora e cresce.",
}

# Noms de quelques villes de fuseau dans la langue de la page (sinon le nom de
# l'app : anglais, ou arabe pour la page arabe).
VILLES = {
    "fr": {
        "Africa/Algiers": "Alger", "Africa/Cairo": "Le Caire", "Africa/Tripoli": "Tripoli",
        "Asia/Beirut": "Beyrouth", "Asia/Damascus": "Damas", "Asia/Dubai": "Dubaï",
        "Asia/Jerusalem": "Jérusalem", "Asia/Riyadh": "Djeddah", "Asia/Kuwait": "Koweït",
        "Europe/Brussels": "Bruxelles", "Europe/London": "Londres", "Europe/Rome": "Rome",
        "Europe/Vienna": "Vienne", "Europe/Zurich": "Zurich", "America/New_York": "New York",
        "America/Toronto": "Toronto", "America/Montreal": "Montréal",
        "Africa/El_Aaiun": "Laâyoune", "Europe/Lisbon": "Lisbonne",
    },
    "es": {
        "Africa/Algiers": "Argel", "Africa/Cairo": "El Cairo", "Africa/Tunis": "Túnez",
        "Asia/Dubai": "Dubái", "Asia/Riyadh": "Yeda", "Europe/Brussels": "Bruselas",
        "Europe/London": "Londres", "Europe/Paris": "París", "Europe/Berlin": "Berlín",
        "Europe/Rome": "Roma", "America/New_York": "Nueva York",
        "America/Mexico_City": "Ciudad de México", "America/Bogota": "Bogotá",
        "Africa/El_Aaiun": "El Aaiún", "Europe/Lisbon": "Lisboa",
    },
    "it": {
        "Africa/Algiers": "Algeri", "Africa/Cairo": "Il Cairo", "Africa/Tunis": "Tunisi",
        "Asia/Riyadh": "Gedda", "Europe/Brussels": "Bruxelles", "Europe/London": "Londra",
        "Europe/Paris": "Parigi", "Europe/Berlin": "Berlino", "Europe/Rome": "Roma",
        "Europe/Zurich": "Zurigo", "America/New_York": "New York",
        "Africa/El_Aaiun": "Laayoune", "Europe/Lisbon": "Lisbona",
    },
    "en": {"America/New_York": "New York"},
    "ar": {"Europe/Madrid": "مدريد"},
}
