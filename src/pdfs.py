"""Erzeugt die PDFs zum Mitnehmen: pro Baustein, alle Folien, alle Fotos."""
import json, os, glob, re
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'downloads')
os.makedirs(OUT, exist_ok=True)

SEITEN = [
    ('spannungsfelder', '01 Unsere Spannungsfelder und Grundbeduerfnisse'),
    ('prioritaeten', '02 Prioritaeten klaeren'),
    ('antreiber', '03 Ihre Antreiber'),
    ('ich', '04 Transaktionsanalyse'),
    ('mails', '05 Mails, die ankommen'),
    ('grenzen', '06 Grenzen setzen'),
    ('feedback', '07 Feedback und Ueberzeugen'),
    ('gefuehle', '08 Befindlichkeiten und Gefuehle'),
    ('troika', '09 Troika-Beratung'),
    ('saetze', '10 Satzstarter'),
    ('hacknews', '11 Hack News'),
    ('meetings', '12 Meetings, die tragen'),
    ('entscheiden', '13 Gemeinsam entscheiden'),
    ('delegation', '14 Wer entscheidet was'),
    ('fragen', '15 Fragen, die weiterbringen'),
    ('quellen', '16 Quellen'),
]

CSS = """
nav.side,.topbar,.subnav,.noprint,#lightbox,.toast,#folView,.dlbar{display:none!important}
.layout{display:block!important}
main,.main{margin:0!important;padding:0!important}
section.page{display:none!important}
section.page.pdf-on{display:block!important;max-width:none!important}
.sub{display:block!important;margin-bottom:28px}
details{display:block}
textarea,input{border:1px solid #ccc!important}
.hero{break-inside:avoid}
.card,.task,.need,figure,.grow>div{break-inside:avoid}
.gallery{grid-template-columns:repeat(2,1fr)!important}
"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': 1000, 'height': 1400})
    pg.goto('file://' + os.path.join(ROOT, 'index.html'))
    pg.wait_for_timeout(800)
    pg.emulate_media(media='screen')
    pg.add_style_tag(content=CSS)
    for sid, name in SEITEN:
        pg.evaluate("""id => {
            document.querySelectorAll('section.page').forEach(s => s.classList.toggle('pdf-on', s.id === 'p-' + id));
            document.querySelectorAll('#p-' + id + ' details').forEach(d => d.open = true);
            document.querySelectorAll('#p-' + id + ' img[loading]').forEach(i => i.loading = 'eager');
            window.scrollTo(0, 0);
        }""", sid)
        pg.wait_for_timeout(700)
        pg.pdf(path=os.path.join(OUT, name + '.pdf'), format='A4', print_background=True,
               margin={'top': '14mm', 'bottom': '14mm', 'left': '12mm', 'right': '12mm'},
               display_header_footer=True, header_template='<span></span>',
               footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888;display:flex;align-items:center;justify-content:center;gap:6px"><span>Kommunikations-Bootcamp · Erstellt von Susanne Tours · Externe Vertragspartnerin der Haufe Akademie</span><img src="data:image/png;base64,'+__import__('base64').b64encode(open('bilder/haufe-logo.png','rb').read()).decode()+'" style="height:9px"></div>')
    b.close()

# Alle Folien in einem PDF
folien = sorted(glob.glob(os.path.join(ROOT, 'folien', '*.jpg')))
imgs = []
for f in folien:
    im = Image.open(f).convert('RGB'); im.thumbnail((1400, 1400)); imgs.append(im)
imgs[0].save(os.path.join(OUT, '00 Alle Folien.pdf'), save_all=True, append_images=imgs[1:], quality=72, resolution=150)

# Alle Fotos in einem PDF, mit Titel
from PIL import ImageDraw, ImageFont
src = open(os.path.join(ROOT, 'src', 'app.js'), encoding='utf-8').read()
i = src.index('const ERGEBNISSE = ') + len('const ERGEBNISSE = '); j = src.index('];', i) + 1
E = json.loads(src[i:j])
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
except Exception:
    font = ImageFont.load_default()
pages = []
for e in E:
    im = Image.open(os.path.join(ROOT, e['bild'])).convert('RGB'); im.thumbnail((1500, 1900))
    pgimg = Image.new('RGB', (1654, 2339), 'white')
    d = ImageDraw.Draw(pgimg); d.text((80, 70), e['titel'], fill=(111, 1, 245), font=font)
    pgimg.paste(im, ((1654 - im.width) // 2, 160))
    pages.append(pgimg)
pages[0].save(os.path.join(OUT, '17 Unsere Flipcharts und Pinnwaende.pdf'), save_all=True, append_images=pages[1:], quality=75, resolution=200)
print('ok', len(os.listdir(OUT)))
