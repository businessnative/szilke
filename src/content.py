# -*- coding: utf-8 -*-
"""Szilke Kerámiaműhely – az oldal teljes szövege.

BEMUTATÓOLDAL: a Szilke Kerámiaműhely kitalált vállalkozás.
Az árak, a nyitvatartás, az utalvány, a lemondási szabály és az elérhetőségek mintaadatok. Vélemény,
ügyfélnév, eredmény vagy kitalált statisztika szándékosan nem szerepel az oldalon.

Tények, amelyeknek minden oldalon egyezniük kell:
- 6 korong → korongos alkalmon legfeljebb 6 fő; a 6–10 fős csoport felváltva korongozik, a többiek a nagy asztalnál formáznak.
- Korong nélküli formázás: legfeljebb 8 fő, két szombat délelőtt.
- Nyitvatartás: kedd–péntek 10–21 (napközben nyitott műhely, este kurzusok), szombat 9–17 (kurzusok), vasárnap–hétfő zárva.
- Céges csapatépítő keddtől péntekig napközben is, előre egyeztetve; cégre szóló számla.
- Átvétel: két-három hét (két égetés). Utalvány: e-mailben, PDF, 12 hónapig érvényes.
- Lemondás: 48 órával az alkalom előtt díjmentesen áttesszük."""

BRAND = "Szilke"
BRAND_FULL = "Szilke Kerámiaműhely"
TAGLINE = "Kerámiakurzusok és nyitott műhely Budapest belvárosában"
META_DEFAULT = ("Korongozás és kézi formázás kis csoportokban, előismeret nélkül. "
                "Az agyag, a máz és az égetés benne van az árban.")
DEMO_NOTE = "Bemutatóoldal. A Szilke Kerámiaműhely kitalált vállalkozás, az árak és az elérhetőségek mintaadatok."

NAV = [
    ("kurzusok.html", "Kurzusok"),
    ("egy-edeny-utja.html", "Hogyan készül?"),
    ("a-muhely.html", "A műhely"),
    ("arak.html", "Árak"),
    ("gyik.html", "GYIK"),
    ("agyagnaplo.html", "Blog"),
]
CTA_PAGE = ("jelentkezes.html", "Jelentkezés")

# ---------- főoldal ----------
# Főcím: konkrét, cselekvő, szójáték nélkül. A hely csak az alszövegben szerepel
# („Budapest belvárosában”), ezért a felső címke csak „Kerámiaműhely”. Nem törő szóközök: egyik rövid szó sem árválkodhat.
HERO_EYEBROW = "Kerámiaórák kezdőknek"
HERO_TITLE = ["Formáld meg", "<em>az első bögrédet.</em>"]
HERO_SUB = ("Korongozás és kézi formázás kis csoportokban, Budapest belvárosában. "
            "A próbaórán készült darabodat kiégetjük, és két-három hét múlva hazaviheted.")
HERO_POINTS = ["Előismeret nem kell", "Legfeljebb hat fő a korongnál", "Agyag, máz és égetés az árban"]
HERO_PRIMARY = "Próbaórára jelentkezem"
HERO_SECOND = ("arak.html#utalvany", "Ajándékutalvány")
HERO_ALT = ("Esti korongozás a műhelyben: öt résztvevő ül a korongoknál, az oktató az egyikük "
            "mellett áll és segít.")

# díszítő futószalag (aria-hidden): amit nálunk el lehet készíteni
MARQUEE = ["bögre", "tál", "kancsó", "váza", "tálca", "teáscsésze", "szilke"]

FIT_TITLE = "Neked szól, ha…"
FIT = [
    ("start", "mindig ki akartad próbálni a korongot, csak nem tudtad, hova menj."),
    ("screen", "jólesne egy este telefon nélkül. Agyagos ujjakkal úgysem görgetnél."),
    ("gift", "ajándékba adnál valamit, amit nem lehet boltban megvenni."),
    ("team", "olyan közös programot keresel, ahonnan mindenki hazavisz valamit, amit maga készített."),
]
FIT_CLOSE = "A próbaóra végén ott áll előtted az első darabod. Még nyers, de már a tiéd."

COURSES_TITLE = "Négy program <em>közül választhatsz</em>"
COURSES_LEDE = "Az egyalkalmas próbaórától a hathetes kurzusig. Mindegyikhez elég, ha kíváncsi vagy."

