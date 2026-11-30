"""Datenschutzerklärung: Abschnitt Sicherung (vorbereitet 30.11.2026, App-Commit 719cf04,
überarbeitet nach Fable-Prüfung gegen den App-Code; erweitert 30.11.2026 für App-Stand e844904 + Arbeitskopie:
Unterseite Einstellungen → Sicherung, Schalter „Automatisch über Google“ = Android-Sicherung nur auf Wunsch,
nur Ende-zu-Ende-verschlüsselt (CloudBackupAgent), Direktübertragung Gerät zu Gerät immer).

Erst ausführen, wenn das Release mit der Sicherung für alle draußen ist:
    python -I tools/datenschutz_sicherung.py            -> zeigt nur, was sich ändern würde
    python -I tools/datenschutz_sicherung.py anwenden   -> schreibt die 7 Seiten (handgeschrieben, nicht von build.py)

Je Sprache eine Liste von (alt, neu)-Paaren; jedes alt muss genau einmal vorkommen:
 - Kurzfassung: Kontostände ergänzen, Satz zur Sicherungsdatei anhängen
 - Liste „Was die App speichert“: Notiz-Hinweis, neuer Punkt Kontostände
 - Dateien-Satz (DATEIEN): Zugriff nur auf die eine gewählte Datei
 - Rechtsgrundlagen: Daten bleiben auf dem Gerät, außer du legst selbst eine Sicherung an
 - Drittländer: Google-Sicherung (falls eingeschaltet) mitnennen
 - Speicherdauer: Android-Sicherung nur, wenn eingeschaltet; ohne Sicherung weg bei Deinstallation/Gerätewechsel
 - Deine Rechte: Sicherungsdateien löschst du selbst; Google-Sicherung ausschalten/bei Google löschen
Dazu der neue Abschnitt (ABSCHNITT) direkt vor der Überschrift Werbung und das Datum im Kopf.
Menünamen der Übersetzungen aus app/src/main/assets/i18n/*.tsv, Menüpfade mit „→“ wie auf den Seiten.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

NEU_DATUM = {
    "de": ("Stand: 27. November 2026", "Stand: {de}"),
    "en": ("Last updated: 27 November 2026", "Last updated: {en}"),
    "es": ("Última actualización: 27 de noviembre de 2026", "Última actualización: {es}"),
    "fr": ("Dernière mise à jour : 27 novembre 2026", "Dernière mise à jour : {fr}"),
    "it": ("Ultimo aggiornamento: 27 novembre 2026", "Ultimo aggiornamento: {it}"),
    "nl": ("Laatst bijgewerkt: 27 november 2026", "Laatst bijgewerkt: {nl}"),
    "pt": ("Última atualização: 27 de novembro de 2026", "Última atualização: {pt}"),
}
# Beim Anwenden auf das Release-Datum setzen.
DATUM = {"de": "30. November 2026", "en": "30 November 2026", "es": "30 de noviembre de 2026",
         "fr": "30 novembre 2026", "it": "30 novembre 2026", "nl": "30 november 2026", "pt": "30 de novembro de 2026"}

SEITE = {"de": "datenschutz/index.html", "en": "privacy/index.html", "es": "privacy/es/index.html",
         "fr": "privacy/fr/index.html", "it": "privacy/it/index.html", "nl": "privacy/nl/index.html",
         "pt": "privacy/pt/index.html"}

# Dateien-Satz: (alt, neu) – exakt so, wie er im HTML steht (de/en mit Zeilenumbrüchen)
DATEIEN = {
    "de": ("""Außer der Kamera für den Kassenzettel greift die App <strong>nicht</strong> auf Mikrofon,
      Standort, Kontakte, Bankkonten oder deine Dateien zu.""",
           """Außer der Kamera für den Kassenzettel greift die App <strong>nicht</strong> auf Mikrofon,
      Standort, Kontakte oder Bankkonten zu. Auf deine Dateien greift sie nur zu, wenn du selbst ein
      Foto für den Kassenzettel auswählst oder eine Sicherung speicherst oder lädst – und dann nur auf die eine
      Datei, die du dafür auswählst."""),
    "en": ("""Apart from the camera for receipts, the app does not use the microphone, location,
      contacts, bank accounts or your files, and it sends no crash reports or usage statistics.""",
           """Apart from the camera for receipts, the app does not use the microphone, location,
      contacts or bank accounts, and it sends no crash reports or usage statistics. It only touches
      your files when you pick a receipt photo or save or load a backup yourself – and then only the one file you pick for it."""),
    "es": ("la app no usa el micrófono, la ubicación, los contactos, las cuentas bancarias ni tus archivos, y no envía informes de errores ni estadísticas de uso.",
           "la app no usa el micrófono, la ubicación, los contactos ni las cuentas bancarias, y no envía informes de errores ni estadísticas de uso. Solo accede a tus archivos cuando tú mismo eliges una foto del ticket o guardas o cargas una copia, y entonces solo al archivo que eliges para ello."),
    "fr": ("l'appli n'utilise ni le micro, ni la localisation, ni les contacts, ni les comptes bancaires, ni tes fichiers, et n'envoie ni rapports d'erreur ni statistiques d'utilisation.",
           "l'appli n'utilise ni le micro, ni la localisation, ni les contacts, ni les comptes bancaires, et n'envoie ni rapports d'erreur ni statistiques d'utilisation. Elle n'accède à tes fichiers que lorsque tu choisis toi-même une photo de ticket ou enregistres ou charges une sauvegarde, et alors uniquement au fichier que tu choisis pour cela."),
    "it": ("l'app non usa microfono, posizione, contatti, conti bancari né i tuoi file, e non invia segnalazioni di errori né statistiche d'uso.",
           "l'app non usa microfono, posizione, contatti né conti bancari, e non invia segnalazioni di errori né statistiche d'uso. Accede ai tuoi file solo quando scegli tu una foto dello scontrino o salvi o carichi un backup, e in quel caso solo al file che scegli."),
    "nl": ("gebruikt de app geen microfoon, locatie, contacten, bankrekeningen of je bestanden, en ze verstuurt geen crashrapporten of gebruiksstatistieken.",
           "gebruikt de app geen microfoon, locatie, contacten of bankrekeningen, en ze verstuurt geen crashrapporten of gebruiksstatistieken. Je bestanden opent ze alleen als je zelf een foto van een bon kiest of een back-up opslaat of laadt, en dan alleen het ene bestand dat je daarvoor kiest."),
    "pt": ("o app não usa microfone, localização, contatos, contas bancárias nem seus arquivos, e não envia relatórios de erro nem estatísticas de uso.",
           "o app não usa microfone, localização, contatos nem contas bancárias, e não envia relatórios de erro nem estatísticas de uso. Ele só acessa seus arquivos quando você mesmo escolhe uma foto do recibo ou salva ou carrega um backup, e apenas o arquivo que você escolher para isso."),
}

ERSETZUNGEN = {
    "de": [
        # Kurzfassung
        ("""Einnahmen, Fixkosten,
        Ausgaben, Kategorien und Einstellungen speichert""",
         """Einnahmen, Fixkosten,
        Ausgaben, Kontostände, Kategorien und Einstellungen speichert"""),
        ("""kein Konto, keine Anmeldung und keinen eigenen Server.</p>""",
         """kein Konto, keine Anmeldung und keinen eigenen Server. Eine Kopie deiner Zahlen außerhalb des Handys
        gibt es nur, wenn du selbst eine Sicherung anlegst – als Datei dort, wo du sie hinlegst, oder auf Wunsch
        automatisch in deinem Google-Konto.</p>"""),
        # Was die App speichert
        ("""– falls angegeben – Bezeichnung, Kategorie und Notiz</li>""",
         """– falls angegeben – Bezeichnung und Kategorie. Notizen aus älteren App-Versionen bleiben am Eintrag erhalten.</li>
      <li>deine <strong>Kontostände</strong>, falls du welche einträgst, mit Betrag und Datum</li>"""),
        DATEIEN["de"],
        # Rechtsgrundlagen
        ("""(Einträge, Budget, Vorschläge, Kassenzettel lesen, Einstellungen):
        Art. 6 Abs. 1 lit. b DSGVO. Diese Daten verlassen dein Gerät nicht.</li>""",
         """(Einträge, Budget, Vorschläge, Kassenzettel lesen, Einstellungen, Sicherung):
        Art. 6 Abs. 1 lit. b DSGVO. Diese Daten bleiben auf deinem Gerät, außer du legst selbst eine
        Sicherung an.</li>"""),
        # Drittländer
        ("""Google kann Daten aus Werbung, Käufen und Bewertungen auch außerhalb der EU verarbeiten,""",
         """Google kann Daten aus Werbung, Käufen und Bewertungen sowie – wenn du sie einschaltest – die
      verschlüsselte Android-Sicherung auch außerhalb der EU verarbeiten,"""),
        # Speicherdauer
        ("""<li>Die App nimmt <strong>nicht</strong> an der automatischen Android-Sicherung in deinem
        Google-Konto teil. Deine Finanzen landen also auch auf diesem Weg nicht in einer Cloud —
        bei Deinstallation oder Gerätewechsel sind sie allerdings weg.</li>""",
         """<li>Die App nimmt an der automatischen Android-Sicherung in deinem Google-Konto <strong>nur teil, wenn du
        es einschaltest</strong> (Einstellungen → Sicherung → „Automatisch über Google“). Deine Finanzen landen also
        nicht von selbst in einer Cloud. Bei Deinstallation oder Gerätewechsel sind sie weg, außer du hast vorher eine
        Sicherung angelegt oder ziehst direkt von Handy zu Handy um.</li>
      <li>Eine <strong>Sicherungsdatei</strong> bleibt dort liegen, wo du sie gespeichert hast, bis du sie selbst löschst.
        Bei der automatischen Sicherung in deinem Google-Konto ersetzt jede neue Sicherung die vorige.</li>"""),
        # Deine Rechte
        ("""verschwindet mit der Deinstallation. Die Werbe-Einwilligung""",
         """verschwindet vom Gerät mit der Deinstallation. Sicherungsdateien, die du gespeichert hast, löschst du selbst an
      ihrem Speicherort. Die automatische Sicherung über Google schaltest du unter Einstellungen → Sicherung aus;
      eine dort schon gespeicherte Sicherung löschst du in deinem Google-Konto (siehe Abschnitt „Sicherung“) –
      allerdings nur zusammen mit der übrigen Sicherung deines Handys. Die Werbe-Einwilligung"""),
    ],
    "en": [
        ("""Income, fixed costs, expenses,
        categories and settings are stored""",
         """Income, fixed costs, expenses,
        account balances, categories and settings are stored"""),
        ("""and no server of our own.</p>""",
         """and no server of our own. A copy of your figures outside your phone only exists if you create a
        backup yourself – as a file wherever you put it, or, if you switch it on, automatically in your Google
        account.</p>"""),
        ("""— if given — label, category and note</li>""",
         """— if given — label and category. Notes from older app versions stay with their entry.</li>
      <li>your <strong>account balances</strong>, if you enter any, with amount and date</li>"""),
        DATEIEN["en"],
        # Rechtsgrundlagen: keine Funktionsliste auf der englischen Seite
        ("""Art. 6(1)(b) GDPR. This data never leaves your device.</li>""",
         """Art. 6(1)(b) GDPR. This data stays on your device unless you create a backup yourself.</li>"""),
        # Drittländer
        ("""Google may process data from ads, purchases and ratings outside the EU,""",
         """Google may process data from ads, purchases and ratings and – if you switch it on – the encrypted
      Android backup outside the EU,"""),
        # Speicherdauer: hier ein Absatz statt Liste
        ("""The app does <strong>not</strong> take part in Android's automatic backup to your
      Google account, so your finances do not end up in a cloud this way either — but they are gone
      after uninstalling or switching devices. Google keeps""",
         """The app <strong>only takes part in Android's automatic backup to your Google account if you
      switch it on</strong> (Settings → Backup → “Automatically via Google”), so your finances do not end up in
      a cloud on their own. They are gone after uninstalling or switching devices unless you created a backup
      first or move directly from phone to phone. A backup file stays where you saved it until you delete it
      yourself; with the automatic backup in your Google account, each new backup replaces the previous one.
      Google keeps"""),
        ("""of these directly on your device. You may lodge""",
         """of these directly on your device. Backup files you saved are yours to delete wherever you stored
      them. You switch off the automatic backup via Google under Settings → Backup; a backup already stored
      there can be deleted in your Google account (see “Backup” above) – but only together with the rest of your
      phone's backup. You may lodge"""),
    ],
    "es": [
        ("gastos fijos, gastos, categorías y ajustes se guardan",
         "gastos fijos, gastos, saldos de cuenta, categorías y ajustes se guardan"),
        ("ni inicio de sesión, ni servidor propio.</p>",
         "ni inicio de sesión, ni servidor propio. Solo existe una copia de tus cifras fuera del teléfono si tú mismo creas una copia de seguridad: como archivo donde tú lo pongas o, si la activas, automáticamente en tu cuenta de Google.</p>"),
        ("si los indicas, descripción, categoría y nota</li>",
         "si los indicas, descripción y categoría. Las notas de versiones anteriores de la app se conservan en su entrada.</li>\n"
         "      <li>tus <strong>saldos de cuenta</strong>, si introduces alguno, con importe y fecha</li>"),
        DATEIEN["es"],
        ("art. 6.1.b RGPD. Estos datos no salen de tu dispositivo.</li>",
         "art. 6.1.b RGPD. Estos datos se quedan en tu dispositivo, salvo que tú mismo crees una copia de seguridad.</li>"),
        ("Google puede tratar datos de anuncios, compras y valoraciones fuera de la UE",
         "Google puede tratar datos de anuncios, compras y valoraciones y, si la activas, la copia de seguridad cifrada de Android fuera de la UE"),
        ("La app <strong>no</strong> participa en la copia de seguridad automática de Android en tu cuenta de Google, así que tus finanzas tampoco llegan a la nube por esa vía; pero se pierden al desinstalar o cambiar de dispositivo.",
         "La app <strong>solo participa en la copia de seguridad automática de Android en tu cuenta de Google si la activas</strong> (Ajustes → Copia de seguridad → «Automática con Google»), así que tus finanzas no llegan por sí solas a la nube. Si desinstalas la app o cambias de dispositivo, se pierden, salvo que antes hayas creado una copia de seguridad o pases directamente de un teléfono a otro. Un archivo de copia se queda donde lo guardaste hasta que tú mismo lo borres; en la copia automática de tu cuenta de Google, cada copia nueva sustituye a la anterior."),
        ("los ejerces directamente en tu dispositivo.",
         "los ejerces directamente en tu dispositivo. Los archivos de copia que hayas guardado los borras tú mismo allí donde los guardaste. La copia automática con Google la desactivas en Ajustes → Copia de seguridad; una copia ya guardada allí la borras en tu cuenta de Google (ver «Copia de seguridad» más arriba), pero solo junto con el resto de la copia de seguridad de tu teléfono."),
    ],
    "fr": [
        ("charges fixes, dépenses, catégories et réglages sont enregistrés",
         "charges fixes, dépenses, soldes de compte, catégories et réglages sont enregistrés"),
        ("ni connexion, ni serveur propre.</p>",
         "ni connexion, ni serveur propre. Une copie de tes chiffres en dehors du téléphone n'existe que si tu crées toi-même une sauvegarde – sous forme de fichier là où tu le mets ou, si tu l'actives, automatiquement dans ton compte Google.</p>"),
        ("le cas échéant, description, catégorie et note</li>",
         "le cas échéant, description et catégorie. Les notes issues d'anciennes versions de l'appli restent attachées à leur entrée.</li>\n"
         "      <li>tes <strong>soldes de compte</strong>, si tu en saisis, avec montant et date</li>"),
        DATEIEN["fr"],
        ("point b) RGPD. Ces données ne quittent jamais ton appareil.</li>",
         "point b) RGPD. Ces données restent sur ton appareil, sauf si tu crées toi-même une sauvegarde.</li>"),
        ("Google peut traiter les données de publicité, d'achats et d'évaluations hors de l'UE",
         "Google peut traiter les données de publicité, d'achats et d'évaluations ainsi que, si tu l'actives, la sauvegarde Android chiffrée hors de l'UE"),
        ("L'appli ne participe <strong>pas</strong> à la sauvegarde automatique d'Android dans ton compte Google, tes finances n'arrivent donc pas non plus dans un cloud par ce biais ; mais elles sont perdues en cas de désinstallation ou de changement d'appareil.",
         "L'appli <strong>ne participe à la sauvegarde automatique d'Android dans ton compte Google que si tu l'actives</strong> (Réglages → Sauvegarde → « Automatique via Google »), tes finances n'arrivent donc pas d'elles-mêmes dans un cloud. Si tu désinstalles l'appli ou changes d'appareil, elles sont perdues, sauf si tu as créé une sauvegarde auparavant ou passes directement d'un téléphone à l'autre. Un fichier de sauvegarde reste là où tu l'as enregistré jusqu'à ce que tu le supprimes toi-même ; pour la sauvegarde automatique dans ton compte Google, chaque nouvelle sauvegarde remplace la précédente."),
        ("tu exerces la plupart de ces droits directement sur ton appareil.",
         "tu exerces la plupart de ces droits directement sur ton appareil. Les fichiers de sauvegarde que tu as enregistrés, c'est toi qui les supprimes à l'endroit où tu les as stockés. La sauvegarde automatique via Google se désactive dans Réglages → Sauvegarde ; une sauvegarde déjà enregistrée se supprime dans ton compte Google (voir « Sauvegarde » plus haut), mais uniquement avec le reste de la sauvegarde de ton téléphone."),
    ],
    "it": [
        ("spese fisse, spese, categorie e impostazioni sono salvate",
         "spese fisse, spese, saldi dei conti, categorie e impostazioni sono salvate"),
        ("accesso né server proprio.</p>",
         "accesso né server proprio. Una copia dei tuoi numeri fuori dal telefono esiste solo se crei tu stesso un backup: come file dove lo metti tu oppure, se lo attivi, automaticamente nel tuo account Google.</p>"),
        ("se indicati, descrizione, categoria e nota</li>",
         "se indicati, descrizione e categoria. Le note delle versioni precedenti dell'app restano nella rispettiva voce.</li>\n"
         "      <li>i tuoi <strong>saldi dei conti</strong>, se ne inserisci, con importo e data</li>"),
        DATEIEN["it"],
        ("lett. b GDPR. Questi dati non lasciano il dispositivo.</li>",
         "lett. b GDPR. Questi dati restano sul dispositivo, a meno che tu stesso non crei un backup.</li>"),
        ("Google può trattare dati di pubblicità, acquisti e valutazioni fuori dall'UE",
         "Google può trattare dati di pubblicità, acquisti e valutazioni e, se lo attivi, il backup Android cifrato fuori dall'UE"),
        ("L'app <strong>non</strong> partecipa al backup automatico di Android sul tuo account Google, quindi le tue finanze non finiscono nel cloud nemmeno così; però vanno perse se disinstalli o cambi dispositivo.",
         "L'app <strong>partecipa al backup automatico di Android sul tuo account Google solo se lo attivi</strong> (Impostazioni → Backup → «Automatico con Google»), quindi le tue finanze non finiscono da sole nel cloud. Se disinstalli l'app o cambi dispositivo vanno perse, a meno che prima tu abbia creato un backup o passi direttamente da un telefono all'altro. Un file di backup resta dove l'hai salvato finché non lo elimini tu stesso; nel backup automatico sul tuo account Google ogni nuovo backup sostituisce il precedente."),
        ("eserciti la maggior parte di questi diritti direttamente sul dispositivo.",
         "eserciti la maggior parte di questi diritti direttamente sul dispositivo. I file di backup che hai salvato li elimini tu stesso dove li hai memorizzati. Il backup automatico con Google lo disattivi in Impostazioni → Backup; un backup già salvato lì lo elimini nel tuo account Google (vedi «Backup» sopra), ma solo insieme al resto del backup del telefono."),
    ],
    "nl": [
        ("vaste lasten, uitgaven, categorieën en instellingen worden",
         "vaste lasten, uitgaven, rekeningsaldi, categorieën en instellingen worden"),
        ("geen aanmelding en geen eigen server.</p>",
         "geen aanmelding en geen eigen server. Een kopie van je cijfers buiten je telefoon bestaat alleen als je zelf een back-up maakt – als bestand op de plek waar jij het neerzet of, als je dat inschakelt, automatisch in je Google-account.</p>"),
        ("indien ingevuld, omschrijving, categorie en notitie</li>",
         "indien ingevuld, omschrijving en categorie. Notities uit oudere versies van de app blijven bij hun item bewaard.</li>\n"
         "      <li>je <strong>rekeningsaldi</strong>, als je die invoert, met bedrag en datum</li>"),
        DATEIEN["nl"],
        ("onder b AVG. Deze gegevens verlaten je apparaat niet.</li>",
         "onder b AVG. Deze gegevens blijven op je apparaat, tenzij je zelf een back-up maakt.</li>"),
        ("Google kan gegevens van advertenties, aankopen en beoordelingen buiten de EU verwerken",
         "Google kan gegevens van advertenties, aankopen en beoordelingen en, als je die inschakelt, de versleutelde Android-back-up buiten de EU verwerken"),
        ("De app doet <strong>niet</strong> mee aan de automatische Android-back-up naar je Google-account, dus ook zo komen je financiën niet in een cloud; maar ze zijn weg na verwijderen of een nieuw apparaat.",
         "De app doet <strong>alleen mee aan de automatische Android-back-up naar je Google-account als je die inschakelt</strong> (Instellingen → Back-up → ‘Automatisch via Google’), dus je financiën komen niet vanzelf in een cloud. Na verwijderen of bij een nieuw apparaat zijn ze weg, tenzij je vooraf een back-up hebt gemaakt of direct van telefoon naar telefoon overzet. Een back-upbestand blijft staan waar je het hebt opgeslagen, totdat je het zelf verwijdert; bij de automatische back-up in je Google-account vervangt elke nieuwe back-up de vorige."),
        ("oefen je de meeste rechten direct op je apparaat uit.",
         "oefen je de meeste rechten direct op je apparaat uit. Back-upbestanden die je hebt opgeslagen, verwijder je zelf op de plek waar je ze bewaart. De automatische back-up via Google zet je uit via Instellingen → Back-up; een daar al opgeslagen back-up verwijder je in je Google-account (zie ‘Back-up’ hierboven), maar alleen samen met de rest van de back-up van je telefoon."),
    ],
    "pt": [
        ("custos fixos, gastos, categorias e ajustes ficam salvos",
         "custos fixos, gastos, saldos de conta, categorias e ajustes ficam salvos"),
        ("Não há conta, login nem servidor próprio.</p>",
         "Não há conta, login nem servidor próprio. Uma cópia dos seus números fora do telefone só existe se você mesmo criar um backup – como arquivo onde você o colocar ou, se você ativar, automaticamente na sua conta Google.</p>"),
        ("se informados, descrição, categoria e nota</li>",
         "se informados, descrição e categoria. Notas de versões anteriores do app continuam no respectivo item.</li>\n"
         "      <li>seus <strong>saldos de conta</strong>, se você registrar algum, com valor e data</li>"),
        DATEIEN["pt"],
        ("al. b do RGPD. Esses dados não saem do seu dispositivo.</li>",
         "al. b do RGPD. Esses dados ficam no seu dispositivo, a menos que você mesmo crie um backup.</li>"),
        ("O Google pode tratar dados de anúncios, compras e avaliações fora da UE",
         "O Google pode tratar dados de anúncios, compras e avaliações e, se você ativar, o backup criptografado do Android fora da UE"),
        ("O app <strong>não</strong> participa do backup automático do Android na sua conta Google, então suas finanças também não vão para a nuvem por esse caminho; mas se perdem ao desinstalar ou trocar de dispositivo.",
         "O app <strong>só participa do backup automático do Android na sua conta Google se você ativar</strong> (Ajustes → Backup → “Automático pelo Google”), então suas finanças não vão sozinhas para a nuvem. Se você desinstalar o app ou trocar de dispositivo, elas se perdem, a menos que você tenha criado um backup antes ou passe os dados diretamente de um telefone para o outro. Um arquivo de backup fica onde você o salvou até você mesmo apagá-lo; no backup automático na sua conta Google, cada novo backup substitui o anterior."),
        ("a maioria desses direitos é exercida diretamente no seu dispositivo.",
         "a maioria desses direitos é exercida diretamente no seu dispositivo. Arquivos de backup que você salvou são apagados por você mesmo no local onde os guardou. O backup automático pelo Google você desativa em Ajustes → Backup; um backup já salvo lá pode ser apagado na sua conta Google (veja “Backup” acima), mas só junto com o restante do backup do seu telefone."),
    ],
}

