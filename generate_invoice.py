#!/usr/bin/env python3
"""
PDF Rechnungsgenerator mit WeasyPrint

Generiert professionelle Rechnungs-PDFs aus JSON-Daten.
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

# Try to import WeasyPrint
try:
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
except ImportError:
    print("❌ WeasyPrint ist nicht installiert!")
    print("Installation: pip install weasyprint")
    print("System-Abhängigkeiten (AlmaLinux): dnf install pango cairo libffi")
    sys.exit(1)

# Template engine (simple string replacement)
class TemplateEngine:
    """Einfache Template-Engine für HTML-Vorlagen."""
    
    @staticmethod
    def render(template, data):
        """Rendert ein Template mit Daten."""
        content = template
        
        # Einfache Variablen-Ersetzung: {{ variable }}
        for key, value in data.items():
            if isinstance(value, dict):
                # Rekursive Verarbeitung für verschachtelte Objekte
                for subkey, subvalue in value.items():
                    placeholder = f"{{{{ {key}.{subkey} }}}}"
                    content = content.replace(placeholder, str(subvalue))
            else:
                placeholder = f"{{{{ {key} }}}}"
                content = content.replace(placeholder, str(value))
        
        # Spezielle Logik für Items-Liste
        if 'items' in data:
            items_html = TemplateEngine._render_items(data['items'])
            content = content.replace('{% for item in items %}', '')
            content = content.replace('{% endfor %}', '')
            content = content.replace('{{ item.description }}', 'ITEM_PLACEHOLDER')
            # Einfache Ersetzung für Items
            content = content.replace('ITEM_PLACEHOLDER', items_html)
        
        # Formatierung für Zahlen
        content = TemplateEngine._format_numbers(content)
        
        return content
    
    @staticmethod
    def _render_items(items):
        """Rendert die Items-Tabelle."""
        rows = []
        for item in items:
            total = item['quantity'] * item['price']
            row = f"""
            <tr>
                <td class="description">{item['description']}</td>
                <td class="quantity">{item['quantity']}</td>
                <td class="unit">{item['unit']}</td>
                <td class="price">{item['price']:.2f}</td>
                <td class="tax">{item['tax_rate']}%</td>
                <td class="total">{total:.2f}</td>
            </tr>
            """
            rows.append(row)
        return ''.join(rows)
    
    @staticmethod
    def _format_numbers(content):
        """Formatiert Zahlen im Template."""
        # Einfache Ersetzung für Format-Strings
        import re
        
        # Ersetze {{ "%.2f"|format(value) }} mit formatiertem Wert
        def format_match(match):
            try:
                value = float(match.group(1))
                return f"{value:.2f}"
            except:
                return match.group(0)
        
        pattern = r'\{\{ "%\.2f"\|format\(([^)]+)\) \}\}'
        content = re.sub(pattern, format_match, content)
        
        return content

def load_data(data_file):
    """Lädt JSON-Daten aus einer Datei."""
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Berechne Gesamtbeträge
        items = data.get('items', [])
        net_total = sum(item['quantity'] * item['price'] for item in items)
        tax_amount = net_total * 0.19  # Vereinfacht: 19% für alle Items
        gross_total = net_total + tax_amount
        
        # Füge berechnete Werte hinzu
        data['net_total'] = net_total
        data['tax_amount'] = tax_amount
        data['gross_total'] = gross_total
        
        return data
    except FileNotFoundError:
        print(f"❌ Datei nicht gefunden: {data_file}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Ungültiges JSON-Format: {e}")
        sys.exit(1)

def generate_pdf(data, template_dir, output_file):
    """Generiert eine PDF aus Daten und Templates."""
    try:
        # Lade Templates
        template_file = template_dir / "invoice.html"
        css_file = template_dir / "invoice.css"
        
        with open(template_file, 'r', encoding='utf-8') as f:
            template = f.read()
        
        with open(css_file, 'r', encoding='utf-8') as f:
            css_content = f.read()
        
        # Rendere Template
        engine = TemplateEngine()
        html_content = engine.render(template, data)
        
        # Erstelle Ausgabeverzeichnis
        output_dir = Path(output_file).parent
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generiere PDF
        font_config = FontConfiguration()
        html = HTML(string=html_content)
        css = CSS(string=css_content, font_config=font_config)
        
        html.write_pdf(
            output_file,
            stylesheets=[css],
            font_config=font_config
        )
        
        print(f"✅ PDF erfolgreich generiert: {output_file}")
        print(f"   Größe: {os.path.getsize(output_file) / 1024:.1f} KB")
        
        return True
        
    except Exception as e:
        print(f"❌ Fehler bei der PDF-Generierung: {e}")
        return False

def main():
    """Hauptfunktion."""
    parser = argparse.ArgumentParser(description='Generiere Rechnungs-PDFs')
    parser.add_argument('--data', default='sample_data.json',
                       help='JSON-Datei mit Rechnungsdaten (Standard: sample_data.json)')
    parser.add_argument('--output', default=None,
                       help='Ausgabedatei für PDF (Standard: output/rechnung_<datum>.pdf)')
    parser.add_argument('--template-dir', default='templates',
                       help='Verzeichnis mit HTML/CSS Templates (Standard: templates)')
    
    args = parser.parse_args()
    
    # Pfade vorbereiten
    base_dir = Path(__file__).parent
    data_file = base_dir / args.data
    template_dir = base_dir / args.template_dir
    
    # Standard-Ausgabedatei
    if args.output is None:
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M')
        output_dir = base_dir / "output"
        output_file = output_dir / f"rechnung_{timestamp}.pdf"
    else:
        output_file = Path(args.output)
    
    # Prüfe, ob Templates existieren
    if not template_dir.exists():
        print(f"❌ Template-Verzeichnis nicht gefunden: {template_dir}")
        sys.exit(1)
    
    # Lade Daten
    print(f"📄 Lade Daten aus: {data_file}")
    data = load_data(data_file)
    
    # Zeige Datenvorschau
    print(f"📋 Rechnung: {data.get('invoice', {}).get('number', 'Unbekannt')}")
    print(f"   Kunde: {data.get('customer', {}).get('name', 'Unbekannt')}")
    print(f"   Positionen: {len(data.get('items', []))}")
    
    # Generiere PDF
    print(f"🔄 Generiere PDF...")
    success = generate_pdf(data, template_dir, output_file)
    
    if success:
        print("\n🎉 PDF-Generierung abgeschlossen!")
        print(f"📁 Ausgabedatei: {output_file}")
        print(f"📁 Template-Verzeichnis: {template_dir}")
        print(f"📄 Datenquelle: {data_file}")
        
        # Zeige generierte Datei an
        if output_file.exists():
            print(f"\n📊 PDF-Statistiken:")
            print(f"   - Dateigröße: {os.path.getsize(output_file) / 1024:.1f} KB")
            print(f"   - Erstellt am: {datetime.fromtimestamp(output_file.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print("\n❌ PDF-Generierung fehlgeschlagen!")
        sys.exit(1)

if __name__ == "__main__":
    main()