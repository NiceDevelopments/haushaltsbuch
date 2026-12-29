"""Sicherung (App-Commits 719cf04 … e844904, vorbereitet 30.11.2026).

Alles zur Sicherung steht hier und wird erst eingebaut, wenn LIVE = True ist. Umschalten erst, wenn das
Release mit der Sicherung für alle bei Google Play draußen ist (Hauptsitzung Marketing, 30.11.2026).
Danach kann alles in die Sprachdateien wandern; bis dahin bleiben die nicht angefasst.

Fakten (aus dem App-Code, Stand e844904):
- Einstellungen → „Sicherung“ (im Block „Daten“) öffnet eine Unterseite mit
  „Sicherung speichern“ (Android-Dateiauswahl, Ort wählt der Nutzer, z. B. Downloads, Google Drive; die App sendet
  nichts; JSON, unverschlüsselt), „Sicherung laden“ (Rückfrage, ersetzt Einträge, Einnahmen, Fixkosten, Kontostände,
  Budgetbeginn, Übertrag; NICHT Kategorienliste, Währung, Sprache) und dem Schalter „Automatisch über Google“.
- „Automatisch über Google“: Vorgabe AUS. An: Android-Sicherung (Auto Backup) etwa einmal täglich ins Google-Konto
  des Nutzers; seit 1e8186c NUR Ende-zu-Ende-verschlüsselt (Displaysperre, Android 9+), sonst gar nicht. Ein neues Handy mit demselben Konto
  bekommt die Daten zurück, wenn die App installiert wird. Mit dabei: Datenbank (Einträge, Posten, Kontostände,
  Budgetbeginn/Übertrag), Kategorien, Monatsabschluss, gelernte Kassenzettel-Köpfe, Hinweise, Sprache.
  Nie: Werbe-SDK, Kaufstatus, Entwürfe. Schalter aus → leere Cloud-Sicherung.
- Direktübertragung beim Handywechsel (Gerät zu Gerät, ab Android 9): immer erlaubt, auch bei Schalter aus.
- Nicht in der Einrichtung; Laden nur über die Einstellungen.
- Keine Synchronisierung; kein eigener Server. Aussagen „keine Cloud“ sind mit der Automatik falsch → ERSETZEN.
- Kauf „Werbung entfernen“ hängt am Google-Konto (Play Billing), nicht an der Sicherung.

Suchnachfrage (Google-Autocomplete 30.11.2026): „haushaltsbuch app neues handy/backup/sichern“ und
„budget app backup/new phone“ leer; nur das Muster „<App> auf neues Handy übertragen“. Die neue Anleitung ist
vor allem Nutzerhilfe, kein SEO-Hebel.
"""

LIVE = True

STAND = "2026-11-30"   # beim Umschalten auf das Release-Datum setzen
STAND_LABEL = {"de": "November 2026", "en": "November 2026"}