# Neuer Abschnitt vor der Werbe-Überschrift
WERBUNG_H2 = {"de": "<h2>Werbung</h2>", "en": "<h2>Advertising</h2>", "es": "<h2>Publicidad</h2>",
              "fr": "<h2>Publicité</h2>", "it": "<h2>Pubblicità</h2>", "nl": "<h2>Advertenties</h2>",
              "pt": "<h2>Publicidade</h2>"}
ABSCHNITT = {
    "de": """<h3>Sicherung</h3>
    <p>Unter Einstellungen → Sicherung kannst du mit „Sicherung speichern“ eine Sicherung als Datei anlegen. Die App schreibt dann deine Einnahmen,
      Fixkosten, Einträge und Kontostände sowie Budgetbeginn und Überträge in eine Datei. Sprache, Währung und
      deine Kategorienliste gehören nicht dazu. Wohin die Datei kommt, wählst du selbst in der Dateiauswahl von
      Android – zum Beispiel in die Downloads oder in einen Cloud-Speicher wie Google Drive.
      <strong>Sicherungen erstellst du selbst; die Datei liegt nur dort, wo du sie speicherst.</strong> Die App
      schickt sie weder an uns noch an andere. Legst du sie in einem Cloud-Speicher ab, gelten dafür die
      Bedingungen und Datenschutzregeln dieses Anbieters. Die Datei ist nicht verschlüsselt: Wer sie öffnen kann,
      kann deine Zahlen lesen. Sie bleibt liegen, bis du sie selbst löschst – auch wenn du die App deinstallierst.</p>
    <p>Mit „Sicherung laden“ liest die App eine Sicherungsdatei ein, die du auswählst. Nach einer Rückfrage
      ersetzt sie damit deine bisherigen Einnahmen, Fixkosten, Einträge, Kontostände, Budgetbeginn und Überträge.</p>
    <p><strong>Automatisch über Google:</strong> Schaltest du im selben Menü „Automatisch über Google“ ein, nutzt die
      App die Sicherung von Android. Ab Werk ist der Schalter aus. Ist er an, sichert Android die App-Daten etwa einmal
      am Tag in dein Google-Konto, in einen privaten Bereich von Google Drive. Jede neue Sicherung ersetzt die vorige.
      Richtest du ein neues Handy mit demselben Google-Konto ein oder installierst du die App neu, spielt Android die Daten beim Installieren der App
      zurück. Mitgesichert werden deine Einnahmen, Fixkosten, Einträge, Kontostände, Budgetbeginn und Überträge, deine
      Kategorienliste, was du beim Monatsabschluss schon erledigt hast, welche Hinweise du schon gesehen hast, die
      Wörter, die sich die App von deinen Kassenzetteln gemerkt hat, sowie Sprache, Währung und deine übrigen Einstellungen in der App. Nicht dabei sind die
      Daten der Werbung, der Kaufstatus, Entwürfe und die Bewertungsbitte.</p>
    <p>Die App lässt diese Sicherung nur zu, wenn Android sie <strong>Ende-zu-Ende verschlüsselt</strong> – mit der
      PIN, dem Muster oder dem Passwort deiner Displaysperre (ab Android 9). Hat dein Handy keine Displaysperre, geht
      nichts in dein Google-Konto. Außerdem muss die Sicherung in den Android-Einstellungen eingeschaltet sein.
      <strong>Wir erhalten davon nichts.</strong> Anbieter der Sicherung ist Google; es gelten die Bedingungen und die
      <a href="https://policies.google.com/privacy?hl=de" rel="nofollow noopener">Datenschutzerklärung von Google</a>.
      Ausschalten kannst du sie jederzeit im selben Menü. Eine schon gespeicherte Sicherung verwaltest du in deinem
      Google-Konto unter <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Google löscht dort nur alles zusammen –
      also die Sicherung des ganzen Handys, nicht nur die dieser App.</p>
    <p>Richtest du ein neues Handy mit der Übertragungsfunktion von Android direkt vom alten aus ein (per Kabel oder
      Funk, ab Android 9), kommen die Daten der App dabei mit – auch bei ausgeschaltetem Schalter und ohne Umweg über eine Cloud.</p>

    """,
    "en": """<h3>Backup</h3>
    <p>Under Settings → Backup you can create a backup file with “Save backup”. The app then writes your income, fixed costs, entries and
      account balances, plus your budget start day and carry-overs, to a file. Language, currency and your list
      of categories are not included. You choose where the file goes in Android's file picker – for example
      Downloads or a cloud storage service such as Google Drive.
      <strong>You create backups yourself; the file is stored only where you save it.</strong> The app does not
      send it to us or anyone else. If you keep it in a cloud storage service, that provider's terms and privacy
      rules apply to it. The file is not encrypted: anyone who can open it can read your figures. It stays where
      it is until you delete it yourself – even if you uninstall the app.</p>
    <p>With “Load backup” the app reads a backup file you pick. After asking you, it replaces your current
      income, fixed costs, entries, account balances, budget start day and carry-overs with it.</p>
    <p><strong>Automatically via Google:</strong> If you switch on “Automatically via Google” in the same menu, the
      app uses Android's own backup. The switch is off by default. While it is on, Android backs up the app data
      about once a day to your Google account, in a private area of Google Drive. Each new backup replaces the
      previous one. If you set up a new phone with the same Google account or reinstall the app, Android restores the data when the app is
      installed. The backup includes your income, fixed costs, entries, account balances, budget start day and
      carry-overs, your list of categories, what you have already done in the month-end review, which tips you have
      already seen, the words the app has remembered from your receipts, and your language, currency and other in-app settings. Ad data,
      purchase status, drafts and the rating request are not included.</p>
    <p>The app only allows this backup if Android <strong>encrypts it end to end</strong> – with the PIN, pattern or
      password of your screen lock (Android 9 and later). If your phone has no screen lock, nothing goes to your
      Google account. Backup must also be switched on in the Android settings. <strong>We receive none of
      it.</strong> The backup is provided by Google; Google's terms and
      <a href="https://policies.google.com/privacy" rel="nofollow noopener">Privacy Policy</a> apply. You can switch
      it off at any time in the same menu. You manage a backup that is already stored in your Google account at
      <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Google only deletes everything together there – the backup of
      your whole phone, not just this app's.</p>
    <p>If you set up a new phone directly from your old one using Android's transfer feature (by cable or
      wirelessly, Android 9 and later), the app's data comes along – even if the switch is off, and without going through a cloud.</p>

    """,
    "es": """<h3>Copia de seguridad</h3>
    <p>En Ajustes → Copia de seguridad puedes guardar una copia en un archivo con «Guardar copia». La app escribe entonces tus ingresos, gastos fijos, entradas y saldos de cuenta, además del inicio del presupuesto y los arrastres, en un archivo. El idioma, la moneda y tu lista de categorías no se incluyen. Dónde se guarda el archivo lo eliges tú en el selector de archivos de Android, por ejemplo en Descargas o en un almacenamiento en la nube como Google Drive. <strong>Las copias las creas tú; el archivo solo está donde tú lo guardas.</strong> La app no nos lo envía ni a nosotros ni a nadie. Si lo guardas en un almacenamiento en la nube, se aplican las condiciones y normas de privacidad de ese proveedor. El archivo no está cifrado: quien pueda abrirlo puede leer tus cifras. Se queda donde está hasta que tú mismo lo borres, aunque desinstales la app.</p>
    <p>Con «Cargar copia», la app lee un archivo de copia que tú eliges. Tras preguntarte, sustituye con él tus ingresos, gastos fijos, entradas, saldos de cuenta, inicio del presupuesto y arrastres actuales.</p>
    <p><strong>Automática con Google:</strong> si activas «Automática con Google» en el mismo menú, la app usa la copia de seguridad de Android. De fábrica está desactivada. Mientras está activada, Android guarda los datos de la app aproximadamente una vez al día en tu cuenta de Google, en una zona privada de Google Drive. Cada copia nueva sustituye a la anterior. Si configuras un teléfono nuevo con la misma cuenta de Google o reinstalas la app, Android restaura los datos al instalar la app. Se incluyen tus ingresos, gastos fijos, entradas, saldos de cuenta, inicio del presupuesto y arrastres, tu lista de categorías, lo que ya hiciste en el cierre de mes, los consejos que ya viste, las palabras que la app recuerda de tus tickets, y el idioma, la moneda y tus demás ajustes de la app. No se incluyen los datos de publicidad, el estado de compra, los borradores ni la solicitud de valoración.</p>
    <p>La app solo permite esta copia si Android la <strong>cifra de extremo a extremo</strong>, con el PIN, el patrón o la contraseña del bloqueo de pantalla (a partir de Android 9). Si tu teléfono no tiene bloqueo de pantalla, no se envía nada a tu cuenta de Google. Además, la copia de seguridad tiene que estar activada en los ajustes de Android. <strong>Nosotros no recibimos nada.</strong> El proveedor de la copia es Google; se aplican sus condiciones y su <a href="https://policies.google.com/privacy?hl=es" rel="nofollow noopener">política de privacidad</a>. Puedes desactivarla en cualquier momento en el mismo menú. Una copia ya guardada la gestionas en tu cuenta de Google, en <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Allí Google solo borra todo junto, es decir, la copia de todo el teléfono, no solo la de esta app.</p>
    <p>Si configuras un teléfono nuevo directamente desde el antiguo con la función de transferencia de Android (por cable o de forma inalámbrica, a partir de Android 9), los datos de la app pasan con él, aunque el interruptor esté desactivado y sin pasar por ninguna nube.</p>

    """,
    "fr": """<h3>Sauvegarde</h3>
    <p>Dans Réglages → Sauvegarde, tu peux enregistrer une sauvegarde dans un fichier avec « Enregistrer une sauvegarde ». L'appli écrit alors tes revenus, charges fixes, entrées et soldes de compte, ainsi que le début du budget et les reports, dans un fichier. La langue, la devise et ta liste de catégories n'en font pas partie. L'emplacement du fichier, tu le choisis toi-même dans le sélecteur de fichiers d'Android – par exemple Téléchargements ou un stockage en ligne comme Google Drive. <strong>Les sauvegardes, c'est toi qui les crées ; le fichier se trouve uniquement là où tu l'enregistres.</strong> L'appli ne l'envoie ni à nous ni à personne d'autre. Si tu le places dans un stockage en ligne, ce sont les conditions et les règles de confidentialité de ce fournisseur qui s'appliquent. Le fichier n'est pas chiffré : quiconque peut l'ouvrir peut lire tes chiffres. Il reste là où il est jusqu'à ce que tu le supprimes toi-même – même si tu désinstalles l'appli.</p>
    <p>Avec « Charger une sauvegarde », l'appli lit un fichier de sauvegarde que tu choisis. Après te l'avoir demandé, elle remplace par son contenu tes revenus, charges fixes, entrées, soldes de compte, début du budget et reports actuels.</p>
    <p><strong>Automatique via Google :</strong> si tu actives « Automatique via Google » dans le même menu, l'appli utilise la sauvegarde d'Android. Par défaut, l'option est désactivée. Tant qu'elle est activée, Android sauvegarde les données de l'appli environ une fois par jour dans ton compte Google, dans un espace privé de Google Drive. Chaque nouvelle sauvegarde remplace la précédente. Si tu configures un nouveau téléphone avec le même compte Google ou réinstalles l'appli, Android restaure les données lors de l'installation de l'appli. La sauvegarde comprend tes revenus, charges fixes, entrées, soldes de compte, début du budget et reports, ta liste de catégories, ce que tu as déjà fait lors de la clôture du mois, les conseils déjà vus, les mots que l'appli a retenus de tes tickets, ainsi que la langue, la devise et tes autres réglages de l'appli. Les données publicitaires, le statut d'achat, les brouillons et la demande d'évaluation n'en font pas partie.</p>
    <p>L'appli n'autorise cette sauvegarde que si Android la <strong>chiffre de bout en bout</strong>, avec le code PIN, le schéma ou le mot de passe de ton verrouillage d'écran (à partir d'Android 9). Si ton téléphone n'a pas de verrouillage d'écran, rien n'est envoyé dans ton compte Google. La sauvegarde doit en outre être activée dans les réglages d'Android. <strong>Nous n'en recevons rien.</strong> Le fournisseur de la sauvegarde est Google ; ses conditions et ses <a href="https://policies.google.com/privacy?hl=fr" rel="nofollow noopener">règles de confidentialité</a> s'appliquent. Tu peux la désactiver à tout moment dans le même menu. Une sauvegarde déjà enregistrée se gère dans ton compte Google, à l'adresse <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Google n'y supprime que tout à la fois – la sauvegarde de tout le téléphone, pas seulement celle de cette appli.</p>
    <p>Si tu configures un nouveau téléphone directement à partir de l'ancien avec la fonction de transfert d'Android (par câble ou sans fil, à partir d'Android 9), les données de l'appli suivent – même si l'option est désactivée et sans passer par un cloud.</p>

    """,
    "it": """<h3>Backup</h3>
    <p>In Impostazioni → Backup puoi salvare un backup in un file con «Salva backup». L'app scrive allora in un file entrate, spese fisse, voci e saldi dei conti, oltre all'inizio del budget e ai riporti. Lingua, valuta ed elenco delle categorie non ne fanno parte. Dove salvare il file lo scegli tu nel selettore di file di Android, ad esempio in Download o in uno spazio cloud come Google Drive. <strong>I backup li crei tu; il file si trova solo dove lo salvi.</strong> L'app non lo invia né a noi né ad altri. Se lo salvi in uno spazio cloud, valgono le condizioni e le regole sulla privacy di quel fornitore. Il file non è cifrato: chi può aprirlo può leggere i tuoi numeri. Resta dove si trova finché non lo elimini tu stesso, anche se disinstalli l'app.</p>
    <p>Con «Carica backup» l'app legge un file di backup scelto da te. Dopo avertelo chiesto, sostituisce con esso entrate, spese fisse, voci, saldi dei conti, inizio del budget e riporti attuali.</p>
    <p><strong>Automatico con Google:</strong> se nello stesso menu attivi «Automatico con Google», l'app usa il backup di Android. Di serie l'opzione è disattivata. Finché è attiva, Android salva i dati dell'app circa una volta al giorno nel tuo account Google, in un'area privata di Google Drive. Ogni nuovo backup sostituisce il precedente. Se configuri un nuovo telefono con lo stesso account Google o reinstalli l'app, Android ripristina i dati quando installi l'app. Il backup comprende entrate, spese fisse, voci, saldi dei conti, inizio del budget e riporti, l'elenco delle categorie, ciò che hai già fatto nella chiusura del mese, i suggerimenti già visti, le parole che l'app ha memorizzato dai tuoi scontrini, oltre a lingua, valuta e alle altre impostazioni dell'app. Non ne fanno parte i dati della pubblicità, lo stato dell'acquisto, le bozze e la richiesta di valutazione.</p>
    <p>L'app consente questo backup solo se Android lo <strong>cifra end-to-end</strong>, con il PIN, la sequenza o la password del blocco schermo (da Android 9). Se il telefono non ha un blocco schermo, nel tuo account Google non va nulla. Inoltre il backup deve essere attivo nelle impostazioni di Android. <strong>Noi non riceviamo nulla.</strong> Il fornitore del backup è Google; valgono le sue condizioni e la sua <a href="https://policies.google.com/privacy?hl=it" rel="nofollow noopener">informativa sulla privacy</a>. Puoi disattivarlo in qualsiasi momento nello stesso menu. Un backup già salvato lo gestisci nel tuo account Google, su <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Lì Google elimina solo tutto insieme, cioè il backup dell'intero telefono, non solo quello di questa app.</p>
    <p>Se configuri un nuovo telefono direttamente da quello vecchio con la funzione di trasferimento di Android (via cavo o senza fili, da Android 9), i dati dell'app vengono trasferiti anche loro, anche se l'opzione è disattivata e senza passare da un cloud.</p>

    """,
    "nl": """<h3>Back-up</h3>
    <p>Onder Instellingen → Back-up kun je met ‘Back-up opslaan’ een back-up als bestand opslaan. De app schrijft dan je inkomsten, vaste lasten, items en rekeningsaldi, plus het begin van het budget en de overdrachten, naar een bestand. Taal, valuta en je lijst met categorieën horen daar niet bij. Waar het bestand terechtkomt, kies je zelf in de bestandskiezer van Android – bijvoorbeeld in Downloads of in een cloudopslag zoals Google Drive. <strong>Back-ups maak je zelf; het bestand staat alleen waar jij het opslaat.</strong> De app stuurt het niet naar ons en ook niet naar anderen. Bewaar je het in een cloudopslag, dan gelden daarvoor de voorwaarden en privacyregels van die aanbieder. Het bestand is niet versleuteld: wie het kan openen, kan je cijfers lezen. Het blijft staan tot je het zelf verwijdert – ook als je de app verwijdert.</p>
    <p>Met ‘Back-up laden’ leest de app een back-upbestand dat jij kiest. Na een controlevraag vervangt ze daarmee je huidige inkomsten, vaste lasten, items, rekeningsaldi, het begin van het budget en de overdrachten.</p>
    <p><strong>Automatisch via Google:</strong> zet je in hetzelfde menu ‘Automatisch via Google’ aan, dan gebruikt de app de back-up van Android. Standaard staat de schakelaar uit. Zolang hij aan staat, maakt Android ongeveer één keer per dag een back-up van de app-gegevens in je Google-account, in een privégedeelte van Google Drive. Elke nieuwe back-up vervangt de vorige. Stel je een nieuwe telefoon in met hetzelfde Google-account of installeer je de app opnieuw, dan zet Android de gegevens terug bij het installeren van de app. In de back-up zitten je inkomsten, vaste lasten, items, rekeningsaldi, het begin van het budget en de overdrachten, je lijst met categorieën, wat je bij de maandafsluiting al hebt gedaan, welke tips je al hebt gezien, de woorden die de app van je bonnen heeft onthouden, en je taal, valuta en overige instellingen in de app. Advertentiegegevens, de aankoopstatus, concepten en het beoordelingsverzoek horen er niet bij.</p>
    <p>De app laat deze back-up alleen toe als Android hem <strong>end-to-end versleutelt</strong>, met de pincode, het patroon of het wachtwoord van je schermvergrendeling (vanaf Android 9). Heeft je telefoon geen schermvergrendeling, dan gaat er niets naar je Google-account. Bovendien moet de back-up in de Android-instellingen aan staan. <strong>Wij ontvangen daar niets van.</strong> Aanbieder van de back-up is Google; de voorwaarden en het <a href="https://policies.google.com/privacy?hl=nl" rel="nofollow noopener">privacybeleid van Google</a> zijn van toepassing. Je kunt hem altijd uitzetten in hetzelfde menu. Een al opgeslagen back-up beheer je in je Google-account op <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Google verwijdert daar alleen alles samen – dus de back-up van je hele telefoon, niet alleen die van deze app.</p>
    <p>Stel je een nieuwe telefoon direct vanaf je oude in met de overzetfunctie van Android (via kabel of draadloos, vanaf Android 9), dan komen de gegevens van de app mee – ook als de schakelaar uit staat en zonder omweg via een cloud.</p>

    """,
    "pt": """<h3>Backup</h3>
    <p>Em Ajustes → Backup você pode salvar um backup em um arquivo com “Salvar backup”. O app grava então sua renda, custos fixos, itens e saldos de conta, além do início do orçamento e dos transportes, em um arquivo. Idioma, moeda e sua lista de categorias não fazem parte dele. Onde o arquivo fica, você escolhe no seletor de arquivos do Android – por exemplo em Downloads ou em um armazenamento em nuvem como o Google Drive. <strong>Os backups são criados por você; o arquivo fica só onde você o salvar.</strong> O app não o envia para nós nem para ninguém. Se você o guardar em um armazenamento em nuvem, valem os termos e as regras de privacidade desse provedor. O arquivo não é criptografado: quem conseguir abri-lo pode ler seus números. Ele continua onde está até você mesmo apagá-lo – mesmo que você desinstale o app.</p>
    <p>Com “Carregar backup”, o app lê um arquivo de backup escolhido por você. Depois de perguntar, o app usa esse arquivo para substituir sua renda, custos fixos, itens, saldos de conta, início do orçamento e transportes atuais.</p>
    <p><strong>Automático pelo Google:</strong> se você ativar “Automático pelo Google” no mesmo menu, o app usa o backup do Android. Por padrão, a opção vem desativada. Enquanto ela estiver ativada, o Android faz backup dos dados do app cerca de uma vez por dia na sua conta Google, em uma área privada do Google Drive. Cada novo backup substitui o anterior. Se você configurar um telefone novo com a mesma conta Google ou reinstalar o app, o Android restaura os dados ao instalar o app. O backup inclui sua renda, custos fixos, itens, saldos de conta, início do orçamento e transportes, sua lista de categorias, o que você já fez no fechamento do mês, as dicas que você já viu, as palavras que o app memorizou dos seus recibos, além do idioma, da moeda e dos seus outros ajustes do app. Não fazem parte dele os dados de publicidade, o status de compra, os rascunhos e o pedido de avaliação.</p>
    <p>O app só permite esse backup se o Android o <strong>criptografar de ponta a ponta</strong>, com o PIN, o padrão ou a senha do bloqueio de tela (a partir do Android 9). Se o seu telefone não tiver bloqueio de tela, nada vai para a sua conta Google. Além disso, o backup precisa estar ativado nos ajustes do Android. <strong>Nós não recebemos nada disso.</strong> O provedor do backup é o Google; valem os termos e a <a href="https://policies.google.com/privacy?hl=pt-BR" rel="nofollow noopener">Política de Privacidade do Google</a>. Você pode desativá-lo a qualquer momento no mesmo menu. Um backup já salvo você gerencia na sua conta Google, em <a href="https://myaccount.google.com/dashboard/android" rel="nofollow noopener">myaccount.google.com/dashboard/android</a>. Lá o Google só apaga tudo junto – ou seja, o backup do telefone inteiro, não só o deste app.</p>
    <p>Se você configurar um telefone novo diretamente a partir do antigo com a função de transferência do Android (por cabo ou sem fio, a partir do Android 9), os dados do app vão junto – mesmo com a opção desativada e sem passar por nenhuma nuvem.</p>

    """,
}

