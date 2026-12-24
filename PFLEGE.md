# Pflege-Anleitung: neuer Schulungstag

Diese Datei ist für Claude in einem neuen Chat. Startsatz für Jamie:
**„Neuer Schulungstag, PDF anbei. Anleitung: PFLEGE.md im Repo Jamieriedel/lernpaket-atemphysiologie.“**

## Wo alles liegt
- **Live-App:** https://jamieriedel.github.io/lernpaket-atemphysiologie/ (GitHub Pages, Branch `main`, Ordner `/`)
- **Repo:** `Jamieriedel/lernpaket-atemphysiologie` (öffentlich). Mit `add_repo` (Zugriff „push“) einbinden, klonen, ändern, pushen.
- **Aufnahmen:** Wispr-Flow-Connector, Ordner **„AT“**. Nur die **Transkripte** nutzen, nie die automatischen Zusammenfassungen. In Stücken von höchstens 40.000 Zeichen lesen (`view_transcript`), bis zum Ende.
- **Folien:** bringt Jamie als PDF in den Chat mit. Folien sind die Hauptquelle.
- **Kopie in Claude:** Artifact `45062f82-fa98-4cda-a827-caa642a1a2a7` („Lernpaket Atemphysiologie“). Nach jeder Änderung `index.html` dort mit `publish_files` (mode „patch“) nachziehen.
- **Widget „Lern-Serie“:** eigenes Artifact `d57dcce8-65dc-46b1-b44a-4f998a47a71a`. Unabhängig von der App, braucht bei neuen Inhalten keine Änderung.

## Jamies Regeln (aus der ursprünglichen Vorgabe)
- Antworten auf Deutsch, kurze Sätze, alles auf einen Blick erfassbar, aber vollständig. Locker und direkt, nicht förmlich.
- **Ein Zettel pro Folie** (sinnvoll zusammengefasst). Extras aus dem Transkript nur, wo sie helfen, und gekennzeichnet.
- Hörfehler der Spracherkennung korrigieren und Jamie auflisten. Unklares kurz sagen: „So habe ich es verstanden“.
- **Nichts ändern oder löschen, was nicht verlangt ist.** Annahmen offen sagen.
- Medizinische Fakten prüfen, Unsicherheiten markieren, ehrlich sagen, was nicht geprüft wurde.
- Zettel und Karten haben immer denselben Inhalt.
- Jamie hat ein begrenztes Nutzungskontingent: in kleinen Schritten arbeiten, **pro Schulungstag ein neuer Chat**.
- Die Namen der Dozierenden erscheinen nicht auf der öffentlichen Seite.
- Design der App nicht verändern (warme Farben, Terrakotta-Akzent, Serifen-Überschriften), außer Jamie will es.

## Aufbau von `index.html`
Eine einzige Datei ohne Build-Schritt. Inhalte stehen als Daten im Skript:
- `TOPICS`: Themen mit Farbe. Die ersten sechs Farben hat Jamie festgelegt (Grundlagen blau, Atemwege & Befeuchtung grün, Bronchien & Alveolen orange, Pleura lila, Surfactant rosa, Clearance & Sauerstoff gold). Nicht ändern.
- `POOL`: alle Zettel `{id, title, topic, sketch?, open?, lines[], merke?, cards:[{id, q, a}]}`
  - IDs: Zettel `b<Kapitel>z<Nr>`, Karten `<Zettel-ID>k<Nr>`
  - `==Text==` = gelber Textmarker. `[Zusatz]` = farbiges Etikett für eigene Ergänzungen (nicht aus Folie oder Kurs)
  - `open:"Entwurf aus Folie + Transkript"` = noch nicht von Jamie geprüft. Nach Jamies Freigabe das Feld entfernen.
  - Kartenfragen enden immer mit „?“.
- `PARTS`: Teile A, B, C … (ein Teil pro Foliensatz oder Seminartag)
- `CHAP`: Kapitel mit `ids` (Reihenfolge = Lernpfad), `src` (Quellen) und `goals` (Lernziele)
- `SK`: Skizzen als Inline-SVG im Heft-Stil
- Mini-Jamie-Clips: `avatar/clip-*.webp` (winken, Kuss, Herz, lachen, stolz), freigestellte animierte WebP aus Higgsfield-Videos (Wan 3.0, Start- und Endbild = Grundporträt). Standbilder `hi/top/herz/lernen.webp` sind nur Rückfall.
- Mini-Jamie: animierter Avatar mit Sprechblasen, Bilder in `avatar/` (aus Higgsfield, fotorealistischer Stil nach Jamies Fotos). Freigestellte Figur, taucht bei Ereignissen von unten auf; Tippen = neuer Spruch, Runterziehen = winkt und verschwindet, im Menü „Mini-Jamie rufen“. Logik in `buddy()`, `buddyBye()`, `buddyTap()`, `buddyOpen()`, `buddyEnd()`. Lässt sich im Menü ausschalten.
- Lernstand liegt im `localStorage` unter `atem-lernpaket-v1`. Den Schlüssel nie ändern, sonst ist Jamies Fortschritt weg. Karten-IDs bestehender Karten nie umbenennen.

## Ablauf bei einem neuen Schulungstag
1. Repo klonen. PDF lesen (Text mit `pdftotext`, Seiten als Bilder ansehen).
2. Neue Aufnahme im Wispr-Ordner „AT“ finden (`list_folder_meetings`) und das Transkript ganz lesen.
3. Struktur überlegen: neuer Teil und neue Kapitel, oder an bestehende Kapitel anhängen? An der Reihenfolge des Kurses orientieren.
4. Zettel und Karten als JSON schreiben und einfügen:
   `python3 tools/insert.py neu.json`   (Format steht oben in `tools/insert.py`)
5. Prüfen: `node tools/check.js` muss „no problems“ melden. Dazu die Seite im Browser testen (Playwright, keine Fehler in der Konsole).
6. In `sw.js` die `VERSION` hochzählen (aktuell `atem-v13`), sonst sehen Handys die alte Version.
7. Commit und `git push origin main`. Die Live-Seite ist nach ca. 1 Minute aktuell.
8. Claude-Kopie (Artifact oben) mit der neuen `index.html` aktualisieren.
9. Jamie kurz berichten: was neu ist, Hörfehler, medizinische Unsicherheiten, was nicht geprüft wurde. Prüfen der neuen Zettel anbieten.

## Offene Punkte (Stand 21.12.2026)
- Alle Zettel mit `open` sind ungeprüfte Entwürfe. Vorschlag: Durchsicht mit nummerierten Zeilen, beginnend bei Zettel 2.5.
- Vorschläge zu 2.4 HME (Wechsel laut Folie „nach Herstellerangabe“, ca. 10 Min. bis zur Befeuchtung) und 2.5 Aktiver Befeuchter (Indikationen laut Folie) sind **nicht** eingebaut. Beide Zettel hat Jamie selbst geprüft.
- paO₂-Formel widersprüchlich: Kapitel 6 sagt 100 − ⅓ des Alters, die Beatmungsfolie (S. 37) 100 − Hälfte des Alters. Beides steht markiert drin.
- Transkript „Grundlagen der Beatmung“ (15.12.) wurde nur bis etwa 40 % gelesen. Die Kapitel 8–9 stützen sich auf die Folien.
