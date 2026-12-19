## Lokale Docs starten

**Windows-Einzelstart:** Doppelklick auf [start-docs.cmd](start-docs.cmd) oder auf die Desktop-Verknüpfung **DietPi Docs starten**. Zum Anpassen der Startdatei: Rechtsklick auf start-docs.cmd und Bearbeiten. Die gemeinsame Python-Startlogik liegt im Nachbar-Repository DietPi-Docs. Eine neue Desktop-Verknüpfung erstellst du per Rechtsklick auf start-docs.cmd → Senden an → Desktop (Verknüpfung erstellen). Beim Start prüft der gemeinsame Starter die erreichbaren Sprachfassungen und deren Favicons. Das Prüfprotokoll liegt unter `%LOCALAPPDATA%/Docs-Start`.

**Im Browser:** [Deutsch](http://127.0.0.1:18436/docs/index-de/) · [Englisch](http://127.0.0.1:18436/docs/en/index-en/)

Der Windows-Desktoplink **Lokale Docs starten** startet die fünf Vorschauen und öffnet ihre Startseiten. Von diesem Repository aus lässt sich diese Vorschau einzeln starten:

```powershell
python .\scripts\start-local-docs.py --project dietpi
```

Alle Vorschauen starten und ihre Startseiten im Standardbrowser öffnen

```powershell
python .\scripts\start-local-docs.py --open
```

Der [gemeinsame Starter](scripts/start-local-docs.py) verwendet diese Befehle im jeweiligen Repo. Bereits erreichbare Vorschauen werden weiterverwendet.

| Vorschau | Startbefehl | Port |
| --- | --- | --- |
| DietPi Docs | Unter WSL Ubuntu `~/.cache/dietpi-docs-preview/bin/python scripts/serve.py` | 18436 |
| Raspberry Pi Docs | Unter WSL Ubuntu `~/.cache/pi-docs-preview/bin/python scripts/serve.py` | 18437 |
| Debian-Referenz | Unter Windows `powershell -NoProfile -ExecutionPolicy Bypass -File .\serve.ps1` | 18435 |
| GOD Docs | Unter Windows `python build.py`, dann `python -m http.server 8766 --bind 127.0.0.1 --directory dist` | 8766 |
| ZenTrader AI Docs | Unter Windows `python -m mkdocs serve` im Repo `ZenTrade_AI` mit einer MkDocs-Umgebung | 18440 |

Die Startprotokolle stehen unter `%LOCALAPPDATA%\Docs-Start`. ZenTrader AI stellt hier nur seine Dokumentation bereit.

<h1 align="center"><img src="https://raw.githubusercontent.com/MichaIng/DietPi-Website/master/images/dietpi-logo_180x180.png" alt="DietPi-Logo" width="180" height="180" loading="faul"></h1>
<p align="center">
<b>Leichtgewichtige Gerechtigkeit für Ihren Einplatinencomputer!</b>
<br><br>
optimiert • vereinfacht • für alle
<br><br>
<a href="https://dietpi.com/" target="_blank" rel="noopener">Website</a> • <a href="https://dietpi.com/#download" target=" _blank" rel="noopener">Downloads</a> • <a href="https://dietpi.com/docs/" target="_blank" rel="noopener">Dokumentation</a> • <a href ="https://dietpi.com/phpbb/" target="_blank" rel="noopener">Forum</a> • <a href="https://dietpi.com/blog/" target="_blank "rel="noopener">Blog</a>
</p>
<hr>
<p align="center">
<strong>Ready to run</strong> optimierte Softwareauswahl mit <a href="https://dietpi.com/dietpi-software.html" target="_blank" rel="noopener"><strong>dietpi-software </strong></a>
<br>Funktionsreiches Konfigurationstool für Ihr Gerät mit <strong>dietpi-config</strong>.
</p>
<hr>

## Einführung

Dies ist das Quellcode-Repository für die [DietPi-Dokumentationswebsite](https://dietpi.com/docs/).
Es verwendet erweitertes Markdown, wie von [MkDocs](https://www.mkdocs.org/) implementiert.

[![CodeFactor](https://www.codefactor.io/repository/github/michaing/dietpi-docs/badge)](https://www.codefactor.io/repository/github/michaing/dietpi-docs)

## Snapshot

![Lokale DietPi-Dokumentation mit Themenreitern und der Seite „Verweise“](.github/images/dietpi-docs-preview.png)

## Erstellen der Dokumentation
Hiermit können Sie sich selbst eine Dokumentation als Webseite erstellen, die Sie dann in Ihrem Browser aufrufen können.

- Klonen Sie es: `git clone https://github.com/dwhr-pi/DietPi-Docs.git`
- Abhängigkeiten installieren/aktualisieren: `pip3 install -Ur requirements.txt`
- Verzeichnis wechseln: `cd DietPi-Docs`
- Führen Sie im Stammverzeichnis Folgendes aus: `mkdocs serve`

- Update bzw. Upgrade von Phyton durchführen `sudo /usr/bin/python3 -m pip install --upgrade pip`

Es baut die statischen HTML-Seiten in ein temporäres Verzeichnis und startet einen lokalen Webserver unter `http://127.0.0.1:18436`. Wenn Sie Probleme beim Zugriff auf die MkDocs-Website haben, können Sie auch die Loopback-Adresse explizit angeben, z. B. `mkdocs serve -a 127.0.0.1:18436`.\

## Mitwirken

[Mitwirken in dieser Dokumentationsausgabe](docs/contribute.md) · [Contribute in English](_en/contribute.md)

Es gibt viele Möglichkeiten, wie Sie zum DietPi-Projekt beitragen können. Sie könnten am DietPi-Projekt arbeiten, die Dokumentation erweitern oder einfach verschiedene Tests durchführen.

Wenn Sie Erfahrung mit GitHub haben, können Sie entweder zunächst nach einem bestehenden Problem suchen oder ein neues melden. Dokumentationsaktualisierungen sollten direkt auf GitHub durchgeführt werden, indem der Entwicklungszweig verwendet wird: **[dev](https://github.com/MichaIng/DietPi-Docs/tree/dev)**, indem ein Pull Request (PR) erstellt wird.

Wenn du Hilfe brauchst:

- Senden Sie eine E-Mail: micha@dietpi.com
- Lesen Sie die Dokumentation: <https://dietpi.com/docs/>

Die vollständige Liste der Möglichkeiten finden Sie auf unserer Seite [Beitrag](https://dietpi.com/contribute.html).

## Feedback

- Stellen Sie eine Frage in unserem [Forum](https://dietpi.com/phpbb/).
- [Einen Fehlerbericht oder eine Anfrage einreichen](https://github.com/MichaIng/DietPi-Docs/issues)
- Folgen Sie [@DietPi_](https://twitter.com/DietPi_) und teilen Sie uns Ihre Meinung mit!

### GitHub-Projekte

- DietPi: <https://github.com/MichaIng/DietPi>
- Dokumentation: <https://github.com/MichaIng/DietPi-Docs>
- Website: <https://github.com/MichaIng/DietPi-Website>

## Lizenz

<a rel="cc:attributionURL" property="dct:title" href="https://dietpi.com/docs/">DietPi-Docs</a> von <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://dietpi.com/">DietPi</a> ist lizenziert unter einer Creative Commons Attribution-ShareAlike 4.0 International License - <a rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.

<a rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png"></a>

Diese Website zeigt Logos von Software und Anbietern von Drittanbietern, die von der oben genannten Lizenz ausgeschlossen sind. Sie dürfen nur im Zusammenhang mit ihrem Produkt verwendet werden. Einzelheiten finden Sie in den einzelnen Markenregeln und Lizenzen.


## Weitere Linux-Wissensquellen

- [Debian-Referenz](https://github.com/dwhr-pi/Debian-Referenz) – Handbuch zu Debian, Paketverwaltung und Systemadministration.
- [Raspberry-Pi-Dokumentation](https://github.com/dwhr-pi/Raspberry-Pi-Documentation) – Anleitungen zu Raspberry Pi OS, Hardware und Netzwerk.


Die Anbieter-Symbole in der Mitmachseite stammen aus [Font Awesome Free](https://fontawesome.com/license/free) (Icons CC BY 4.0). Die Marken gehören Patreon bzw. PayPal.
