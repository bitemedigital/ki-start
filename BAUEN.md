# Das Paket weiterbauen

`PAKET/` ist die Quelle der ZIP-Inhalte. Ändere keine Datei direkt im ZIP. Die App-Einstiege stehen unter `PAKET/plattform/`. `QUELLEN.md`, `CHANGELOG.md` und `LICENSE` im Hauptordner sind maßgeblich; der Bau übernimmt sie ins Paket.

Bitte deine KI im Arbeitsordner:

> Lies BAUEN.md und die betroffenen Dateien. Arbeite die vereinbarte Änderung in PAKET ein. Prüfe volatile Anbieterangaben in QUELLEN.md und aktualisiere das Prüfdatum. Führe bau_zip.py mit Python aus. Prüfe das ZIP auf Vollständigkeit, UTF-8 und NFC-Dateinamen. Veröffentliche nichts.

Das Skript nutzt nur die Python-Standardbibliothek und baut auch aus einem frischen Klon ohne vorhandene ZIP-Dateien. Fehlende Zielordner und Archive legt es an. Es erzeugt `dist/KI-Start-Talents.zip`, eine identische Kopie unter `docs/`, ein Manifest mit Dateihashes und `SHA256SUMS.txt`. Ein oberster Ordner `KI-Start-Talents/` bleibt erhalten. Das Manifest benennt Version und Archiv-Hash. Gleiche Quellen erzeugen dasselbe ZIP.

Die Download-Links in README und Webseite zeigen bewusst auf das Asset des neuesten GitHub-Releases. Vor der Veröffentlichung von Version 1.1 liefern diese Links noch die bisherige Fassung. Die lokale neue Fassung liegt unter `dist/`. ZIP, Webseite und Release müssen bei der späteren Veröffentlichung zusammenpassen.

Vor Veröffentlichung braucht es einen frischen Mensch-Durchlauf auf Mac und Windows, eine unabhängige Abnahme und die Freigabe des Eigentümers. Es wurde hier kein Release erzeugt.

## Veröffentlichung vorbereiten

Die Reihenfolge ist: KI-Start v1.1, dann [lern-coach](https://github.com/bitemedigital/lern-coach), dann [ki-team](https://github.com/bitemedigital/ki-team) und [agenten-werkstatt](https://github.com/bitemedigital/agenten-werkstatt). Das [Profil-Regal](https://github.com/bitemedigital) wird zuletzt aktualisiert. Vorgemerkte Links können bis dahin noch ins Leere führen.

Nach den Durchläufen und der Freigabe erfolgt die Veröffentlichung von KI-Start als ein zusammengehöriger Versionswechsel:

1. Den geprüften Commit, `dist/MANIFEST.json` und `dist/SHA256SUMS.txt` festhalten. Nach Änderungen das Paket neu bauen und erneut abnehmen lassen.
2. Genau diesen Commit veröffentlichen und daraus das Release `v1.1` mit `dist/KI-Start-Talents.zip` als Asset anlegen. Asset-Name beibehalten; das Release als neuestes Release kennzeichnen.
3. Die Webseite aus demselben Commit bereitstellen. Solange das neue Asset fehlt, die neue Webseite noch nicht freischalten. Anleitung, Seite und ZIP müssen zur Version 1.1 gehören.
4. Den [öffentlichen Download](https://github.com/bitemedigital/ki-start/releases/latest/download/KI-Start-Talents.zip) frisch laden. SHA-256 mit der festgehaltenen Prüfsumme vergleichen, entpacken und die ersten Schritte nachspielen. Auch Webseite und Links auf dem Handy prüfen. Erst dann den Launch-Text freigeben.
5. Später das Profil-Regal nach der oben gesetzten Reihenfolge aktualisieren. Ein gemeinsamer Profil-Launch vor den anderen Paketen ist nicht vorgesehen.

Diese Liste ist die Vorbereitung. Push, Release, Seitenfreischaltung und Post brauchen eine ausdrückliche Freigabe; sie werden vom Bau-Skript nicht ausgeführt.

## Was wir messen

Für Version 1.1 zählen wir ausschließlich Downloads des Release-Assets `KI-Start-Talents.zip`. Bei Veröffentlichung und danach wöchentlich den angezeigten Zähler mit Datum und Release-Version festhalten. Den Versionswechsel getrennt ausweisen, alte Werte nicht als neue Downloads ausgeben.

Der Browser-Start und die Gratis-Datei werden damit nicht erfasst. Wir weisen ihre Nutzung als **nicht gemessen** aus. Ein Download belegt weder eine einzelne Person noch einen erfolgreichen Einstieg. Diese Fassung fügt keine eigene Besuchs- oder Chatmessung hinzu. Ob Notiz, Übergabe und neuer Chat wirklich gelingen, wird im Mensch-Durchlauf beobachtet.