# ------------------------------------------------------------------ Textstellen, die mit der Sicherung falsch würden
# (alt, neu) – wird in allen Texten der Sprache ersetzt; jedes alt muss mindestens einmal vorkommen.
ERSETZEN = {
    "de": [
        ("Kein Konto, keine Bankverbindung, keine Cloud.", "Kein Konto, keine Bankverbindung, kein eigener Server."),
        ("Alles, was du einträgst, liegt nur auf deinem Gerät.",
         "Alles, was du einträgst, liegt auf deinem Gerät – und nur dort, solange du nicht selbst eine Sicherung anlegst."),
        ("**Keine Cloud, keine Nutzungsstatistik", "**Kein eigener Server, keine Nutzungsstatistik"),
        ("Nein. Weil es keine Cloud und keinen Server gibt, synchronisiert die App nichts zwischen Geräten. Das ist der Preis dafür, dass deine Zahlen dein Telefon nie verlassen.",
         "Nein. Die App hat keinen eigenen Server und gleicht nichts zwischen Geräten ab. Für einen Handywechsel gibt es die Sicherung – siehe die nächste Frage."),
        ("Einnahmen, Fixkosten, Ausgaben und Einstellungen liegen nur auf deinem Telefon.",
         "Einnahmen, Fixkosten, Ausgaben und Einstellungen liegen auf deinem Telefon."),
        ("es gibt keine Cloud und keinen Server", "es gibt keinen eigenen Server"),
        ("Die App hat kein Konto und keine Cloud.", "Die App hat kein Konto und keinen eigenen Server."),
        ("Es gibt keinen Server, auf dem deine Finanzen landen könnten.", "Die App hat keinen eigenen Server, auf dem deine Finanzen landen könnten."),
        ("Bei einer App ohne Cloud wandern die Daten nicht automatisch mit. Prüfe vor dem Wechsel, ob die App eine Sicherung oder einen Export anbietet, oder fang im neuen Monat frisch an.",
         "Bei einer App ohne eigenen Server kommen die Daten nur mit, wenn sie eine Sicherung anbietet. Prüfe das vor dem Wechsel, oder fang im neuen Monat frisch an."),
        ("ohne Anmeldung speichert alles nur auf deinem Telefon.", "ohne Anmeldung speichert alles auf deinem Telefon."),
    ],
    "en": [
        ("No account, no bank connection, no cloud.", "No account, no bank connection, no server of our own."),
        ("Everything you enter lives only on your device.",
         "Everything you enter lives on your device – and only there, unless you make a backup yourself."),
        ("**No cloud, no usage statistics", "**No server of our own, no usage statistics"),
        ("No. Because there is no cloud and no server, the app doesn't sync between devices. That's the price of your numbers never leaving your phone.",
         "No. The app has no server of its own and doesn't sync between devices. For switching phones there's the backup – see the next question."),
        ("Income, fixed costs, expenses and settings live only on your phone.",
         "Income, fixed costs, expenses and settings live on your phone."),
        ("there's no cloud and no server", "there's no server of our own"),
        ("the app has no account and no cloud.", "the app has no account and no server of its own."),
        ("There is no server your finances could end up on.", "The app has no server of its own for your finances to end up on."),
        ("With an app without cloud, data doesn't move over automatically. Before switching, check whether the app offers a backup or export, or start fresh with the new month.",
         "With an app that has no server of its own, your data only comes along if the app offers a backup. Check that before switching, or start fresh with the new month."),
    ],
    "es": [
        ("Sin cuenta, sin conexión con el banco, sin nube.", "Sin cuenta, sin conexión con el banco, sin servidor propio."),
        ("Todo lo que apuntas vive solo en tu dispositivo.",
         "Todo lo que apuntas vive en tu dispositivo, y solo ahí, salvo que tú mismo hagas una copia de seguridad."),
        ("**Sin nube, sin estadísticas", "**Sin servidor propio, sin estadísticas"),
        ("No. Como no hay nube ni servidor, la app no se sincroniza entre dispositivos. Es el precio de que tus números nunca salgan de tu móvil.",
         "No. La app no tiene servidor propio y no sincroniza nada entre dispositivos. Para cambiar de móvil está la copia de seguridad: mira la pregunta siguiente."),
        ("No hay ningún servidor donde puedan acabar tus finanzas.", "La app no tiene ningún servidor propio donde puedan acabar tus finanzas."),
    ],
    "pt": [
        ("Sem conta, sem ligação com o banco, sem nuvem.", "Sem conta, sem ligação com o banco, sem servidor próprio."),
        ("Tudo o que você anota fica só no seu aparelho.",
         "Tudo o que você anota fica no seu aparelho – e só lá, a não ser que você mesmo faça um backup."),
        ("**Sem nuvem, sem estatísticas", "**Sem servidor próprio, sem estatísticas"),
        ("Não. Como não há nuvem nem servidor, o app não sincroniza entre aparelhos. É o preço de os seus números nunca saírem do seu celular.",
         "Não. O app não tem servidor próprio e não sincroniza nada entre aparelhos. Para trocar de celular existe o backup: veja a próxima pergunta."),
        ("Não existe servidor onde suas finanças possam ir parar.", "O app não tem servidor próprio onde suas finanças possam ir parar."),
    ],
    "id": [
        ("Tanpa akun, tanpa koneksi ke bank, tanpa cloud.", "Tanpa akun, tanpa koneksi ke bank, tanpa server sendiri."),
        ("Semua yang kamu catat hanya tersimpan di perangkatmu.",
         "Semua yang kamu catat tersimpan di perangkatmu – dan hanya di sana, kecuali kamu sendiri membuat cadangan."),
        ("**Tanpa cloud, tanpa statistik", "**Tanpa server sendiri, tanpa statistik"),
        ("Tidak. Karena tidak ada cloud dan tidak ada server, aplikasi tidak menyinkronkan data antarperangkat. Itulah harga yang dibayar agar angka-angkamu tidak pernah keluar dari HP-mu.",
         "Tidak. Aplikasi ini tidak punya server sendiri dan tidak menyinkronkan apa pun antarperangkat. Untuk ganti HP ada fitur cadangan – lihat pertanyaan berikutnya."),
        ("Tidak ada server yang bisa menampung data keuanganmu.", "Aplikasi ini tidak punya server sendiri yang bisa menampung data keuanganmu."),
    ],
}