# Fable-Zweitprüfung 30.11.2026: der fette Einstieg der Kurzfassung war absolut („verlassen nicht“)
KURZ_EINSTIEG = {
    "de": ("<p><strong>Deine Finanzen verlassen dein Gerät nicht.</strong>", "<p><strong>Deine Finanzen verlassen dein Gerät nicht von selbst.</strong>"),
    "en": ("<p><strong>Your finances never leave your device.</strong>", "<p><strong>Your finances never leave your device on their own.</strong>"),
    "es": ("<p><strong>Tus finanzas nunca salen de tu dispositivo.</strong>", "<p><strong>Tus finanzas nunca salen de tu dispositivo por sí solas.</strong>"),
    "fr": ("<p><strong>Tes finances ne quittent jamais ton appareil.</strong>", "<p><strong>Tes finances ne quittent jamais ton appareil d'elles-mêmes.</strong>"),
    "it": ("<p><strong>Le tue finanze non lasciano mai il dispositivo.</strong>", "<p><strong>Le tue finanze non lasciano mai il dispositivo da sole.</strong>"),
    "nl": ("<p><strong>Je financiën verlaten je apparaat nooit.</strong>", "<p><strong>Je financiën verlaten je apparaat nooit vanzelf.</strong>"),
    "pt": ("<p><strong>Suas finanças nunca saem do seu dispositivo.</strong>", "<p><strong>Suas finanças nunca saem do seu dispositivo sozinhas.</strong>"),
}
for _c, _paar in KURZ_EINSTIEG.items():
    ERSETZUNGEN[_c].append(_paar)