GROUP_LABEL = "Közös alkalmak"
GROUP_TITLE = "Itt mindenki <em>most kezdi</em>"
GROUP_FACTS = ["3 óra", "6–10 fő", "fejenként 13 500 Ft-tól", "céges számla"]
GROUP_TEXT = [
    "Baráti társaságnak, csapatnak vagy családnak zárt körű alkalmat tartunk, ilyenkor a műhely csak a tiétek. "
    "Itt senkinek nem kell bizonyítania. Hat korongunk van, ezért nagyobb csoportban felváltva "
    "ültök a koronghoz, a többiek addig a nagy asztalnál formáznak. Mindenki egy tálat vagy egy bögrét készít.",
    "Teával, kávéval várunk. Céges csapatépítőt keddtől péntekig napközben is tartunk, előre egyeztetve. "
    "A kiégetett darabokat két-három hét múlva átvehetitek a műhelyben, vagy elküldjük őket.",
]
GROUP_OCCASIONS = ["Csapatépítő", "Születésnap", "Lánybúcsú", "Családi délután"]
GROUP_CTA = "Ajánlatot kérek"
GROUP_ALT = ("Baráti társaság a műhely nagy asztalánál: agyagból formálnak tálakat, mellettük "
             "teáscsészék.")

STORY_TITLE = "Így készül <em>egy bögre</em>"
STORY_LEDE = "Az agyaggombóctól a kész darabig hat lépés vezet. A formázást te csinálod, az égetést mi."
STUDIO_ALT = ("A műhely belső tere: három korong az ablak előtt, hosszú asztal agyaggal és "
              "szerszámokkal, polcon száradó edények, a sarokban kemence")
INTRO_MORE = "Ismerd meg a műhelyt"

INTRO_LABEL = "A műhelyről"
INTRO_LEAD = "Kis műhely, ahol <em>senki nem siettet.</em>"
INTRO = [
    "A Szilke egy népi edényről kapta a nevét. A szilke egyszerű kis fazék, amelyben ételt tartottak és vittek "
    "magukkal. Mi is az ilyen tárgyakat szeretjük: bögrét, tálat, kancsót, amelyeket mindennap használsz.",
    "Megmutatjuk, hogyan viselkedik az agyag: mennyi vizet bír, mitől reped meg, és hogyan kerül a korong közepére. "
    "A tökéletes forma ráér, először a mozdulatokat tanulod meg.",
]

# (kulcs, név, egysoros, hosszabb leírás bekezdései, tények [(címke, érték)])
COURSES = [
    ("proba", "Próbaóra a korongnál", "Egy este, hogy kiderüljön, neked való-e.",
     ["Egyetlen alkalom, előismeret nélkül. Megmutatjuk, hogyan kerül középre az agyag, és hogyan húzod fel "
      "egy kis tál falát. A legjobban sikerült darabodat mázzal kiégetjük, és két-három hét múlva hazaviheted."],
     [("Időtartam", "1 alkalom, 2,5 óra"), ("Csoport", "legfeljebb 6 fő"), ("Hazaviszed", "1 kiégetett darab")]),
    ("kezdo", "Kezdő korongozó kurzus", "Hat hét alatt az alapoktól a saját bögréig.",
     ["Heti egy este, hat héten át. Megtanulod a központosítást, a felhúzást, az esztergálást és a fül "
      "felrakását, a végén pedig kiválasztod a mázat a saját darabjaidhoz.",
      "A kurzus után a nyitott műhelyben önállóan is dolgozhatsz."],
     [("Időtartam", "6 alkalom, alkalmanként 3 óra"), ("Csoport", "legfeljebb 6 fő"),
      ("Hazaviszed", "minden kiégetett darabod")]),
    ("korong-nelkul", "Formázás korong nélkül", "Két szombat délelőtt a nagy asztalnál.",
     ["Egy gombócból az ujjaiddal formálsz tálat, hurkákból vázát építesz, lapokból tálcát állítasz össze. "
      "Közben megmutatjuk, hogyan illeszd össze a részeket, hogy égetés után is egyben maradjanak."],
     [("Időtartam", "2 alkalom, alkalmanként 4 óra"), ("Csoport", "legfeljebb 8 fő"),
      ("Hazaviszed", "tál, váza és tálca")]),
    ("csoport", "Csoportoknak", "Csapatépítő, születésnap, lánybúcsú, családi délután.",
     ["Zárt körű alkalom hat-tíz főnek. Hat korongunk van, ezért nagyobb csoportban felváltva korongoztok, "
      "a többiek addig a nagy asztalnál formáznak.",
      "Kiégetés után a darabokat átvehetitek a műhelyben, vagy elküldjük. Cégre szóló számlát is kérhettek. "
      "Csapatépítőt keddtől péntekig napközben is tartunk."],
     [("Időtartam", "3 óra"), ("Csoport", "6–10 fő"), ("Hazaviszitek", "fejenként egy tál vagy bögre")]),
]