# ------------------------------------------------------------------ Startseite: neue FAQ nach „zwei Handys“
HOME_FAQ = {
    "de": ["Was passiert mit meinen Daten, wenn ich das Handy wechsle?",
           ["Du nimmst sie mit – auf einem von zwei Wegen, beide unter Einstellungen → Sicherung. **Automatisch:** Schalte „Automatisch über Google“ ein. Dann sichert Android deine Daten etwa einmal am Tag in dein eigenes Google-Konto (dafür braucht dein Handy eine Displaysperre), und ein neues Handy mit demselben Konto bekommt sie zurück. **Als Datei:** Mit „Sicherung speichern“ legst du eine Datei ab, wo du willst – etwa in den Downloads oder in Google Drive – und liest sie auf dem neuen Handy mit „Sicherung laden“ ein.",
            "Richtest du das neue Handy mit der Übertragungsfunktion von Android ein, kommen die Daten meist ohnehin mit. Beides andere ist freiwillig; die automatische Sicherung ist zu Beginn ausgeschaltet. Schritt für Schritt: [Haushaltsbuch aufs neue Handy übertragen](/anleitungen/haushaltsbuch-auf-neues-handy-uebertragen/)."]],
    "en": ["What happens to my data when I change phones?",
           ["You take it with you – in one of two ways, both under Settings → Backup. **Automatically:** turn on “Automatically via Google”. Android then backs up your data about once a day to your own Google account (your phone needs a screen lock for this), and a new phone with the same account gets it back. **As a file:** with “Save backup” you save a file wherever you like – for example in Downloads or Google Drive – and read it in on the new phone with “Load backup”.",
            "If you set up the new phone with Android's transfer feature, the data usually comes along anyway. Both of the above are optional; the automatic backup starts switched off. Step by step: [Move your budget to a new phone](/en/guides/move-budget-to-new-phone/)."]],
    "es": ["¿Qué pasa con mis datos si cambio de móvil?",
           ["Te los llevas, de una de estas dos formas, ambas en Ajustes → Copia de seguridad. **Automática:** activa «Automática con Google». Android guarda entonces tus datos más o menos una vez al día en tu propia cuenta de Google (para ello tu móvil necesita un bloqueo de pantalla), y un móvil nuevo con la misma cuenta los recupera. **Como archivo:** con «Guardar copia» guardas un archivo donde quieras, por ejemplo en Descargas o en Google Drive, y en el móvil nuevo lo cargas con «Cargar copia».",
            "Las dos son opcionales; la copia automática viene desactivada."]],
    "pt": ["O que acontece com meus dados se eu trocar de celular?",
           ["Você leva tudo junto, de um destes dois jeitos, ambos em Ajustes → Backup. **Automático:** ative “Automático pelo Google”. O Android salva seus dados mais ou menos uma vez por dia na sua própria conta Google (para isso o celular precisa de bloqueio de tela), e um celular novo com a mesma conta recebe tudo de volta. **Como arquivo:** com “Salvar backup” você salva um arquivo onde quiser, por exemplo em Downloads ou no Google Drive, e no celular novo abre com “Carregar backup”.",
            "Os dois são opcionais; o backup automático vem desligado."]],
    "id": ["Bagaimana dengan data saya kalau ganti HP?",
           ["Datamu bisa dibawa, dengan salah satu dari dua cara, keduanya di Pengaturan → Cadangan. **Otomatis:** nyalakan “Otomatis lewat Google”. Android lalu mencadangkan datamu kira-kira sekali sehari ke akun Google-mu sendiri (untuk itu HP-mu perlu kunci layar), dan HP baru dengan akun yang sama mendapatkannya kembali. **Sebagai file:** lewat “Simpan cadangan” kamu menyimpan file di mana saja, misalnya di Download atau Google Drive, lalu di HP baru membukanya lewat “Muat cadangan”.",
            "Keduanya opsional; cadangan otomatis awalnya mati."]],
}
HOME_FAQ_NACH = {  # Frage, hinter der die neue FAQ eingefügt wird
    "de": "Kann ich die App auf zwei Handys gleichzeitig nutzen?",
    "en": "Can I use the app on two phones?",
    "es": "¿Puedo usar la app en dos móviles?",
    "pt": "Posso usar o app em dois celulares?",
    "id": "Bisakah saya memakai aplikasi di dua HP?",
}

