"""A felső sáv „Súgó” panelének tartalma (műveleti leírás). Megjelenítés: bsp_guard.help_html."""

CIM = "Sofőrlétszám"

BEVEZETO = (
    "Az app a havi **Agroorg-exportból** kiszámolja a **súlyozott sofőrlétszámot** nemzetközi és belföldi "
    "bontásban. Minden dolgozót besorolsz egy kategóriába (Nemzetközis, Belföldes, Hibrid, Ónódi, 4-kezes, "
    "Kihagyás), az app a kategória arányaival szorozza az Agroorg alaplétszámát (`letsz`), és Excel- vagy "
    "PDF-kimutatást készít."
)

FEJEZETEK = [
    {
        "cim": "Tipikus menet",
        "szamozott": True,
        "pontok": [
            "A **Forrásfájl** részen töltsd fel a változtatás nélküli Agroorg-exportot (xls, xlsx vagy csv), és "
            "ellenőrizd az **Elszámolási hónapot**.",
            "Ha van előző havi Excel-export, a **Korábbi besorolások visszatöltése** résznél töltsd vissza a "
            "besorolásokat.",
            "A **Dolgozók besorolás szerint** füleken ellenőrizd és módosítsd a besorolásokat, majd nyomd meg a "
            "**Mentés és újraszámítás** gombot.",
            "Nézd át az **Eredményt**, és töltsd le az **Excelt vagy a PDF-et**.",
        ],
    },
    {
        "cim": "Számítás",
        "pontok": [
            "**Nemzetközis**: alaplétszám × 1 nemzetközi. **Belföldes**: × 1 belföldi.",
            "**Hibrid**: × 0,8 nemzetközi és × 0,2 belföldi. **Ónódi**: × 0,625 nemzetközi. **4-kezes**: × 0,75 "
            "nemzetközi (két teljes sofőr együtt 1,5 fő).",
            "**Kihagyás** és **0 Ft kereset**: nem számít bele.",
            "Alapbesorolás: a 8417 FEOR-kódú, nem nulla keresetű dolgozó **Nemzetközis**, minden más **Kihagyás** "
            "(módosítható, ha az illető sofőrként dolgozott).",
            "A súlyozott létszám nem a személyek darabszáma. Köztes kerekítés nincs, négy tizedessel jelenik meg.",
        ],
    },
    {
        "cim": "Beállítások – kategóriák és arányok",
        "tipus": "lenyíló rész",
        "pontok": [
            "A kategóriák nemzetközi és belföldi aránya itt módosítható (100% = 1 fő). Új kategória az üres alsó "
            "sorban adható hozzá.",
            "A **Kategóriák mentése** után a számítás az új arányokkal fut.",
        ],
    },
    {
        "cim": "Forrásfájl, hónap, visszatöltés",
        "tipus": "lenyíló részek",
        "pontok": [
            "**Forrásfájl**: Agroorg-export. Kötelező oszlopok: torzsszam, nev, letsz, feorkód, kereset. Hibás vagy "
            "ismétlődő adatnál a feldolgozás megáll.",
            "**Elszámolási hónap**: a kiválasztott dátum hónapja számít; a fájlnévből felajánlja. Eltérésnél "
            "figyelmeztet.",
            "**Korábbi besorolások visszatöltése**: egy korábbi Excel-exportból törzsszám alapján visszaveszi a "
            "besorolásokat (és ugyanarra a hónapra a megjegyzéseket). A 0 Ft-os kereset mindig felülírja.",
        ],
    },
    {
        "cim": "Dolgozók besorolás szerint",
        "tipus": "fülek",
        "pontok": [
            "**Havi belépők** fül, és csoportonként egy fül (Belföldes, Nemzetközis, Hibrid, Ónódi, 4-kezes, Nem "
            "számolt), zárójelben a létszámmal.",
            "A táblázatokban a **Besorolás** oszlop átírható. A 0 Ft keresetűek külön listában vannak: besorolásuk "
            "kötött, a **Megjegyzés** (pl. távollét oka) kitölthető.",
            "A **Mentés és újraszámítás** gomb érvényesíti a módosításokat; az eredmény és az export mindig a "
            "mentett állapotot mutatja.",
        ],
    },
    {
        "cim": "Hóközi be-/kilépés és lehetséges adathibák",
        "tipus": "lenyíló rész",
        "pontok": [
            "A hónap közben belépő vagy kilépő dolgozókat és a gyanús adatokat listázza összehasonlításként. A "
            "számítást nem módosítja, az Agroorg letsz mezőjét használja.",
        ],
    },
    {
        "cim": "Eredmény és Export",
        "pontok": [
            "Kártyák: **összes**, **nemzetközi** és **belföldi súlyozott létszám**; alatta a személyek, besoroltak és "
            "kihagyottak száma. A **Számítás részletei** lenyíló dolgozónként mutatja.",
            "**Excel letöltése**: Összesítés, Részletezés, Kihagyottak és Besorolások lap; a Besorolások lap "
            "szerkesztése képlettel frissíti a többit.",
            "**PDF letöltése**: nyomtatható kimutatás a megjegyzésekkel.",
            "A besorolásokat az Excel-export őrzi meg: a böngésző bezárása után abból tölthetők vissza.",
        ],
    },
]

LABLEC = ""