PILLARS_TITLE = "Amire <em>számíthatsz</em>"
PILLARS = [
    ("Van időnk rád", "Az oktató végig ott van a csoporttal, segít, ahol elakadsz, és senkinek nem kell a sorára várnia."),
    ("Elronthatod", "A félresikerült darabot újragyúrod, és kezded elölről. Így tanulsz a legtöbbet."),
    ("A saját tempódban", "Nincs se vizsga, se elvárt darabszám. Annyit haladsz, amennyit szeretnél."),
    ("Mi égetjük ki", "A darabjaidat a műhely kemencéjében égetjük ki, és szólunk, amikor átveheted őket."),
]

# így készül egy bögre: (cím, ki csinálja, rövid leírás a főoldalra, hosszabb leírás az aloldalra)
STEPS = [
    ("Gyúrás", "Te csinálod", "Átgyúrod az agyagot, hogy ne maradjon benne levegő.",
     "Mielőtt a korongra kerül, átgyúrod az agyagot, hogy távozzanak belőle a légbuborékok, és egyenletes "
     "legyen a nedvessége. Egy bennmaradt buborék az égetésben szétrepesztheti a darabot."),
    ("Központosítás", "Te csinálod", "A korong közepére teszed az agyagot, és addig igazítod, amíg már nem billeg.",
     "A gombócot a korong közepére teszed, és vizes kézzel addig igazítod, amíg forgás közben sem billeg. "
     "Ez a legnehezebb lépés, ezért itt segítünk a legtöbbet."),
    ("Felhúzás", "Te csinálod", "Kimélyíted, majd lépésenként felhúzod a falát, és kirajzolódik a forma.",
     "A középre igazított agyagot hüvelykujjal kimélyíted, és a falat lépésenként, egyenletes vastagságban felhúzod. "
     "Ekkor dől el, mi lesz belőle: tál, bögre vagy váza."),
    ("Esztergálás", "Te csinálod", "Ha már kissé megszikkadt, kifaragod a talpát, és felrakod a fület.",
     "Egy-két nap múlva, bőrkemény állapotban a darab fejjel lefelé visszakerül a korongra. Ekkor faragod ki "
     "a talpát, és ekkor teszed fel a fület."),
    ("Első égetés", "Mi csináljuk", "Kiszáradás után kiégetjük, így kemény lesz, és készen áll a mázra.",
     "Teljes kiszáradás után a darab a műhely kemencéjébe kerül. Az első égetés után már kemény, "
     "de még jól magába issza a mázat."),
    ("Máz és égetés", "Te választasz, mi égetünk", "Kiválasztod a mázat, és a darab még egyszer a kemencébe kerül.",
     "Kiválasztod a mázat, mi pedig még egyszer kiégetjük a darabot. Ettől lesz tömör és fényes, "
     "és ettől használhatod mindennap. Két-három hét múlva hazaviheted."),
]

QUOTE = "Az első bögre ritkán egyenes. A kávé mégis abból esik a legjobban."
QUOTE_BY = "Amit minden kezdőnek elmondunk"

# ---------- hogyan készül? (egy-edeny-utja.html): alapanyagok és tudnivalók ----------
EDENY_LEDE = ("Az agyaggombóctól a kész darabig hat lépés vezet, ebből kettő égetés. "
              "Egy\u00a0tál ugyanígy készül.")
EDENY_WHO = ("Az első négy lépés a tiéd, a két égetés a miénk. A próbaórán az esztergálást is elvégezzük helyetted, "
             "mert ahhoz egy-két napig száradnia kell a darabnak.")
MATERIALS = [
    ("Agyag", "Samottos kőcserépagyaggal dolgozunk. Jól bírja a kezdők kísérletezését, és égetés után tömör, erős lesz."),
    ("Máz", "Az étellel érintkező felületre csak élelmiszerbiztosként forgalmazott, ólommentes mázat teszünk."),
    ("Kemence", "Két programozható elektromos kemencében égetünk. Minden égetés után átnézzük a darabokat."),
    ("Szerszám", "Kötényt, szivacsot, vágódrótot és esztergakést adunk, de a saját szerszámodat is hozhatod."),
]

