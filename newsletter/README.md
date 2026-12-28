# App-News: Freischalten

Entwurf vom 28.12.2026. Die Seite `/news/` ist fertig, die Anmeldung ist zu
(`FORM_URL` in `public/news/index.html` ist leer), bis diese Schritte erledigt sind.

1. **Brevo, Liste:** neue Liste „App-News“. Nicht die Liste „Project P.E.T. News“
   nehmen: Wer dort zugesagt hat, hat nur P.E.T.-Neuigkeiten erlaubt.
2. **Brevo, Kontaktattribut:** `SOURCE` (Text), sagt, von welcher App-Seite jemand kam.
3. **Brevo, Templates:** `app-news-doi-en.html` und `app-news-doi-de.html` anlegen
   (HTML einfügen), beide mit dem Tag `optin`.
   Betreff EN: `Felix Helleckes apps: please confirm your e-mail`
   Betreff DE: `Apps von Felix Helleckes: Bitte bestätige deine E-Mail`
4. **Brevo, Formular:** Felder `EMAIL`, `OPT_IN` (Pflicht), `SOURCE` (versteckt),
   Liste „App-News“, Double-Opt-in mit dem Template. Ein Formular kennt nur EIN
   Template. Für den Anfang das englische nehmen.
   Danach-Seite: `https://felix-helleckes.github.io/news/check-mail/`
   Bestätigt-Seite: `https://felix-helleckes.github.io/news/confirmed/`
5. **Seite:** Adresse aus „Teilen → Einfaches HTML“ (`action="…"`) in `FORM_URL`
   eintragen und die Zeile `<meta name="robots" …>` löschen, `/news/` in
   `public/sitemap.xml` aufnehmen.
6. **Probe:** einmal selbst anmelden, Mail und Klick prüfen, wieder abmelden.
7. **Links auf den App-Websites:** `https://felix-helleckes.github.io/news/?from=<app>`
   mit `clickwheel`, `project-pet`, `dash-and-slash`, `brain-jog`, `moto-log`,
   `world-clock-live` oder `retrogram`.

Das Gratis-Kontingent (300 Mails am Tag) teilen sich alle Listen und die
Bestätigungsmails von P.E.T. Rundmails deshalb höchstens an 200 Empfänger am Tag.
Gekaufte oder gesammelte Adressen gehören in keine dieser Listen (Brevo-Regeln).