# ------------------------------------------------------------------ Anleitung „ohne Bankverbindung“ (de/en)
NOBANK_APP_PUNKT = {
    "de": "**Sicherung, wenn du willst:** Unter Einstellungen → Sicherung speicherst du alles als Datei, wo du willst – oder du schaltest „Automatisch über Google“ ein. Dann sichert Android deine Daten in dein eigenes Google-Konto. Wir bekommen davon nichts, und ohne dein Zutun passiert nichts davon.",
    "en": "**Backup if you want it:** under Settings → Backup you save everything as a file wherever you like – or turn on “Automatically via Google”. Android then backs up your data to your own Google account. We receive none of it, and none of this happens unless you choose it.",
}
NOBANK_APP_NACH = {  # Listenpunkt (nach ERSETZEN), hinter dem der neue Punkt steht
    "de": "**Kein eigener Server, keine Nutzungsstatistik",
    "en": "**No server of our own, no usage statistics",
}
NOBANK_FAQ = {  # Antwort auf „Handy wechseln“ bekommt einen zweiten Absatz
    "de": ("Was passiert mit meinen Daten, wenn ich das Handy wechsle?",
           "Im Einfachen Haushaltsbuch geht das automatisch über dein Google-Konto oder mit einer Sicherungsdatei: [Haushaltsbuch aufs neue Handy übertragen](/anleitungen/haushaltsbuch-auf-neues-handy-uebertragen/)."),
    "en": ("What happens to my data when I change phones?",
           "In Simple Household Budget you do it automatically via your Google account or with a backup file: [Move your budget to a new phone](/en/guides/move-budget-to-new-phone/)."),
}

