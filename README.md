# Qualequity – Website

Statische Website (HTML/CSS, kein Build-Schritt nötig), gehostet auf Netlify.

## Aufbau

| Datei / Ordner | Inhalt |
| --- | --- |
| `index.html` | Startseite (One-Pager: Ausgangslagen, Über mich, Leistungen, Arbeitsweise, Warum, FAQ, Kontakt) |
| `impressum.html`, `datenschutz.html` | Rechtstexte (ohne JavaScript erreichbar) |
| `danke.html` | Bestätigungsseite nach dem Kontaktformular (Fallback ohne JavaScript) |
| `404.html` | Fehlerseite (Netlify nutzt sie automatisch) |
| `assets/site.css` | Gemeinsames Stylesheet aller Seiten |
| `assets/fonts/` | Inter + Fraunces, lokal ausgeliefert (SIL OFL 1.1) – keine Verbindung zu Google Fonts |
| `assets/qualequity-selbstcheck.pdf` | 5-Punkte-Selbstcheck (Download) |
| `og-image.png`, `favicon*`, `apple-touch-icon.png`, `assets/img/` | Vorschaubild und Icons |
| `quellen/` | Quellen für PDF, Vorschaubild und Icons + `build.py` (wird nicht ausgeliefert) |
| `_headers`, `_redirects` | Netlify-Konfiguration (Sicherheits-Header, Weiterleitungen) |
| `robots.txt`, `sitemap.xml` | Suchmaschinen |
| `experimental*.html` | Alte Animations-Entwürfe – im Repository behalten, live per `_redirects` gesperrt |

## Lokale Vorschau

```bash
python3 -m http.server 8000
# dann http://localhost:8000 öffnen
```

Das Kontaktformular funktioniert nur auf Netlify (lokal erscheint die Fehlermeldung mit E-Mail-Alternative).

## Checkliste vor dem Livegang

**Netlify**
- [ ] Unter *Forms* die Formularerkennung (*form detection*) aktivieren und danach neu deployen.
- [ ] Unter *Forms → Notifications* eine E-Mail-Benachrichtigung für das Formular „kontakt“ einrichten.
- [ ] Domain `qualequity.de` verbinden, `www.qualequity.de` als Primärdomain setzen, HTTPS aktivieren.
- [ ] Testanfrage über das Formular senden und Eingang prüfen.

**Recht**
- [ ] Impressum: Wirtschafts-Identifikationsnummer bzw. USt-IdNr. ergänzen, falls erteilt (Hinweis im Quelltext).
- [ ] Datenschutzerklärung prüfen lassen (Generator oder Fachperson); Netlify-Auftragsverarbeitung (DPA), DPF-Status und den Spamfilter Akismet prüfen (Hinweise im Quelltext).
- [ ] Nebentätigkeit mit dem Arbeitgeber geklärt.

**Inhalte**
- [ ] Echte Logo-Datei (SVG) einsetzen – aktuell ist das Q-Zeichen nachgebaut.
- [ ] Authentisches Porträtfoto statt „CG“-Platzhalter im Bereich „Über mich“.
- [ ] Belegbare Nachweise ergänzen (z. B. Auditor-Qualifikationen, Berufsjahre) – nur, was nachweisbar ist.
- [ ] Antwortzeit („zwei Werktage“) und „Erstgespräch kostenfrei, ca. 30 Minuten“ bestätigen oder anpassen.
- [ ] FAQ „Wie gut sind Sie neben Ihrer Haupttätigkeit erreichbar?“ bestätigen – vor allem, dass Vor-Ort-Termine verbindlich planbar sind.

## Webanalyse (optional)

Derzeit ist **keine** Analyse aktiv. Zwei Wege:

1. **Netlify Analytics** (serverseitig, kein Skript, kein Endgerätezugriff): im Netlify-Dashboard aktivieren (kostenpflichtig). In der Datenschutzerklärung genügt dann der Hosting-Abschnitt; ggf. einen Satz zur Auswertung der Logdaten ergänzen.
2. **Plausible** (cookiefrei): Konto anlegen, dann den auskommentierten Block in `index.html` (`<head>`) und den Abschnitt in `datenschutz.html` aktivieren. Vorher klären, ob für den konkreten Einsatz § 25 TDDDG eine Einwilligung verlangt.

## PDF, Vorschaubild und Icons neu erzeugen

```bash
pip install playwright pymupdf && python3 -m playwright install chromium
python3 quellen/build.py
```

## Pflegehinweise

- Neue externe Einbindungen (Skripte, Videos, Karten, Terminbuchung) brauchen eine Anpassung der Content-Security-Policy in `_headers` **und** einen Abschnitt in der Datenschutzerklärung.
- Die Schriften liegen lokal in `assets/fonts/`; bitte keine Google-Fonts-Links einbauen.
- Nach inhaltlichen Änderungen `lastmod` in `sitemap.xml` aktualisieren.