# ---------- a műhely ----------
STUDIO_LEAD = "Egy belvárosi udvari lakásban dolgozunk, nagy ablakok, hat korong és rengeteg polc között."
STUDIO = [
    "A Szilkében keramikusok tanítanak, akik a saját darabjaikat is itt készítik. Előadás helyett "
    "melletted ülünk a korongnál, és ott segítünk, ahol éppen elakadsz.",
    "Kedden–pénteken napközben nyitott műhely van, ilyenkor a kurzust elvégzők önállóan dolgozhatnak. "
    "Este és szombaton kurzusokat tartunk. Céges csoportot előre egyeztetve keddtől péntekig délelőtt is fogadunk. A polcon minden darab mellé névcédula kerül, így semmi nem "
    "keveredik el a két égetés között.",
]
SPACE = [
    ("6", "elektromos korong"),
    ("2", "programozható kemence"),
    ("kb. 20", "mázszín"),
]
VALUES_TITLE = "Amit fontosnak tartunk"
VALUES = [
    "Kis csoport, hogy kérdezni is legyen idő.",
    "Hétköznapi, használható tárgyak, amelyek nem a vitrinben porosodnak.",
    "Pontos tájékoztatás: előre tudod, mi mennyibe kerül, és mikor viheted haza a darabodat.",
]

# ---------- árak ----------
ARAK_LEDE = ("Minden árban benne van az agyag, a máz, a szerszámhasználat és mindkét égetés. "
             "Ezen felül nincs más költség.")
FEES = [
    ("Kurzusok", [
        ("Próbaóra", "1 alkalom, 2,5 óra", "14 900 Ft"),
        ("Kezdő korongozó kurzus", "6 alkalom, alkalmanként 3 óra", "84 000 Ft"),
        ("Formázás korong nélkül", "2 szombat délelőtt, alkalmanként 4 óra", "46 000 Ft"),
    ]),
    ("Műhely és csoportok", [
        ("Nyitott műhely, 5 alkalom", "alkalmanként 3 óra, 2 hónapig érvényes", "39 000 Ft"),
        ("Nyitott műhely, 10 alkalom", "alkalmanként 3 óra, 4 hónapig érvényes", "72 000 Ft"),
        ("Csoportos alkalom", "3 óra, 6–10 fő, fejenként", "13 500 Ft-tól"),
    ]),
]
FEES_NOTE = ("Az árak bruttó összegek. Csoportos alkalomról és utalványról cégre szóló számlát is kiállítunk. "
             "A csoportos ár a létszámtól és a választott naptól függ, pontos ajánlatot e-mailben küldünk.")
VOUCHER_TITLE = "Ajándék&shy;utalvány"
VOUCHER_LEAD = "Te adod át, ő dönti el, mikor jön."
VOUCHER = [
    "Bármelyik kurzusra vagy tetszőleges összegre kérheted.",
    "E-mailben küldjük, nyomtatható PDF-ben, legkésőbb a fizetést követő napon.",
    "A kiállítástól számított 12 hónapig érvényes.",
    "Ha együtt jönnétek, kérj két utalványt, és jelentkezzetek ugyanarra az alkalomra.",
]
VOUCHER_CTA = "Utalványt kérek"

# ---------- GYIK ----------
FAQ = [
    ("Kell hozzá előismeret?",
     "Nem. A próbaórát és a kezdő kurzust úgy építettük fel, hogy az is elkészítse az első darabját, "
     "aki még sosem dolgozott agyaggal."),
    ("Jöhetek egyedül?",
     "Persze. A próbaórákra egyedül és párban is lehet jelentkezni, a csoport a helyszínen áll össze."),
    ("Mit vegyek fel?",
     "Olyan ruhát, amelyet nem sajnálsz egy kis agyagtól. Kötényt adunk. A gyűrűt és az órát érdemes otthon hagyni. "
     "Hosszú körömmel is lehet korongozni, csak nehezebb. Rövid körömmel jobban érzed az agyagot."),
    ("Mikor vihetem haza, amit készítettem?",
     "A darabnak ki kell száradnia, és két égetésen is átmegy, ezért ez általában két-három hét. "
     "Ha elkészült, e-mailben szólunk, és nyitvatartási időben átveheted."),
    ("Használhatók a tárgyak étkezéshez?",
     "Igen. Az étellel érintkező felületre csak élelmiszerbiztosként forgalmazott, ólommentes mázat teszünk. "
     "A darabok mosogatógépben is moshatók, de kézzel mosogatva tovább szépek maradnak."),
    ("Mi van, ha nem tudok elmenni?",
     "Ha legalább 48 órával az alkalom előtt szólsz, díjmentesen áttesszük a jelentkezésed egy másik időpontra. "
     "Később már nem tudunk időpontot cserélni, de a helyedre küldhetsz valakit. A kezdő kurzuson egy kimaradt "
     "alkalmat pótolhatsz egy másik csoportban, ha ott van szabad hely."),
    ("Adhatom ajándékba?",
     "Igen. Bármelyik kurzusra vagy tetszőleges összegre kérhetsz utalványt. E-mailben küldjük, nyomtatható PDF-ben, "
     "és a kiállítástól számított 12 hónapig érvényes. Az időpontot a megajándékozott választja ki."),
    ("Adtok céges számlát?",
     "Igen. A csoportos alkalomról és az utalványról cégre szóló számlát állítunk ki. Céges csapatépítőt "
     "keddtől péntekig napközben is tartunk, előre egyeztetve."),
    ("Hány éves kortól lehet jönni?",
     "A kurzusokra 14 éves kortól lehet jelentkezni. Családi alkalmon már a 8 éves gyerekek is részt vehetnek, "
     "felnőtt kíséretében."),
    ("Mi van, ha a darabom elreped?",
     "Előfordul, főleg az első hetekben. Megmutatjuk, mi okozta, mert ebből lehet a legtöbbet tanulni, "
     "és a kurzuson belül újra elkészítheted."),
]
FAQ_HOME = [0, 3, 5, 6]

