# Das Paket weiterbauen

`PAKET/` ist die Quelle der ZIP-Inhalte. Ändere keine Datei direkt im ZIP. Die App-Einstiege stehen unter `PAKET/plattform/`. `QUELLEN.md`, `CHANGELOG.md` und `LICENSE` im Hauptordner sind maßgeblich; der Bau übernimmt sie ins Paket.

Bitte deine KI im Arbeitsordner:

> Lies BAUEN.md und die betroffenen Dateien. Arbeite die vereinbarte Änderung in PAKET ein. Prüfe volatile Anbieterangaben in QUELLEN.md und aktualisiere das Prüfdatum. Führe bau_zip.py mit Python aus. Prüfe das ZIP auf Vollständigkeit, UTF-8 und NFC-Dateinamen. Veröffentliche nichts.

Das Skript nutzt nur die Python-Standardbibliothek und baut auch aus einem frischen Klon ohne vorhandene ZIP-Dateien. Fehlende Zielordner und Archive legt es an. Es erzeugt `dist/KI-Start-Talents.zip`, eine identische Kopie unter `docs/`, ein Manifest mit Dateihashes und `SHA256SUMS.txt`. Ein oberster Ordner `KI-Start-Talents/` bleibt erhalten. Das Manifest benennt Version und Archiv-Hash. Gleiche Quellen erzeugen dasselbe ZIP.

Die Download-Links in README und Webseite zeigen bewusst auf das Asset des neuesten GitHub-Releases. Vor der Veröffentlichung von Version 1.1 liefern diese Links noch die bisherige Fassung. Die lokale neue Fassung liegt unter `dist/`. ZIP, Webseite und Release müssen bei der späteren Veröffentlichung zusammenpassen.

Vor Veröffentlichung braucht es einen frischen Mensch-Durchlauf auf Mac und Windows, eine unabhängige Abnahme und die Freigabe des Eigentümers. Es wurde hier kein Release erzeugt.