# Fable-Prüfung 30.11.2026 (Empfehlung 4): die gemerkten Kassenzettel-Köpfe gehen mit der Android-Sicherung mit
KASSENZETTEL = {
    "de": ("um ihn beim nächsten Mal wiederzuerkennen.",
           "um ihn beim nächsten Mal wiederzuerkennen (sie gehen höchstens in deine eigene Android-Sicherung mit, siehe „Sicherung“)."),
    "en": ("to recognise it next time.",
           "to recognise it next time (they only ever go into your own Android backup, see “Backup”)."),
    "es": ("para reconocerlo la próxima vez.",
           "para reconocerlo la próxima vez (como mucho van en tu propia copia de seguridad de Android, ver «Copia de seguridad»)."),
    "fr": ("pour le reconnaître la prochaine fois.",
           "pour le reconnaître la prochaine fois (ils ne vont tout au plus que dans ta propre sauvegarde Android, voir « Sauvegarde »)."),
    "it": ("per riconoscerlo la volta successiva.",
           "per riconoscerlo la volta successiva (finiscono al massimo nel tuo backup Android, vedi «Backup»)."),
    "nl": ("om die de volgende keer te herkennen.",
           "om die de volgende keer te herkennen (ze gaan hooguit mee in je eigen Android-back-up, zie ‘Back-up’)."),
    "pt": ("para reconhecê-lo da próxima vez.",
           "para reconhecê-lo da próxima vez (elas vão no máximo para o seu próprio backup do Android, veja “Backup”)."),
}
for _c, _paar in KASSENZETTEL.items():
    ERSETZUNGEN[_c].append(_paar)


def main(anwenden: bool) -> None:
    for code, pfad in SEITE.items():
        f = ROOT / pfad
        t = f.read_text(encoding="utf-8")
        kopf = "<h3>" + ABSCHNITT[code].split("<h3>")[1].split("</h3>")[0] + "</h3>"
        if kopf in t:
            print(code, "schon drin"); continue
        for nr, (alt, neu) in enumerate(ERSETZUNGEN[code], 1):
            assert t.count(alt) == 1, (code, nr, t.count(alt), alt[:60])
            t = t.replace(alt, neu)
        assert t.count(WERBUNG_H2[code]) == 1, (code, "Werbung")
        t = t.replace(WERBUNG_H2[code], ABSCHNITT[code] + WERBUNG_H2[code])
        alt, neu = NEU_DATUM[code]
        assert t.count(alt) == 1, (code, "Datum")
        t = t.replace(alt, neu.format(**DATUM))
        if anwenden:
            f.write_text(t, encoding="utf-8")
        print(code, "geändert" if anwenden else "passt (Trockenlauf)")


if __name__ == "__main__":
    main(len(sys.argv) > 1 and sys.argv[1] == "anwenden")
