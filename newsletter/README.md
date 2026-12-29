# App-News: so ist es eingerichtet

Freigeschaltet am 28.12.2026. Seite: `/news/` (`public/news/index.html`).

- **Brevo, Liste:** „App-News“ (#4). Getrennt von „Project P.E.T. News“ (#3): Wer dort
  zugesagt hat, hat nur P.E.T.-Neuigkeiten erlaubt.
- **Brevo, Kontaktattribut:** `SOURCE` (Text), sagt, von welcher App-Seite jemand kam.
- **Brevo, Templates:** „App-News DOI EN“ (#3) und „App-News DOI DE“ (#4), Inhalt aus
  `app-news-doi-en.html` und `app-news-doi-de.html`, beide mit dem Tag `optin`.
  Änderungen hier UND in Brevo eintragen, es gibt keinen Abgleich.
- **Brevo, Formulare:** „App-News EN“ und „App-News DE“, weil ein Formular nur EINE
  Bestätigungsmail kennt. Felder `EMAIL`, `OPT_IN` (Pflicht), `SOURCE` (freiwillig),
  Double-Opt-in. Danach-Seite `/news/check-mail/?lang=…`, Bestätigt-Seite
  `/news/confirmed/?lang=…`.
- **Seite:** Die beiden Adressen aus „Teilen → Einfaches HTML“ (`action="…"`) stehen in
  `FORM_URL`. Beide leeren = Anmeldung zu.
- **Einwilligungstext:** steht wortgleich auf der Seite und im Brevo-Formular. Wer ihn
  ändert, ändert beide.

## Erledigt

- **Probe:** beide Formulare echt durchgespielt (DE am 28.12.2026, EN am 29.12.2026):
  Mail, Klick, Eintrag samt `SOURCE`, wieder ausgetragen.
- **Links auf den App-Websites:** `https://felix-helleckes.github.io/news/?from=<app>`
  bei Clickwheel, Moto-Log, World Clock Live, Dash & Slash und Brain Jog. Retrogram
  vorerst nicht (Entscheidung 29.12.2026).

## Noch offen

- **Kein Captcha:** Die Seite hat nur ein Fallenfeld. Kommen Spam-Anmeldungen, in Brevo
  ein Captcha einschalten (braucht eigene Schlüssel und einen Satz im Datenschutz).

## Regeln

Das Gratis-Kontingent (300 Mails am Tag) teilen sich alle Listen und die
Bestätigungsmails von P.E.T. Rundmails deshalb höchstens an 200 Empfänger am Tag.
Gekaufte oder gesammelte Adressen gehören in keine dieser Listen (Brevo-Regeln).