# ------------------------------------------------------------------ neue Anleitung (de/en)
GUIDE = {
    "de": {
        "id": "move",
        "slug": "haushaltsbuch-auf-neues-handy-uebertragen",
        "title": "Haushaltsbuch aufs neue Handy übertragen: drei Wege",
        "desc": "Haushaltsbuch beim Handywechsel mitnehmen: direkt vom alten Handy, über dein Google-Konto oder als Sicherungsdatei. Android, ohne Konto bei uns.",
        "h1": "Haushaltsbuch aufs neue Handy übertragen",
        "teaser": "Direkt vom alten Handy, über dein Google-Konto oder als Datei – ohne Konto bei uns.",
        "answer": "**Am bequemsten ist die Übertragungsfunktion von Android beim Einrichten des neuen Handys (altes Handy ab Android 9) – dabei kommen die Haushaltsbuch-Daten in der Regel mit.** Außerdem gibt es unter Einstellungen → Sicherung zwei Wege: Schalte „Automatisch über Google“ ein, dann bekommt ein neues Handy mit demselben Google-Konto deine Daten von selbst zurück. Oder speichere mit „Sicherung speichern“ eine Datei und lies sie auf dem neuen Handy mit „Sicherung laden“ ein. Ein Konto bei uns brauchst du für keinen dieser Wege.",
        "related": ["nobank", "simple", "seniors"],
        "sections": [
            ["direkt", "Weg 1: direkt vom alten aufs neue Handy", [
                "Viele Android-Handys bieten beim Einrichten an, Apps und Daten vom alten Handy zu übernehmen – per Kabel oder drahtlos. Wie das heißt, hängt vom Hersteller ab. Nutzt du diese Übertragung, kommen die Daten des Einfachen Haushaltsbuchs in der Regel mit, auch wenn du in der App nichts eingeschaltet hast. Dabei geht nichts über eine Cloud.",
                "Dafür braucht das alte Handy Android 9 oder neuer. Halte beide Handys bereit und das alte entsperrt. Schau danach kurz in die App, ob deine Einträge da sind. Wenn nicht, oder wenn du das alte Handy nicht mehr hast, helfen die beiden anderen Wege.",
            ]],
            ["automatisch", "Weg 2: automatisch über dein Google-Konto", [
                {"steps": [
                    "**Auf dem alten Handy einschalten.** Öffne Einstellungen → Sicherung und schalte „Automatisch über Google“ ein. Ab dann sichert Android die Daten der App etwa einmal am Tag in dein Google-Konto – meist nachts, wenn du das Handy nicht benutzt und es im WLAN ist.",
                    "**Einen Tag Vorlauf lassen.** Die erste Sicherung kommt nicht sofort. Schalte es also nicht erst am Tag des Wechsels ein.",
                    "**Neues Handy mit demselben Google-Konto einrichten.** Bietet es an, Daten aus einer Sicherung zu übernehmen, wähle die deines alten Handys. Die App kommt dann meist von selbst mit, sonst installierst du sie aus Google Play. Deine Zahlen sind dann wieder da.",
                ]},
                "Dafür braucht es eine Displaysperre (PIN, Muster oder Passwort), Android 9 oder neuer und die eingeschaltete Android-Sicherung. Die ist meist schon an; du findest sie in den Android-Einstellungen, je nach Handy unter „Google“ oder „System“ und dann „Sicherung“.",
            ]],
            ["datei", "Weg 3: mit einer Sicherungsdatei", [
                {"steps": [
                    "**Auf dem alten Handy: Sicherung speichern.** Öffne Einstellungen → Sicherung und tippe auf „Sicherung speichern“. Android fragt, wohin die Datei soll – zum Beispiel in die Downloads oder in dein Google Drive. Den Dateinamen mit dem heutigen Datum schlägt die App schon vor.",
                    "**Die Datei aufs neue Handy bringen.** Liegt sie in Google Drive, findest du sie auf dem neuen Handy wieder, sobald du dort mit demselben Google-Konto angemeldet bist. Liegt sie in den Downloads, schick sie dir selbst, zum Beispiel per E-Mail, und speichere den Anhang auf dem neuen Handy in den Downloads.",
                    "**Auf dem neuen Handy: App installieren und die Einrichtung beenden.** Beträge brauchst du nicht einzutippen. Tippe beim Einkommen auf „Weiter“ und danach auf den nächsten zwei Seiten jeweils oben rechts auf „Fertig“ – die Sicherung ersetzt gleich ohnehin alles.",
                    "**Sicherung laden.** Öffne Einstellungen → Sicherung, tippe auf „Sicherung laden“ und wähle die Datei aus. Die App fragt vorher nach, denn Einnahmen, Fixkosten, Einträge und Kontostände auf dem neuen Handy werden ersetzt.",
                ]},
            ]],
            ["inhalt", "Was mitkommt", [
                {"list": [
                    "**Alle Einträge**, also deine Ausgaben und nachgetragenen Einnahmen.",
                    "**Einnahmen und Fixkosten** mit ihren Terminen.",
                    "**Budgetbeginn und Übertrag**, also zum Beispiel, ob ein Rest in den nächsten Monat wandert.",
                    "**Kontostände**, falls du welche eingetragen hast.",
                ]},
                "Die Direktübertragung und die automatische Sicherung nehmen zusätzlich deine Kategorien, die Sprache und die Währung mit. Die Datei nicht – die stellst du auf dem neuen Handy bei Bedarf kurz neu ein.",
            ]],
            ["gut-zu-wissen", "Gut zu wissen", [
                {"list": [
                    "**Die Datei ist nicht verschlüsselt.** Wer sie öffnen kann, kann deine Zahlen lesen – leg sie also dort ab, wo nur du hinkommst.",
                    "**Die automatische Sicherung liegt in deinem Google-Konto, nicht bei uns.** Sie läuft nur, wenn dein Handy eine Displaysperre hat (PIN, Muster oder Passwort) – dann ist sie damit verschlüsselt. Ohne Displaysperre geht nichts in dein Google-Konto.",
                    "**Eine Sicherung ist ein Stand, kein Abgleich.** Was du nach der letzten Sicherung auf dem alten Handy einträgst, fehlt auf dem neuen.",
                    "**Zwei Handys gleichzeitig gehen weiterhin nicht.** Die App hat keinen eigenen Server und gleicht nichts zwischen Geräten ab.",
                    "**Werbung entfernen** hängt nicht an der Sicherung, sondern an deinem Google-Konto. Bist du auf dem neuen Handy mit demselben Konto angemeldet, erkennt die App den Kauf von selbst.",
                ]},
            ]],
        ],
        "app": {
            "h2": "Warum es dafür kein Konto bei uns braucht",
            "body": [
                "Das Einfache Haushaltsbuch hat keinen eigenen Server. Deine Sicherung liegt deshalb entweder als Datei dort, wo du sie hinlegst, oder – wenn du es einschaltest – in deinem eigenen Google-Konto. Wir bekommen davon nichts.",
                "Mehr dazu: [Haushaltsbuch-App ohne Bankverbindung](/anleitungen/haushaltsbuch-app-ohne-bankverbindung/) und die [Datenschutzerklärung](/datenschutz/).",
            ],
            "shot": "de-start.webp",
            "alt": "Startbildschirm des Einfachen Haushaltsbuchs mit dem verfügbaren Betrag oben.",
        },
        "faq": [
            ["Ich habe das alte Handy nicht mehr. Kann ich meine Daten trotzdem holen?",
             ["Ja, wenn vorher „Automatisch über Google“ eingeschaltet war und schon eine Sicherung gelaufen ist, oder wenn du eine Sicherungsdatei gespeichert hast, die noch irgendwo liegt. Sonst nicht – die App speichert nichts auf einem eigenen Server."]],
            ["Muss ich auf dem neuen Handy die Einrichtung noch mal machen?",
             ["Bei der Direktübertragung und beim automatischen Weg nicht. Beim Weg mit der Datei ja, aber ohne Eingaben: Tippe beim Einkommen auf „Weiter“ und danach zweimal oben rechts auf „Fertig“. Beim Laden der Sicherung werden Einnahmen, Fixkosten und Einträge dann durch deine alten ersetzt."]],
            ["Kann ich eine Sicherungsdatei von einem neueren App-Stand auf einem älteren laden?",
             ["Nein. Dann meldet die App, dass die Sicherung aus einer neueren Version stammt. Bring die App auf dem Handy, auf dem du laden willst, über Google Play auf den neuesten Stand."]],
        ],
    },
    "en": {
        "id": "move",
        "slug": "move-budget-to-new-phone",
        "title": "Move your household budget to a new phone: three ways",
        "desc": "Take your budget to a new Android phone: straight from the old phone, via your Google account or as a backup file. No account with us needed.",
        "h1": "Move your budget to a new phone",
        "teaser": "Straight from the old phone, via your Google account or as a file – no account with us.",
        "answer": "**The most convenient way is Android's transfer feature when you set up the new phone (old phone on Android 9 or newer) – your budget data usually comes along.** Besides that, Settings → Backup offers two ways: turn on “Automatically via Google”, and a new phone with the same Google account gets your data back by itself. Or save a file with “Save backup” and read it in on the new phone with “Load backup”. You don't need an account with us for any of them.",
        "related": ["nobank", "simple", "seniors"],
        "sections": [
            ["direct", "Way 1: straight from the old phone to the new one", [
                "Many Android phones offer to copy apps and data from your old phone during setup – by cable or wirelessly. What it's called depends on the manufacturer. If you use this transfer, Simple Household Budget's data usually comes along, even if you haven't switched anything on in the app. Nothing goes through a cloud.",
                "The old phone needs Android 9 or newer. Keep both phones at hand and the old one unlocked. Afterwards, quickly check the app for your entries. If they're missing, or you no longer have the old phone, the other two ways help.",
            ]],
            ["automatic", "Way 2: automatically via your Google account", [
                {"steps": [
                    "**Turn it on on the old phone.** Open Settings → Backup and switch on “Automatically via Google”. From then on Android backs up the app's data to your Google account about once a day – usually at night, while you're not using the phone and it's on Wi-Fi.",
                    "**Allow a day.** The first backup doesn't happen right away, so don't switch it on only on the day you change phones.",
                    "**Set up the new phone with the same Google account.** If it offers to restore from a backup, pick your old phone's. The app usually comes along by itself; otherwise install it from Google Play. Your numbers will be back.",
                ]},
                "This needs a screen lock (PIN, pattern or password), Android 9 or newer, and Android's own backup switched on. It usually already is; you'll find it in Android's settings, depending on the phone under “Google” or “System” and then “Backup”.",
            ]],
            ["file", "Way 3: with a backup file", [
                {"steps": [
                    "**On the old phone: save a backup.** Open Settings → Backup and tap “Save backup”. Android asks where the file should go – for example Downloads or your Google Drive. The app already suggests a file name with today's date.",
                    "**Bring the file to the new phone.** If it's in Google Drive, you'll find it on the new phone as soon as you're signed in there with the same Google account. If it's in Downloads, send it to yourself, for example by email, and save the attachment to Downloads on the new phone.",
                    "**On the new phone: install the app and finish the setup.** You don't need to enter any amounts – tap “Next” on the income page, then “Done” at the top right on each of the next two pages. The backup will replace everything in a moment anyway.",
                    "**Load the backup.** Open Settings → Backup, tap “Load backup” and pick the file. The app asks first, because the income, fixed costs, entries and account balances on the new phone will be replaced.",
                ]},
            ]],
            ["contents", "What comes along", [
                {"list": [
                    "**All entries** – your expenses and any income you added.",
                    "**Income and fixed costs** with their dates.",
                    "**Budget start and carry-over**, for example whether money left over moves to the next month.",
                    "**Account balances**, if you entered any.",
                ]},
                "The direct transfer and the automatic backup also take your categories, language and currency along. The file doesn't – set those again on the new phone if needed.",
            ]],
            ["good-to-know", "Good to know", [
                {"list": [
                    "**The file isn't encrypted.** Anyone who can open it can read your numbers, so keep it somewhere only you can get to.",
                    "**The automatic backup lives in your Google account, not with us.** It only runs if your phone has a screen lock (PIN, pattern or password) – then it's encrypted with it. Without a screen lock nothing goes to your Google account.",
                    "**A backup is a snapshot, not a sync.** Anything you enter on the old phone after the last backup won't be on the new one.",
                    "**Two phones at once still isn't possible.** The app has no server of its own and doesn't sync between devices.",
                    "**Remove ads** isn't part of the backup; it's tied to your Google account. If you're signed in with the same account on the new phone, the app recognises the purchase by itself.",
                ]},
            ]],
        ],
        "app": {
            "h2": "Why you don't need an account with us",
            "body": [
                "Simple Household Budget has no server of its own. So your backup is either a file wherever you put it or – if you switch it on – in your own Google account. We receive none of it.",
                "More: [Budget app without bank linking](/en/guides/budget-app-without-bank-account/) and the [privacy policy](/privacy/).",
            ],
            "shot": "en-home.webp",
            "alt": "Home screen of Simple Household Budget with the available amount at the top.",
        },
        "faq": [
            ["I no longer have the old phone. Can I still get my data back?",
             ["Yes, if “Automatically via Google” was switched on and a backup has already run, or if you saved a backup file that's still somewhere. Otherwise not – the app stores nothing on a server of its own."]],
            ["Do I have to do the setup again on the new phone?",
             ["Not with the direct transfer or the automatic way. With the file, yes, but without entering anything: tap “Next” on the income page, then “Done” at the top right twice. When you load the backup, income, fixed costs and entries are then replaced by your old ones."]],
            ["Can I load a backup file from a newer app version on an older one?",
             ["No. The app then says the backup comes from a newer version. Update the app on the phone you want to load it on via Google Play first."]],
        ],
    },
}


