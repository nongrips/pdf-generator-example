# PDF Generator Example - Dynamische PDF-Erstellung mit WeasyPrint

![PDF Example](https://img.shields.io/badge/PDF-Generator-blue)
![Python](https://img.shields.io/badge/Python-3.9%2B-green)
![WeasyPrint](https://img.shields.io/badge/WeasyPrint-66.0-orange)

Ein vollständiges Beispielprojekt für die dynamische Generierung professioneller PDF-Dokumente mit Python und WeasyPrint. Perfekt für Rechnungen, Berichte, Angebote und IT-Anleitungen.

## 📋 Features

- ✅ **Dynamische PDF-Generierung** aus JSON-Daten
- ✅ **Professionelle Rechnungsvorlage** mit deutschem Layout
- ✅ **Automatische Berechnungen** (Nettobetrag, MwSt, Bruttobetrag)
- ✅ **CSS Paged Media** für perfektes Druck-Layout
- ✅ **Einfache Anpassung** durch Templates
- ✅ **Kommandozeilen-Schnittstelle** mit Argumenten

## 🚀 Schnellstart

### 1. Installation
```bash
# WeasyPrint installieren
pip install weasyprint

# System-Abhängigkeiten (AlmaLinux/RHEL)
sudo dnf install pango cairo libffi

# Repository klonen
git clone https://github.com/nongrips/pdf-generator-example.git
cd pdf-generator-example
```

### 2. Beispiel-Rechnung generieren
```bash
python generate_invoice.py
# Erstellt: output/rechnung_YYYY-MM-DD_HH-MM.pdf
```

### 3. Eigene Daten verwenden
```bash
python generate_invoice.py --data meine_daten.json --output meine_rechnung.pdf
```

## 📁 Projektstruktur

```
pdf-generator-example/
├── generate_invoice.py     # Hauptskript für PDF-Generierung
├── sample_data.json       # Beispieldaten (Rechnung)
├── templates/             # HTML/CSS Templates
│   ├── invoice.html      # HTML-Vorlage für Rechnung
│   └── invoice.css       # CSS-Styles für professionelles Layout
├── output/               # Generierte PDFs (automatisch)
├── SKILL.md              # OpenClaw Skill Dokumentation
└── README.md             # Diese Datei
```

## 📊 Datenformat (JSON)

```json
{
  "invoice": {
    "number": "INV-2026-001",
    "date": "2026-03-26",
    "due_date": "2026-04-26"
  },
  "seller": {
    "name": "Deine Firma GmbH",
    "address": "Musterstraße 123",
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
      "description": "Webentwicklung - Homepage Redesign",
      "quantity": 10,
      "unit": "Stunden",
      "price": 85.00,
      "tax_rate": 19
    }
  ],
  "notes": "Zahlung innerhalb von 30 Tagen ohne Abzug."
}
```

## 🎨 Templates anpassen

### HTML-Template (`templates/invoice.html`)
- Verwendet einfache `{{ variable }}` Platzhalter
- Unterstützt verschachtelte Objekte: `{{ seller.name }}`
- Automatische Items-Listen Rendering

### CSS-Styles (`templates/invoice.css`)
- CSS Paged Media für professionelle PDFs
- `@page` Regeln für Seitenlayout
- Print-optimierte Styles
- Responsive Design für PDF

## 🔧 Erweiterungsmöglichkeiten

### Weitere Dokumenttypen
- Angebote
- Lieferscheine
- Berichte & Analysen
- Zertifikate & Urkunden
- IT-Anleitungen & Checklisten

### Datenquellen
- Datenbank-Integration (SQL, MongoDB)
- API-Integrationen (REST, GraphQL)
- CSV/Excel Import
- Markdown → PDF Konvertierung

### Automatisierung
- Cron-Jobs für regelmäßige Rechnungen
- Webhook-Integration
- Email-Versand mit PDF-Anhang
- CI/CD Pipeline für Dokumentengenerierung

## 📚 Verwendung für IT-Anleitungen

### Beispiel: Anleitung als PDF
```python
# Daten für IT-Anleitung
it_guide_data = {
  "title": "SSH Server Hardening Guide",
  "author": "IT Department",
  "sections": [
    {"title": "1. Firewall konfigurieren", "content": "Schritt-für-Schritt Anleitung..."},
    {"title": "2. SSH absichern", "content": "Key-based authentication einrichten..."}
  ]
}

# Anpasses Template erstellen und PDF generieren
```

### Vorteile für IT-Dokumentation
- **Versionierung** durch Git
- **Automatische Updates** bei Änderungen
- **Einheitliches Design** durch Templates
- **Einfache Verteilung** als PDF

## 🐛 Troubleshooting

### WeasyPrint Installation
```bash
# Fehler: "cannot load library 'libpango-1.0-0'"
sudo dnf install pango cairo libffi
pip install --upgrade weasyprint
```

### Template-Fehler
- Prüfe JSON-Format: `python3 -m json.tool deine_datei.json`
- Stelle sicher, dass alle benötigten Felder vorhanden sind
- Teste Templates im Browser zuerst

## 🤝 Mitwirken

1. Repository forken
2. Feature-Branch erstellen: `git checkout -b feature/neue-funktion`
3. Änderungen committen: `git commit -m 'Add neue Funktion'`
4. Push zum Branch: `git push origin feature/neue-funktion`
5. Pull Request erstellen

## 📄 Lizenz

MIT License - siehe [LICENSE](LICENSE) Datei für Details.

## 👤 Autor

**GameCraft Erik**  
- GitHub: [@nongrips](https://github.com/nongrips)
- Website: [coming soon]

## 🙏 Danksagung

- [WeasyPrint](https://weasyprint.org/) für das großartige PDF-Generierungstool
- [OpenClaw](https://openclaw.ai/) für die KI-Assistenten-Plattform
- Der Open-Source-Community für Inspiration

---

⭐ **Wenn dir dieses Projekt gefällt, gib ihm einen Star auf GitHub!** ⭐