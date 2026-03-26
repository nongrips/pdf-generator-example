# PDF Generator Skill - Beispielprojekt

**Zweck:** Dynamische PDF-Generierung mit WeasyPrint für Rechnungen, Berichte und Dokumente.

## Übersicht

Dieses Beispielprojekt zeigt, wie du professionelle PDFs aus JSON-Daten und HTML/CSS-Templates generierst. Perfekt für Rechnungen, Berichte, Angebote und andere Geschäftsdokumente.

## Schnellstart

```bash
# 1. Ins Verzeichnis wechseln
cd /root/.openclaw/workspace/pdf_example

# 2. Rechnung generieren
python3 generate_invoice.py

# 3. Mit eigenen Daten
python3 generate_invoice.py --data meine_daten.json --output meine_rechnung.pdf
```

## Features

- ✅ **Dynamische Daten** aus JSON-Dateien
- ✅ **Professionelle Templates** mit CSS-Paged Media
- ✅ **Automatische Berechnungen** (Nettobetrag, MwSt, Bruttobetrag)
- ✅ **Responsive Layout** für PDF-Ausgabe
- ✅ **Einfache Anpassung** durch Templates

## Dateistruktur

```
pdf_example/
├── SKILL.md                    # Diese Dokumentation
├── README.md                   # Projekt-README
├── generate_invoice.py         # Hauptskript für PDF-Generierung
├── sample_data.json           # Beispieldaten für Rechnung
├── templates/                 # HTML/CSS Templates
│   ├── invoice.html          # HTML-Vorlage für Rechnung
│   └── invoice.css           # CSS-Styles für professionelles Layout
└── output/                    # Generierte PDFs (automatisch erstellt)
    └── rechnung_*.pdf
```

## Datenformat (JSON)

```json
{
  "invoice": {
    "number": "INV-2026-001",
    "date": "2026-03-26",
    "due_date": "2026-04-26"
  },
  "seller": {
    "name": "Deine Firma GmbH",
    "address": "Straße 123",
    "city": "10115 Berlin",
    "email": "info@firma.de",
    "phone": "+49 30 12345678",
    "tax_id": "DE123456789",
    "iban": "DE89 3704 0044 0532 0130 00",
    "bic": "COBADEFFXXX"
  },
  "customer": {
    "name": "Kundenname",
    "address": "Kundenstraße 456",
    "city": "80331 München"
  },
  "items": [
    {
      "description": "Leistungsbeschreibung",
      "quantity": 10,
      "unit": "Stunden",
      "price": 85.00,
      "tax_rate": 19
    }
  ],
  "notes": "Zahlung innerhalb von 30 Tagen."
}
```

## Templates anpassen

### HTML-Template (`templates/invoice.html`)
- Verwendet einfache `{{ variable }}` Platzhalter
- Unterstützt verschachtelte Objekte: `{{ seller.name }}`
- Spezielle Logik für Items-Listen

### CSS-Styles (`templates/invoice.css`)
- CSS Paged Media für professionelle PDFs
- `@page` Regeln für Seitenlayout
- Print-optimierte Styles
- Farben, Typografie und Layout

## Erweiterungsmöglichkeiten

### 1. Weitere Dokumenttypen
- Angebote
- Lieferscheine
- Berichte
- Zertifikate

### 2. Datenquellen
- Datenbank-Abfragen
- API-Integrationen
- CSV/Excel Import

### 3. Automatisierung
- Cron-Jobs für regelmäßige Rechnungen
- Webhook-Integration
- Email-Versand mit PDF-Anhang

## Verwendung in OpenClaw

Du kannst dieses Skript in OpenClaw Skills integrieren:

```python
# Beispiel für einen OpenClaw Skill
from weasyprint import HTML, CSS

def generate_pdf_for_skill(data, output_path):
    """PDF-Generierung für OpenClaw Skills."""
    html = HTML(string=render_template(data))
    css = CSS(string=get_css_styles())
    html.write_pdf(output_path)
    return output_path
```

## Troubleshooting

### WeasyPrint Fehler
```bash
# System-Abhängigkeiten installieren (AlmaLinux/RHEL)
dnf install pango cairo libffi

# WeasyPrint neu installieren
pip3 install --upgrade weasyprint
```

### Template-Fehler
- Prüfe JSON-Format mit `python3 -m json.tool deine_datei.json`
- Stelle sicher, dass alle benötigten Felder in den Daten vorhanden sind
- Teste Templates im Browser zuerst

### PDF-Layout Probleme
- Verwende `@page` CSS statt festen Containern
- Vermeide `page-break-inside: avoid` auf großen Elementen
- Teste mit verschiedenen Inhalten

## Ressourcen

- [WeasyPrint Dokumentation](https://doc.courtbouillon.org/weasyprint/)
- [CSS Paged Media Spezifikation](https://www.w3.org/TR/css-page-3/)
- [OpenClaw Skills Dokumentation](https://docs.openclaw.ai/skills/)

---

*Skill erstellt von Nemo für Erik - 26. März 2026*