# ---------- blog (agyagnaplo.html) ----------
ARTICLES = [
    ("agyagnaplo/miert-reped-meg.html", "Miért reped meg az edény száradás közben?",
     "A repedés szinte mindig azért keletkezik, mert a darab egyes részei nem egyszerre száradnak.", True),
    ("", "Mi történik a kemencében?", "Miért égetjük kétszer a darabokat, és mitől lesz fényes a máz?", False),
    ("", "Melyik agyaggal kezdj otthon?", "Önkeményedő, cserép vagy kőcserép: mire melyik való.", False),
    ("", "Így ápold a kerámiabögréidet", "Mosogatás, mikró, hirtelen hőváltozás: mit bír a máz.", False),
]
ARTICLE_BODY = """
<p>Aki elkezd korongozni, előbb-utóbb talál egy hajszálrepedést a frissen száradó tála peremén vagy a talpánál. Bosszantó, de az oka szinte mindig ugyanaz. A darab egyes részei nem egyszerre száradnak, és közben az agyag zsugorodik.</p>
<h2>Mi történik a darabbal?</h2>
<p>A nedves agyagban a szemcsék között víz van. Ahogy a víz elpárolog, a szemcsék közelebb kerülnek egymáshoz, és a darab összemegy. Ha a perem már száraz és kisebb, a vastagabb talp viszont még nedves és nagyobb, a kettő között feszültség keletkezik. Ez a feszültség keresi a leggyengébb pontot.</p>
<h2>A leggyakoribb okok</h2>
<ul>
<li>Egyenetlen falvastagság: a vékony perem gyorsabban szárad, mint a vastag talp.</li>
<li>Huzat vagy napsütés: a darab egyik oldala gyorsabban veszít vizet, mint a másik.</li>
<li>Rosszul illesztett részek: a fül vagy a toldás más nedvességű volt, mint a test.</li>
<li>A talpban hagyott víz: a korongozás után a belsejében összegyűlt víz lassan szárad ki.</li>
</ul>
<h2>Mit tehetsz ellene?</h2>
<ul>
<li>Törekedj egyenletes falvastagságra, és esztergáláskor ne hagyj túl vastag talpat.</li>
<li>A friss darabot lazán takard le fóliával, és az első napokban lassan szárítsd.</li>
<li>Illesztés előtt mindkét felületet karcold be, és kend át híg agyagiszappal.</li>
<li>A korongozás végén szivaccsal itasd fel a víz maradékát a darab belsejéből.</li>
</ul>
<p>Ha mégis megreped, ne dobd ki azonnal. Nézd meg, hol indult a repedés, mert a helyéből kiderül, melyik lépésnél érdemes legközelebb lassabban haladni.</p>
"""

# ---------- jelentkezés ----------
FORM_TOPICS = ["Próbaóra", "Kezdő korongozó kurzus", "Formázás korong nélkül", "Bérlet a nyitott műhelybe",
               "Csoportos alkalom", "Ajándékutalvány", "Egyéb kérdés"]
# MINTAADAT – kitalált, nem valódi elérhetőség. Szándékosan nem kattintható (nincs tel: és mailto: link).
SAMPLE_PHONE = "+36 30 000 0000"
SAMPLE_EMAIL = "hello@szilke.example"
SAMPLE_ADDRESS = "Budapest, mintacím"
HOURS = [("Kedd–péntek", "10:00–21:00"), ("Szombat", "9:00–17:00"), ("Vasárnap–hétfő", "zárva")]