def _ersetzen(obj, alt: str, neu: str, zaehler: list):
    if isinstance(obj, str):
        if alt in obj:
            zaehler[0] += obj.count(alt)
            return obj.replace(alt, neu)
        return obj
    if isinstance(obj, list):
        return [_ersetzen(x, alt, neu, zaehler) for x in obj]
    if isinstance(obj, tuple):
        return tuple(_ersetzen(x, alt, neu, zaehler) for x in obj)
    if isinstance(obj, dict):
        return {k: _ersetzen(v, alt, neu, zaehler) for k, v in obj.items()}
    return obj


def anwenden(C: dict, BR) -> None:
    """Baut alles zur Sicherung in die geladenen Inhalte ein (nur wenn LIVE)."""
    if not LIVE:
        return
    for code, paare in ERSETZEN.items():
        if code not in C:
            continue
        for alt, neu in paare:
            z = [0]
            C[code] = _ersetzen(C[code], alt, neu, z)
            if not z[0]:
                raise SystemExit(f"sicherung.py: Text nicht gefunden ({code}): {alt[:60]}")
    for code, faq in HOME_FAQ.items():
        if code not in C:
            continue
        liste = C[code]["home"]["faq"]
        i = next(i for i, (q, _) in enumerate(liste) if q == HOME_FAQ_NACH[code])
        liste.insert(i + 1, faq)
    for code in ("de", "en"):
        g = next(g for g in C[code]["guides"] if g["id"] == "nobank")
        g["updated"], g["updated_label"] = STAND, STAND_LABEL[code]
        app_list = next(b for b in g["app"]["body"] if isinstance(b, dict) and "list" in b)["list"]
        i = next(i for i, p in enumerate(app_list) if p.startswith(NOBANK_APP_NACH[code]))
        app_list.insert(i + 1, NOBANK_APP_PUNKT[code])
        frage, zusatz = NOBANK_FAQ[code]
        eintrag = next(f for f in g["faq"] if f[0] == frage)
        eintrag[1].append(zusatz)
        neu = dict(GUIDE[code], updated=STAND, updated_label=STAND_LABEL[code])
        C[code]["guides"].append(neu)
    if "move" not in BR.OF["basics"]:
        BR.OF["basics"].insert(BR.OF["basics"].index("nobank") + 1, "move")
        BR.HUB_OF["move"] = "basics"
