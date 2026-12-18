"""Baut die Teilnehmerfolien als JPG (1600x900) im Haufe-Look. Aufruf: python3 src/folien.py"""
import base64, io, pathlib, qrcode, html
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'folien'
URL = 'https://kommunikations-bootcamp-begleitraum.netlify.app/#'
B = lambda n: (ROOT / 'bilder' / n).as_uri()
LOGO, LOGOW = B('haufe-logo.png'), B('haufe-logo-weiss.png')
FOCUS = {'ablauf':50,'augenhoehe':72,'beduerfnisse':50,'danach':58,'druck':68,'ergebnisse':62,'fragen':58,'grow':72,
         'korridor':78,'kurve':52,'perspektive':55,'saetze':70,'schweigen':70,'schwierig':72,'skillwill':60,'start':55,'startplan':55,'wandel':78,'erwartungen':50}

def qr(path):
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(URL + path); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color='#190333', back_color='white').save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

e = html.escape
ICON = B('haufe-icon.png')
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:900px;overflow:hidden;font-family:Arial,Helvetica,sans-serif;color:#190333;background:#fff;position:relative}
.ic{position:absolute;top:28px;right:32px;height:26px}
.foot{position:absolute;left:30px;bottom:16px;font-size:13px;color:#5B4F72}
.purple{background:#6F01F5;color:#fff}
.ph{position:absolute;inset:0;background-size:cover}
h1.t{position:absolute;left:30px;top:28px;font-size:42px;font-weight:400;max-width:1400px;line-height:1.2}
.lead{position:absolute;left:30px;top:92px;font-size:24px;color:#5B4F72;max-width:1400px}
"""

def page(body, white_icon=False, foot=True, icon=True):
    ic = f'<img class="ic" src="{ICON}" style="{"filter:brightness(0) invert(1)" if white_icon else ""}">' if icon else ''
    ft = '<div class="foot">Susanne Tours · susannetours.com</div>' if foot else ''
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{ic}{ft}</body></html>'

def title():
    return page(f'''<div class="ph" style="background-image:url({B('augenhoehe.jpg')});background-position:70% 30%"></div>
    <img src="{LOGOW}" style="position:absolute;top:40px;right:48px;height:36px">
    <div class="purple" style="position:absolute;left:58px;bottom:42px;width:860px;padding:38px 42px;border-radius:4px">
      <div style="font-size:50px;line-height:1.12">Kommunikations-Bootcamp für Führungskräfte</div>
      <div style="font-size:24px;margin-top:14px">Effizient und präzise kommunizieren</div>
      <div style="font-size:18px;margin-top:34px;line-height:1.5">Susanne Tours<br>Vertragspartnerin der Haufe Akademie</div></div>''', foot=False, icon=False)

def trainer():
    return page(f'''<h1 class="t">Ihre Trainerin</h1>
    <div style="position:absolute;left:30px;top:110px;right:30px;height:230px;background:#F3E7FF;border-radius:8px;display:flex;gap:36px;align-items:center;padding:30px 40px">
      <img src="{B('susanne.jpg')}" style="width:170px;height:170px;border-radius:50%;object-fit:cover;object-position:center top">
      <div><div style="font-size:30px;font-weight:700">Susanne Tours, Grafschaft bei Bonn</div>
      <div style="font-size:23px;margin-top:10px;line-height:1.45;max-width:1050px">Trainerin und Coach für Führung und Veränderung. Am liebsten arbeite ich mit Gruppen, mit echten Fällen und viel Praxis.</div>
      <div style="font-size:21px;margin-top:10px;color:#6F01F5;font-weight:700">Mit Führung Zukunft gestalten. · susannetours.com</div></div></div>
    <div class="purple" style="position:absolute;left:30px;top:370px;width:900px;bottom:56px;border-radius:8px;padding:32px 40px;font-size:23px;line-height:1.85">
      <b style="font-size:26px">Berufserfahrung</b><br>Über 20 Jahre Führungskräfte- und Organisationsentwicklung<br>Mehr als 10 Jahre eigene Führungsverantwortung<br>Change Lead bei der Fusion von TNT Express und FedEx<br>Lizenzierte Trainerin der Haufe Akademie</div>
    <div style="position:absolute;left:955px;right:30px;top:370px;bottom:56px;background:#190333;color:#fff;border-radius:8px;padding:32px 40px;font-size:23px;line-height:1.85">
      <b style="font-size:26px">Schwerpunkte</b><br>Kommunikation und Konflikte<br>Führung unter Druck<br>Psychologische Sicherheit<br>Transaktionsanalyse</div>''')

def agenda(tag, img, rows, pausen):
    lis = ''.join(f'<div style="display:flex;gap:30px;margin:0 0 16px"><span style="width:120px;opacity:.8">{z} Uhr</span><b>{e(t)}</b></div>' for z, t in rows)
    return page(f'''<div class="ph" style="right:auto;width:560px;background-image:url({B(img)});background-position:{FOCUS[img[:-4]]}% 30%"></div>
    <div style="position:absolute;left:46px;top:380px;color:#fff;font-size:60px;text-shadow:0 2px 12px #0008">{tag}</div>
    <div class="purple" style="position:absolute;left:560px;top:0;right:0;bottom:0;padding:90px 90px;font-size:25px">{lis}
    <div style="position:absolute;bottom:44px;left:90px;font-size:19px;opacity:.85">{pausen}</div></div>''', white_icon=True, foot=False)

def task(t, img, text, qrpath=None, zeit=None, phases=None):
    small = bool(phases)
    qs = 170 if small else 200
    q = f'<div style="margin-top:{18 if small else 24}px;display:flex;gap:22px;align-items:center"><img src="{qr(qrpath)}" style="width:{qs}px;height:{qs}px;border-radius:8px;background:#fff;padding:8px"><span style="font-size:20px;opacity:.9">Scannen und<br>direkt loslegen</span></div>' if qrpath else ''
    z = f'<p style="margin-top:18px;font-size:22px;opacity:.9">{e(zeit)}</p>' if zeit else ''
    body = ''.join(f'<p style="margin:0 0 14px">{x}</p>' for x in text)
    if phases and qrpath:
        q = f'<div style="margin-top:14px;display:flex;gap:22px;align-items:center"><img src="{qr(qrpath)}" style="width:150px;height:150px;border-radius:8px;background:#fff;padding:7px;flex:none"><div style="font-size:21px;line-height:1.4"><span style="opacity:.9">{e(zeit or "")}</span><br><b>Scannen und direkt loslegen</b></div></div>'
        z = ''
    if phases:
        body += ''.join(f'<div style="display:flex;gap:18px;align-items:flex-start;background:rgba(255,255,255,.12);border-radius:10px;padding:14px 18px;margin-bottom:10px"><div style="width:42px;height:42px;border-radius:50%;background:#fff;color:#6F01F5;font-size:22px;font-weight:700;display:grid;place-items:center;flex:none">{i}</div><div style="font-size:22px;line-height:1.35"><b>{h}</b><br>{x}</div></div>' for i, (h, x) in enumerate(phases, 1))
    return page(f'''<div class="ph" style="left:760px;background-image:url({B(img)});background-position:{FOCUS[img[:-4]]}% 25%"></div>
    <div class="purple" style="position:absolute;left:0;top:0;bottom:0;width:760px;padding:{"44px 48px 40px" if small else "64px 56px 50px"}">
      <div style="font-size:{40 if small else 48}px;line-height:1.12;margin-bottom:{20 if small else 28}px">{e(t)}</div>
      <div style="font-size:{25 if small else 27}px;line-height:1.42">{body}</div>{z}{q}</div>''', white_icon=True).replace('class="foot"', 'class="foot" style="color:#E6DDF5"')

def chapter(n, t):
    return page(f'''<div class="purple" style="position:absolute;left:30px;top:30px;right:30px;bottom:86px;border-radius:4px">
    <div style="position:absolute;left:46px;top:30px;font-size:160px;line-height:1">{n}</div>
    <div style="position:absolute;left:46px;bottom:40px;font-size:60px">{e(t)}</div></div>
    <img src="{LOGO}" style="position:absolute;right:36px;bottom:28px;height:32px">''', foot=False, icon=False)

def pause(t, zeit, img):
    return page(f'''<div class="ph" style="background-image:url({B(img)});background-position:{FOCUS[img[:-4]]}% 30%"></div>
    <div style="position:absolute;inset:0;background:#0b011899"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff">
    <div style="font-size:116px">{e(t)}</div><div style="font-size:36px;margin-top:14px">{e(zeit)}</div></div>''', white_icon=True, foot=False)

def hack(n, head, text, quelle, img):
    return page(f'''<div class="ph" style="left:1000px;background-image:url({B(img)});background-position:{FOCUS[img[:-4]]}% 25%"></div>
    <div style="position:absolute;left:0;top:0;bottom:0;width:1000px;background:#190333;color:#fff;padding:80px 70px">
      <div style="font-size:22px;letter-spacing:.18em;text-transform:uppercase;color:#D6B4FF;font-weight:700">Hack News {n}</div>
      <div style="font-size:64px;line-height:1.08;margin:26px 0 30px;font-weight:700">{e(head)}</div>
      <div style="font-size:29px;line-height:1.45;color:#EDE5FA">{e(text)}</div>
      <div style="position:absolute;left:70px;bottom:46px;font-size:18px;color:#BFAEDD">Quelle: {e(quelle)}</div></div>''', white_icon=True, foot=False)

def need(n, t, satz, img, items, kicker=None):
    rows_ = ''.join(f'<div style="margin-bottom:20px"><div style="font-size:20px;letter-spacing:.12em;text-transform:uppercase;color:#6F01F5;font-weight:700">{e(h)}</div><div style="font-size:25px;margin-top:4px;line-height:1.38;color:#190333">{e(x)}</div></div>' for h, x in items)
    return page(f'''<div style="position:absolute;left:30px;right:640px;top:40px"><div style="font-size:22px;letter-spacing:.18em;text-transform:uppercase;color:#5B4F72;font-weight:700">{e(kicker or f'Grundbedürfnis {n} von 5')}</div>
    <div style="font-size:{60 if len(t) < 30 else 46}px;line-height:1.1;margin:12px 0 10px;color:#190333">{e(t)}</div><div style="font-size:32px;color:#6F01F5;margin-bottom:30px">{e(satz) if kicker else "„" + e(satz) + "“"}</div>{rows_}</div>
    <div style="position:absolute;right:30px;top:40px;bottom:60px;width:580px;background:url({B(img)}) {FOCUS[img[:-4]]}% 25%/cover;border-radius:6px"></div>''')

def content(t, inner, lead=None):
    l = f'<div class="lead">{e(lead)}</div>' if lead else ''
    return page(f'<h1 class="t">{e(t)}</h1>{l}<div style="position:absolute;left:30px;right:30px;top:{160 if lead else 120}px;bottom:60px">{inner}</div>')

def steps(t, items, img=None):
    rows_ = ''.join(f'<div style="display:flex;gap:26px;align-items:flex-start;margin-bottom:22px"><div style="width:64px;height:64px;border-radius:50%;background:#6F01F5;color:#fff;font-size:30px;font-weight:700;display:grid;place-items:center;flex:none">{i+1}</div><div><div style="font-size:30px;font-weight:700">{e(h)}</div><div style="font-size:24px;margin-top:4px;line-height:1.4;color:#3d3155">{e(x)}</div></div></div>' for i, (h, x) in enumerate(items))
    w = 'right:620px' if img else 'right:30px'
    im = f'<div style="position:absolute;right:30px;top:120px;bottom:60px;width:560px;background:url({B(img)}) {FOCUS[img[:-4]]}% 25%/cover;border-radius:6px"></div>' if img else ''
    return page(f'<h1 class="t">{e(t)}</h1><div style="position:absolute;left:30px;{w};top:130px">{rows_}</div>{im}')

def cards(items, cols=3, dark=False):
    c = ''.join(f'<div style="background:{"#190333" if dark else "#F3E7FF"};color:{"#fff" if dark else "#190333"};border-radius:10px;padding:30px 32px"><div style="font-size:30px;font-weight:700;color:{"#D6B4FF" if dark else "#6F01F5"};margin-bottom:12px">{e(h)}</div><div style="font-size:25px;line-height:1.42">{x}</div></div>' for h, x in items)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:20px">{c}</div>'

def rows(items):
    return ''.join(f'<div style="display:flex;gap:24px;align-items:center;background:{bg};color:{fg};border-radius:10px;padding:26px 32px;margin-bottom:16px"><span style="width:50px;height:50px;border-radius:50%;background:{dot};flex:none"></span><div><div style="font-size:31px;font-weight:700">{e(h)}</div><div style="font-size:25px;margin-top:6px;line-height:1.4">{e(x)}</div></div></div>' for h, x, bg, dot, fg in items)

def quote(text):
    return f'<div style="margin-top:34px;background:#190333;color:#fff;border-radius:10px;padding:34px 40px;font-size:34px;line-height:1.35">{text}</div>'

def end():
    return page(f'''<div class="ph" style="background-image:url({B('start.jpg')});background-position:55% 30%"></div>
    <div style="position:absolute;inset:0;background:#19033399"></div>
    <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center">
    <div style="font-size:104px">Danke!</div><div style="font-size:34px;margin-top:18px">Kommen Sie gut durch die Feiertage.</div>
    <div style="font-size:24px;margin-top:40px;opacity:.9">Susanne Tours · susannetours.com</div></div>''', white_icon=True, foot=False)

TREPPE = [
 ('Ich arbeite mit', 'Ich arbeite fachlich voll mit. Führung läuft nebenbei. Oft bin ich die beste Fachkraft im Team.', 'Ich bearbeite selbst Vorgänge wie alle anderen.'),
 ('Alle fragen mich', 'Ich bin für alles die Anlaufstelle. Ohne mich läuft wenig. Ich entscheide fast alles selbst. Für Führungsaufgaben bleibt wenig Zeit.', 'Jede Rückfrage landet auf meinem Tisch.'),
 ('Ich regle die Abläufe', 'Zuständigkeiten, Vertretungen und Abläufe sind geklärt. Ich lege fest, was getan wird und wie.', 'Es gibt einen Vertretungsplan und klare Wege für jeden Vorgang.'),
 ('Wir arbeiten nach Zielen', 'Ich sage, was erreicht werden soll. Wie, entscheidet das Team selbst. Ich habe Zeit, den Bereich weiterzuentwickeln.', '„Anträge sind in zwei Wochen bearbeitet.“ Wie, regelt das Team.'),
 ('Wir wissen, wofür', 'Das Team organisiert sich weitgehend selbst. Ich sorge für Sinn, Zusammenhalt und den Blick aufs Ganze.', 'Das Team weiß, wofür es da ist, und verteilt Aufgaben selbst.'),
]
def treppe():
    cols = ''
    for i, (h, x, bsp) in enumerate(TREPPE):
        hgt = 470 + i * 60
        bg = [LAV, '#E2CCFF', '#BA81FF', '#9746FA', VI][i]
        fg = DK if i < 2 else '#fff'
        cols += f'<div style="flex:1;height:{hgt}px;background:{bg};color:{fg};border-radius:12px 12px 0 0;padding:22px 22px"><div style="font-size:44px;font-weight:700;line-height:1">{i+1}</div><div style="font-size:25px;font-weight:700;margin:10px 0 10px;line-height:1.15">{e(h)}</div><div style="font-size:19px;line-height:1.35">{e(x)}</div><div style="font-size:17px;line-height:1.35;margin-top:12px;padding-top:10px;border-top:1px solid {"#19033333" if i < 2 else "#ffffff66"};font-style:italic">z. B. {e(bsp)}</div></div>'
    return page(f'<h1 class="t">Wo steht Ihr Team?</h1><div style="position:absolute;left:30px;right:30px;bottom:60px;display:flex;gap:14px;align-items:flex-end">{cols}</div><div style="position:absolute;right:32px;bottom:18px;font-size:14px;color:#5B4F72">nach feinherb</div>')

T1 = [('10:00','Ankommen im Gespräch'),('10:20','Wo steht Ihr Team?'),('10:40','Unsere Spannungsfelder'),('11:30','Was wir alle brauchen'),('11:45','Prioritäten klären'),('13:30','Ihre Antreiber'),('13:45','Aus welchem Ich sprechen Sie?'),('14:05','Mails, die ankommen'),('15:30','Grenzen setzen'),('17:00','Regeln für Erreichbarkeit'),('17:20','Tagesabschluss'),('17:45','Ende')]
T2 = [('09:00','Rückblick'),('09:15','Aus welchem Ich sprechen Sie?'),('10:00','Ihre Antreiber'),('10:15','Mails, die ankommen'),('11:15','Mails mit Ziel'),('12:00','Grenzen setzen'),('13:30','Feedback: sagen, was nicht passt'),('14:10','Wann ist Schluss?'),('14:45','Troika-Beratung'),('15:15','Mein Plan'),('16:00','Ende')]
LAV, DK, VI, RED = '#F3E7FF', '#190333', '#6F01F5', '#CB0101'

SLIDES = [
 title(), trainer(),
 agenda('Tag 1', 'perspektive.jpg', T1, 'Kaffee 11:15 und 15:15 Uhr · Mittag 12:30 bis 13:30 Uhr'),
 chapter(1, 'Unsere Spannungsfelder'),
 task('Ankommen', 'erwartungen.jpg', ['Schreiben Sie auf Moderationskarten, eine Antwort pro Karte:', '1. Wer sind Sie, wofür sind Sie zuständig?<br>2. Wann klappt Kommunikation in Ihrem Bereich richtig gut?<br>3. Was macht sie gerade schwer?', '<b>Dann kommen Sie nach vorn, hängen Ihre Karten an die Pinnwand und stellen sich dabei vor.</b>']),
 need(0, 'Warum die Grundbedürfnisse?', 'Fünf psychologische Grundbedürfnisse nach Denis Mourlane', 'grow.jpg', [('Wenn Sie sich selbst führen', 'Sie verstehen, warum Sie getriggert sind. Dann reagieren Sie bewusst, statt sich treiben zu lassen.'), ('Wenn Sie andere führen', 'Hinter Ärger, Rückzug oder Widerstand steckt meist ein Bedürfnis, das zu kurz kommt. Wer es erkennt, kann es ansprechen, statt über das Verhalten zu streiten.'), ('Im Gespräch', 'Sie bleiben klar in der Sache und wertschätzend zum Menschen.')], kicker='Was wir alle brauchen'),
 need(1, 'Bindung', 'Ich gehöre dazu.', 'augenhoehe.jpg', [('Was dahinter steckt', 'Wir wollen dazugehören, Vertrauen spüren und uns auf andere verlassen können.'), ('Wenn es zu kurz kommt', 'Übergangen werden, ausgeschlossen sein, Kritik vor anderen. Wir ziehen uns zurück oder gehen in den Angriff.'), ('Was das für Ihre Gespräche heißt', 'Grenzen setzen, ohne die Beziehung aufzugeben. Und dafür sorgen, dass nach einem schwierigen Gespräch nichts zwischen uns bleibt.')]),
 need(2, 'Orientierung und Kontrolle', 'Ich verstehe, was passiert, und kann etwas tun.', 'fragen.jpg', [('Was dahinter steckt', 'Orientierung: Ich verstehe, was passiert und was von mir erwartet wird. Kontrolle: Ich kann Einfluss nehmen und mitentscheiden.'), ('Wenn es zu kurz kommt', 'Überraschungen, unklare Zuständigkeiten, Erwartungen, die niemand ausspricht.'), ('Was das für Ihre Gespräche heißt', 'Erwartungen klären. Sagen, worum es geht und wie es weitergeht. Ein klarer Einstieg gibt beiden Seiten Halt.')]),
 need(3, 'Selbstwertschutz und Selbstwerterhöhung', 'Ich bin etwas wert und werde gesehen.', 'perspektive.jpg', [('Was dahinter steckt', 'Selbstwertschutz: Wir wollen nicht abgewertet werden und unser Gesicht wahren. Selbstwerterhöhung: Wir wollen anerkannt werden, wachsen und Erfolge sehen.'), ('Wenn es zu kurz kommt', 'Abwertung, Besserwissen, das Gesicht verlieren. Dann geht es ums Rechthaben, nicht mehr um die Sache.'), ('Was das für Ihre Gespräche heißt', 'Jemandem sagen, dass er falsch liegt, ohne ihn abzuwerten. Wertschätzend bleiben und sich trotzdem nicht alles gefallen lassen.')]),
 need(4, 'Lustgewinn und Unlustvermeidung', 'Die Arbeit tut mir gut.', 'wandel.jpg', [('Was dahinter steckt', 'Lustgewinn: Wir suchen Freude, Sinn und Erfolgserlebnisse. Unlustvermeidung: Wir meiden Ärger, Überlastung und Dinge, die nur nerven.'), ('Wenn es zu kurz kommt', 'Dauerdruck, Dinge, die nur nerven, keine Erfolge. Unter Druck reagieren wir schneller gereizt.'), ('Was das für Ihre Gespräche heißt', 'Erkennen, was uns triggert. Und merken, wann ein Gespräch eine Pause braucht.')]),
 need(5, 'Kohärenz', 'Es passt zusammen.', 'startplan.jpg', [('Was dahinter steckt', 'Was wir tun, passt zu unseren Werten, zu unserer Rolle und zu dem, was wir für richtig halten.'), ('Wenn es zu kurz kommt', 'Wenn wir gegen die eigenen Werte oder die eigene Rolle handeln sollen. Wenn Entscheidungen keinen Sinn ergeben.'), ('Was das für Ihre Gespräche heißt', 'Ich muss nicht alle Erwartungen erfüllen. Was passt zu mir und zu meiner Rolle?')]),
 content('Was wir alle brauchen', cards([('Bindung', 'Ich gehöre dazu.'), ('Orientierung und Kontrolle', 'Ich verstehe, was passiert.'), ('Selbstwertschutz und Selbstwerterhöhung', 'Ich bin etwas wert und werde gesehen.'), ('Lustgewinn und Unlustvermeidung', 'Die Arbeit tut mir gut.'), ('Kohärenz', 'Es passt zusammen.')], cols=3), 'Kommt ein Bedürfnis zu kurz, sind wir getriggert. Das gilt für Sie und für Ihr Gegenüber.'),
 task('Was brauche ich, was braucht mein Gegenüber?', 'beduerfnisse.jpg', ['Sie schauen mit den Grundbedürfnissen auf eine echte Situation, die für Sie schwierig war.'], None, 'Zeit: 20 Minuten · Ergebnis: ein neuer Blick auf Ihre Situation', phases=[('Allein · 3 Minuten', 'Denken Sie an eine Situation der letzten Wochen, die für Sie schwierig war und auf die Sie noch einmal schauen möchten. Welches Bedürfnis kam bei Ihnen zu kurz?'), ('Zu zweit · 10 Minuten', 'Erzählen Sie sich Ihre Situationen. Dann wechseln Sie die Seite: Welches Bedürfnis Ihres Mitarbeiters oder Gesprächspartners kam sehr wahrscheinlich zu kurz? Was hätte geholfen?'), ('Alle · 7 Minuten', 'Was ändert sich, wenn Sie hinter dem Verhalten das Bedürfnis sehen?')]),
 task('Was können wir tun?', 'ergebnisse.jpg', ['Jede Gruppe übernimmt ein Grundbedürfnis: Bindung · Orientierung und Kontrolle · Selbstwertschutz und Selbstwerterhöhung · Lustgewinn und Unlustvermeidung.'], None, 'Ergebnis: Ideen für jedes Grundbedürfnis am Flipchart', phases=[('In der Gruppe', '<b>Was können wir tun, um „Ihr“ Grundbedürfnis in unserer Verantwortung sicherzustellen?</b><br>Sammeln Sie konkrete Ideen für Ihr Team am Flipchart.'), ('Alle', 'Jede Gruppe stellt ihre Ideen vor. Zum Schluss ergänzen wir gemeinsam das fünfte Bedürfnis: Kohärenz.')]),
 treppe(),
 task('Wo steht Ihr Team?', 'korridor.jpg', ['Scannen Sie den QR-Code und lesen Sie die fünf Stufen.', 'Tippen Sie zwei Stufen an:<br><b>Wo steht Ihr Team heute?<br>Wo soll es in einem Jahr stehen?</b>', 'Ihre Auswahl ist anonym. Sie können sie jederzeit ändern.', 'Danach schauen wir uns gemeinsam das Ergebnis der Gruppe an.'], 'spannungsfelder?sub=treppe', 'Zeit: 5 Minuten'),
 task('Was steht im Weg?', 'grow.jpg', ['Was braucht Ihr Team, um eine Stufe höher zu kommen?'], None, 'Zeit: 15 Minuten', phases=[('Allein · 3 Minuten', 'Denken Sie an Zuständigkeiten, Vertretungen, Abläufe und Absprachen. Was fehlt, was bremst?'), ('Zu dritt · 10 Minuten', 'Erzählen Sie sich reihum: Wo steht mein Team, wo soll es hin, was steht im Weg? Schreiben Sie Ihre Hürden auf, eine Hürde pro Karte, in Stichworten.'), ('Alle · 2 Minuten', 'Hängen Sie Ihre Karten zu den anderen an die Pinnwand. Damit arbeiten wir gleich weiter.')]),
 task('Aus Karten werden Fragen', 'fragen.jpg', ['Sortieren Sie alle Karten an der Pinnwand.', 'Formulieren Sie für jede Gruppe die Spannung dahinter:', '<b>„Wie können wir … und gleichzeitig …?“</b>', 'Danach drei Punkte pro Person: Was kostet uns am meisten Kraft?'], None, 'Zeit: 30 Minuten in Gruppen'),
 pause('Kaffeepause', '11:15 bis 11:30 Uhr', 'saetze.jpg'),
 chapter(2, 'Prioritäten klären'),
 task('Unsere heimlichen Regeln', 'druck.jpg', ['<b>Nach welchen Regeln priorisieren Sie eigentlich jetzt schon?</b>', 'Niemand hat sie eingeführt. Trotzdem entscheiden sie jeden Tag, was zuerst drankommt.', '<span style="opacity:.85">Zum Beispiel:</span><br>„Wer zuerst kommt, kommt zuerst dran.“<br>„Steht ‚dringend‘ im Betreff, springt es nach vorn.“<br>„Fragt die Geschäftsführung nach, wird neu sortiert.“', 'Rufen Sie rein, was bei Ihnen gilt. Wir sammeln am Flipchart.<br><b>Wem nützt die Regel? Wem schadet sie?</b>'], None, 'Zeit: 10 Minuten'),
 hack(1, 'Alle 2 Minuten eine Störung', 'Wer mit Microsoft 365 arbeitet, wird im Schnitt alle zwei Minuten unterbrochen. 275-mal am Tag. Dazu kommen täglich 117 Mails und 153 Teams-Nachrichten.', 'Microsoft Work Trend Index 2025', 'korridor.jpg'),
 hack(2, 'Gesagt ist nicht verstanden', 'Führungskräfte sollten die fünf wichtigsten Prioritäten ihres Unternehmens nennen. Sie hatten fünf Versuche. Nur 55 % trafen auch nur eine davon.', 'Sull, Homkes und Sull, Harvard Business Review 2015', 'startplan.jpg'),
 content('Prioritäten entstehen im Gespräch', cards([('Nach oben', '„Wenn ich das bis Freitag mache, bleibt der Bericht liegen. Was ist Ihnen wichtiger?“'), ('Zur Seite', '„Was passiert, wenn es erst nächste Woche kommt?“'), ('Im Team', '„Zuerst kommt der Haushalt, weil die Frist am Freitag ist. Die Ablage hat Zeit bis Januar.“')], cols=3) + quote('„Was passiert, wenn das eine Woche liegen bleibt?“')),
 task('Das Gespräch über Prioritäten', 'korridor.jpg', ['Prioritäten entstehen im Gespräch: nach oben, zur Seite, im Team. Sie schreiben die Sätze für ein echtes Gespräch, das bei Ihnen ansteht.'], None, 'Zeit: 30 Minuten · Ergebnis: Satzkarten an der Pinnwand', phases=[('Allein · 3 Minuten', 'Welches Gespräch über Prioritäten steht bei Ihnen an? Mit Ihrer Leitung, mit einem anderen Bereich oder in Ihrem Team?'), ('Zu dritt · 20 Minuten', 'Eine Person schildert ihre Situation in zwei Minuten. Dann schreiben Sie gemeinsam auf eine Moderationskarte: Was frage ich? Was biete ich im Tausch an? Was vereinbaren wir? Danach die nächste Person.'), ('Alle · 7 Minuten', 'Hängen Sie Ihre Karten an die Pinnwand, sortiert nach oben, zur Seite, im Team. Welche Sätze nehmen Sie mit?')]),
 task('Das Minimum, das alle tragen', 'ergebnisse.jpg', ['Wann sind wir erreichbar, und wie? Sie einigen sich auf wenige Regeln, die wirklich alle einhalten.'], None, 'Zeit: 20 Minuten · Ergebnis: Mindestregeln für Ihre Teamrunde', phases=[('In der Gruppe · 5 Minuten', 'Sammeln Sie am Flipchart alle Regeln, die Ihnen einfallen: Kanal, Antwortzeit, Feierabend, Kopie an alle, Betreff.'), ('In der Gruppe · 10 Minuten', 'Streichen Sie, bis nur das Minimum bleibt: höchstens drei „Das tun wir immer“ und drei „Das tun wir nie“.'), ('Alle · 5 Minuten', 'Die Gruppen stellen ihre Regeln vor. Jede Person nimmt sich zwei für ihr Team mit.')]),
 task('Was hat sich verschoben?', 'skillwill.jpg', ['Der erste Tag ist vorbei. Wir schauen zurück auf die Spannungsfelder von heute Morgen.'], None, 'Zeit: 20 Minuten', phases=[('Allein · 3 Minuten', 'Gehen Sie an der Pinnwand mit den Spannungsfeldern entlang. Was hat sich heute für Sie verschoben? Was sehen Sie jetzt anders?'), ('Alle · 15 Minuten', 'Reihum ein Satz pro Person. Wir hören nur zu, ohne zu kommentieren.'), ('Für heute Abend', 'Eine Sache aus dem Tag, die Sie morgen früh schon anders machen wollen.')]),
 agenda('Tag 2', 'beduerfnisse.jpg', T2, 'Kaffee 11:00 und 14:30 Uhr · Mittag 12:30 bis 13:30 Uhr'),
 task('Guten Morgen', 'startplan.jpg', ['Bevor es weitergeht, holen wir den ersten Tag zurück in den Raum.'], None, 'Zeit: 20 Minuten · Ergebnis: Mindmap von Tag 1', phases=[('Zu zweit · 5 Minuten', 'Was ist von gestern hängen geblieben? Was haben Sie seit gestern Abend schon anders gemacht oder anders gesehen?'), ('Alle · 15 Minuten', 'Rufen Sie rein, was Ihnen eingefallen ist. Ich sammle alles in einer Mindmap am Flipchart.')]),
 chapter(3, 'Aus welchem Ich sprechen Sie?'),
 task('Wie wirkt dieser Satz?', 'saetze.jpg', ['Drei Sätze, wie sie in jedem Team fallen:', '„Das hätte ich schon gestern gebraucht.“<br>„Kein Problem, ich mach das noch schnell.“<br>„Bis Freitag schaffe ich es, heute nicht. Was ist Ihnen wichtiger?“'], None, 'Zeit: 10 Minuten', phases=[('Allein · 2 Minuten', 'Lesen Sie die drei Sätze. Wie wirkt jeder auf Sie? Was löst er bei Ihnen aus?'), ('Alle · 8 Minuten', 'Rufen Sie rein, was Sie spüren. Welche Antwort möchten Sie auf jeden Satz am liebsten geben?')]),
 content('Die fünf Ich-Zustände', cards([('Kritisches Eltern-Ich', '„Wie bereits MEHRFACH erwähnt …“'), ('Fürsorgliches Eltern-Ich', '„Lassen Sie mal, ich kümmere mich drum.“'), ('Erwachsenen-Ich', '„Ich brauche bis Freitag die Zahlen. Passt das?“'), ('Angepasstes Kind', '„Sorry für die Störung, nur wenn es passt …“'), ('Freies Kind', '„Ernsthaft?!?!“')], cols=3)),
 content('Drei Arten von Transaktionen', rows([('Parallel', '„Bis wann brauchen Sie das?“ „Bis Freitag.“ Das Gespräch läuft.', LAV, VI, DK), ('Gekreuzt', '„Bis wann brauchen Sie das?“ „Immer muss ich alles sofort machen!“ Das Gespräch kippt.', LAV, RED, DK), ('Verdeckt', '„Ist die Liste schon fertig?“ Gemeint ist: „Sie sind wieder zu spät.“ Gesagt ist das eine, gemeint das andere.', DK, VI, '#fff')]), 'Jede Aussage lädt zu einer Antwort ein. Passt die Antwort nicht, kippt das Gespräch.'),
 content('Unter Druck', rows([('Kritisches Eltern-Ich', '„Das muss bis morgen perfekt sein.“ Andere fühlen sich abgewertet.', LAV, RED, DK), ('Angepasstes Kind', '„Klar, mach ich noch.“ Sie lassen sich treiben.', LAV, VI, DK), ('Erwachsenen-Ich', '„Bis Freitag ja, heute nicht. Was hat Vorrang?“ Klar, freundlich, bestimmt.', DK, VI, '#fff')]), 'Antreiber schieben uns aus dem Erwachsenen-Ich heraus.'),
 chapter(4, 'Ihre Antreiber'),
 task('Ihr Antreibertest', 'kurve.jpg', ['Was treibt Sie an, wenn es eng wird? Der Test zeigt Ihnen Ihre stärksten Antreiber. Das Ergebnis sehen nur Sie.'], 'antreiber', 'Zeit: 10 Minuten · Ergebnis: Ihre zwei stärksten Antreiber', phases=[('Allein · 8 Minuten', 'Scannen Sie den QR-Code. Bewerten Sie die 50 Aussagen von 1 bis 5. Antworten Sie spontan, nicht so, wie Sie gern wären.'), ('Allein · 2 Minuten', 'Schauen Sie sich Ihr Ergebnis an. Welche zwei Antreiber sind am stärksten? Kennen Sie sie aus Ihrem Alltag?')]),
 content('Die fünf Antreiber', cards([('Sei perfekt', 'Gut genug ist gut genug.'), ('Beeil dich', 'Ich darf mir Zeit nehmen.'), ('Streng dich an', 'Ich darf es mir leicht machen.'), ('Mach es allen recht', 'Ich darf Nein sagen und bleibe okay.'), ('Sei stark', 'Ich darf um Hilfe bitten.')], cols=3), 'Jeder Antreiber hat einen Satz, der entlastet.'),
 chapter(5, 'Mails, die ankommen'),
 hack(3, 'Der Dringlichkeitsirrtum', 'Wer eine Mail bekommt, glaubt, die Absenderin erwarte eine schnellere Antwort, als sie es tut. Ein Satz zur erwarteten Antwortzeit nimmt den Druck raus.', 'Giurge und Bohns 2021, acht Experimente', 'schwierig.jpg'),
 task('Als Empfänger lesen', 'skillwill.jpg', ['An der Pinnwand hängen sechs Mails aus dem Arbeitsalltag. Sie lesen sie so, wie sie bei Ihnen ankommen würden.'], None, 'Zeit: 25 Minuten · Ergebnis: Ihre Regeln für gute Mails', phases=[('Zu dritt · 15 Minuten', 'Gehen Sie von Mail zu Mail. Fragen Sie bei jeder: Was kostet mich diese Mail? Was soll ich tun, und bis wann? Aus welchem Ich-Zustand ist sie geschrieben?'), ('Zu dritt · 5 Minuten', 'Was macht eine Mail gut? Schreiben Sie Ihre drei wichtigsten Regeln auf Karten.'), ('Alle · 5 Minuten', 'Alle Regeln an die Pinnwand. Was taucht mehrfach auf?')]),
 task('Welcher Antreiber schreibt hier?', 'startplan.jpg', ['Antreiber zeigen sich auch in Mails. Hinter jeder Mail steckt ein Mensch mit seinem Antreiber. Und jede Mail weckt auch Ihren.'], 'antreiber?sub=amails', 'Zeit: 10 Minuten · Ergebnis: Sie erkennen den Antreiber Ihres Gegenübers und wissen, was Ihrer anspringt', phases=[('Zu zweit · 4 Minuten', 'Lesen Sie die fünf Mails im Begleitraum. Welcher Antreiber schreibt jeweils? Dann decken Sie auf.'), ('Zu zweit · 4 Minuten', 'Nehmen Sie eine Mail. Was braucht diese Person von Ihnen? Wie antworten Sie, damit es bei ihr ankommt, ohne dass Sie sich treiben lassen?'), ('Allein · 2 Minuten', 'Welche Mail trifft bei Ihnen einen Nerv? Welcher eigene Antreiber springt an?')]),
 pause('Kaffeepause', '11:00 bis 11:15 Uhr', 'ergebnisse.jpg'),
 steps('GROW in Mails', [('Goal · Ziel', 'Was will ich mit dieser Mail erreichen? Das steht im ersten Satz.'), ('Reality · Lage', 'Was ist der Stand? Nur das, was der Empfänger dafür braucht.'), ('Options · Möglichkeiten', 'Was ist möglich? Welche Wahl hat der Empfänger?'), ('Way forward · Nächster Schritt', 'Wer macht was bis wann?')], 'grow.jpg'),
 task('Mail-Pingpong', 'fragen.jpg', ['Ein Mailverlauf, wie er in jedem Team vorkommt. Mit jeder Antwort rückt das Ziel weiter weg.'], 'mails?sub=pingpong', 'Zeit: 35 Minuten · Ergebnis: eine Antwort, die zum Ziel zurückführt', phases=[('Zu zweit · 10 Minuten', 'Scannen Sie den QR-Code. Lesen Sie den Verlauf Mail für Mail. Halten Sie nach jeder Mail an: Welches Ziel verfolgt diese Mail? Aus welchem Ich ist sie geschrieben?'), ('Zu dritt · 15 Minuten', 'Was war das ursprüngliche Ziel? Welches Ziel können wir jetzt noch erreichen? Schreiben Sie die Antwort von Frau Berger nach GROW, das Ziel im ersten Satz.'), ('Alle · 10 Minuten', 'Lesen Sie Ihre Antworten vor. Woran merken Sie im eigenen Postfach, dass das Ziel verloren geht?')]),
 content('Das Wichtigste zuerst', ''.join(f'<div style="display:flex;gap:26px;align-items:center;background:#fff;border:1px solid #E3DCEF;border-radius:10px;padding:20px 26px;margin-bottom:14px"><div style="width:80px;height:80px;border-radius:12px;background:#6F01F5;color:#fff;font-size:42px;font-weight:700;display:grid;place-items:center;flex:none">{l}</div><div><div style="font-size:30px;font-weight:700">{h}</div><div style="font-size:24px;margin-top:4px">{x}</div></div></div>' for l, h, x in [('G', 'Was soll passieren?', 'Der erste Satz: „Ich brauche von Ihnen … bis …“'), ('R', 'Was muss die Person wissen?', 'Nur das Nötigste.'), ('O', 'Gibt es eine Wahl?', 'Wenn nicht, weglassen.'), ('W', 'Wer macht was bis wann?', 'Klar am Ende, mit Antwortzeit.')])),
 chapter(6, 'Grenzen setzen'),
 task('Eine echte Anfrage', 'schwierig.jpg', ['Freundlich, aber bestimmt Nein sagen. Sie arbeiten mit Anfragen, die es wirklich gab, und vergleichen drei Arten zu antworten.'], None, 'Zeit: 25 Minuten · Ergebnis: eine Antwort, die wirkt', phases=[('Allein · 3 Minuten', 'Schreiben Sie eine echte Anfrage der letzten Wochen auf eine Moderationskarte, bei der Sie lieber Nein gesagt hätten. Ohne Namen. Die Karten werden gemischt.'), ('In der Gruppe · 17 Minuten', 'Ziehen Sie eine fremde Karte. Schreiben Sie drei Antworten darauf: aus dem angepassten Kind, aus dem kritischen Eltern-Ich, aus dem Erwachsenen-Ich.'), ('Alle · 5 Minuten', 'Lesen Sie Ihre drei Antworten vor. Welche wirkt wie? Welche würden Sie selbst gern hören?')]),
 content('Als wer spreche ich?', f'''<div style="display:flex;gap:60px;align-items:center"><svg viewBox="0 0 320 320" style="width:520px;flex:none"><circle cx="160" cy="160" r="150" fill="#F3E7FF" stroke="#6F01F5" stroke-width="2"/><circle cx="160" cy="185" r="105" fill="#D9BCFD"/><circle cx="160" cy="215" r="62" fill="#6F01F5"/><text x="160" y="52" text-anchor="middle" font-family="Arial" font-weight="700" font-size="20" fill="#190333">Rolle</text><text x="160" y="128" text-anchor="middle" font-family="Arial" font-weight="700" font-size="20" fill="#190333">Person</text><text x="160" y="222" text-anchor="middle" font-family="Arial" font-weight="700" font-size="17" fill="#fff">Persönlichkeit</text></svg>
  <div style="flex:1">{rows([('Rolle', '„Als Führungskraft bin ich verantwortlich für …“', LAV, VI, DK), ('Person', '„Als Kollegin würde ich Ihnen gern helfen.“', LAV, '#9746FA', DK), ('Persönlichkeit', '„Als Mensch kann ich Sie gut verstehen.“', LAV, DK, DK)])}</div></div><div style="font-size:20px;color:#6b5a85;margin-top:24px">Modell nach Nowak (2015)</div>'''),
 content('Rolle · Verantwortung · Handeln', rows([('Rolle', 'Als wer bin ich gerade hier?', LAV, VI, DK), ('Verantwortung', 'Wofür stehe ich in dieser Rolle ein, und wofür nicht?', LAV, VI, DK), ('Handeln', 'Was tue ich deshalb, und was lasse ich?', DK, VI, '#fff')])),
 task('Zwei Ebenen, eine Antwort', 'perspektive.jpg', ['Als wer sprechen Sie, wenn Sie Nein sagen? Sie trennen den Menschen von der Rolle.'], None, 'Zeit: 15 Minuten · Ergebnis: eine klare Antwort auf zwei Ebenen', phases=[('In der Gruppe · 8 Minuten', 'Nehmen Sie Ihre Antwort aus dem Erwachsenen-Ich. Schreiben Sie sie auf eine neue Karte, mit getrennten Ebenen:<br><b>„Als Mensch verstehe ich …, als Führungskraft entscheide ich …“</b>'), ('In der Gruppe · 4 Minuten', 'Legen Sie beide Karten nebeneinander. Welche ist klarer? Wo vermischt es sich, etwa bei „Eigentlich würde ich ja gern, aber …“?'), ('Alle · 3 Minuten', 'Die Karte geht zurück an die Person, die die Anfrage geschrieben hat.')]),
 content('Ja · Nein · Ja', rows([('Ja zu dem, was Ihnen wichtig ist', '„Mir ist wichtig, dass die Anfragen heute beantwortet werden.“', LAV, VI, DK), ('Ein klares Nein', '„Deshalb übernehme ich den Bericht nicht bis morgen.“', DK, RED, '#fff'), ('Ja zu einem Angebot', '„Bis Freitag kann ich ihn Ihnen schicken.“', LAV, VI, DK)])),
 pause('Mittagspause', '12:30 bis 13:30 Uhr', 'start.jpg'),
 chapter(7, 'Feedback und Überzeugen'),
 hack(7, 'Feedback ist gefragter, als wir denken', 'Nur 2,6 Prozent sagten einer Person, dass sie etwas im Gesicht hatte. Wir unterschätzen, wie sehr andere ein konstruktives Feedback wollen.', 'Abi-Esber u. a. 2022', 'schweigen.jpg'),
 steps('Feedback in drei Teilen', [('Beobachtung', '„In den letzten drei Teamrunden sind Sie nach 20 Minuten gegangen.“'), ('Wirkung', '„Uns fehlen dann Ihre Infos bei den Entscheidungen.“'), ('Wunsch', '„Ich wünsche mir, dass Sie bleiben. Sonst sagen Sie mir bitte vorher Bescheid.“')], 'schweigen.jpg'),
 task('Das Feedback, das Sie vor sich herschieben', 'kurve.jpg', ['Es gibt ein Feedback, das schon lange fällig ist. Sie schreiben es so, dass Sie es nächste Woche geben können.'], 'feedback', 'Zeit: 20 Minuten · Ergebnis: Ihr Feedback, bereit zum Geben', phases=[('Allein · 10 Minuten', 'Scannen Sie den QR-Code. Schreiben Sie Ihr Feedback in drei Teilen: Was habe ich beobachtet? Was bewirkt es? Was wünsche ich mir? Ohne Namen.'), ('Zu zweit · 10 Minuten', 'Lesen Sie sich Ihre Entwürfe gegenseitig vor. Kommt es aus dem Erwachsenen-Ich? Sprechen Sie aus Ihrer Rolle oder als gekränkte Person?')]),
 task('Die 60-Sekunden-Botschaft', 'fragen.jpg', ['Sie haben ein Anliegen an Ihre Leitung und eine Minute Zeit. Sie bereiten es vor und sagen es einmal.'], 'feedback?sub=botschaft', 'Zeit: 25 Minuten · Ergebnis: eine Botschaft, die ankommt', phases=[('Allein · 8 Minuten', 'Scannen Sie den QR-Code. Schreiben Sie Ihr echtes Anliegen in drei Teilen: die Botschaft zuerst, zwei Gründe, der nächste Schritt.'), ('Zu dritt · je 5 Minuten', 'Sagen Sie Ihre Botschaft einmal, in höchstens 60 Sekunden. Die anderen sagen je einen Satz: Was ist angekommen?'), ('Allein · 2 Minuten', 'Was ändern Sie, bevor Sie es wirklich sagen?')]),
 task('Wann ist Schluss?', 'schwierig.jpg', ['Manche Gespräche kippen. Woran merken Sie das rechtzeitig?'], None, 'Zeit: 20 Minuten · Ergebnis: Signale und Sätze', phases=[('Allein · 3 Minuten', 'Denken Sie an ein Gespräch, das gekippt ist. Woran hätten Sie es früher merken können? Ein Signal pro Karte.'), ('In der Gruppe · 8 Minuten', 'Sortieren Sie Ihre Karten: Was merke ich bei mir? Was merke ich beim Gegenüber? Was passiert im Gespräch? Welche Signale heißen: Jetzt unterbrechen?'), ('In der Gruppe · 6 Minuten', 'Schreiben Sie je einen Satz auf eine Karte:<br><b>So steige ich ein. So unterbreche ich. So nehme ich es wieder auf, damit es nicht zwischen uns bleibt.</b>'), ('Alle · 3 Minuten', 'Alle Karten an die Pinnwand. Welche Sätze nehmen Sie mit?')]),
 content('Einsteigen, unterbrechen, wieder aufnehmen', rows([('Einsteigen', '„Ich möchte mit Ihnen über … sprechen. Mir ist wichtig, dass wir eine Lösung finden.“', LAV, VI, DK), ('Unterbrechen', '„Ich merke, wir drehen uns im Kreis. Ich möchte hier unterbrechen und morgen um 10 Uhr weitersprechen.“', DK, RED, '#fff'), ('Wieder aufnehmen', '„Ich habe noch einmal über unser Gespräch nachgedacht. Mir ist wichtig, dass es nicht zwischen uns steht.“', LAV, VI, DK)]), 'Unterbrechen ist kein Abbruch, wenn Sie sagen, wann es weitergeht.'),
 pause('Kaffeepause', '14:30 bis 14:45 Uhr', 'saetze.jpg'),
 chapter(8, 'Troika-Beratung'),
 task('Drei Köpfe, ein Fall', 'grow.jpg', ['Jede Person bringt einen echten Fall mit, zum Beispiel eine Kollegin mit starken Einzelinteressen. Die anderen beiden beraten, ohne dass Sie sich verteidigen müssen.'], None, 'Zeit: 30 Minuten zu dritt · Ergebnis: neue Ideen für Ihren Fall', phases=[('Erklären · 2 Minuten', 'Die Fallgeberin schildert ihren Fall und stellt eine konkrete Frage.'), ('Umdrehen · 5 Minuten', 'Sie dreht sich mit dem Rücken zur Gruppe und hört nur zu. Die beiden anderen beraten sich laut: Was sehen wir? Was könnte sie ausprobieren?'), ('Zurückdrehen · 2 Minuten', 'Sie dreht sich wieder um und sagt, was sie mitnimmt. Dann ist die nächste Person dran. Drei Runden.')]),
 task('Was kann ich ab Montag tun?', 'danach.jpg', ['Zum Schluss geht es um Sie. Ein kleiner Schritt, den Sie allein gehen können.'], 'plan', 'Zeit: 10 Minuten · Ergebnis: Ihr Plan im Begleitraum', phases=[('Allein · 3 Minuten', 'Schauen Sie auf unsere Spannungsfelder. Welche Lösung von der Pinnwand passt zu Ihnen?'), ('Allein · 5 Minuten', 'Scannen Sie den QR-Code. Was können Sie ab Montag tun, ohne Erlaubnis und ohne Budget? Halten Sie es in Ihrem Plan fest.'), ('Alle · 2 Minuten', 'Ein Satz in der Runde: Was machen Sie am Montag?')]),
 end(),
 chapter(9, 'Meetings, die tragen'),
 hack(4, 'Meetingfreie Tage', 'In 76 Unternehmen stiegen nach Einführung meetingfreier Tage Produktivität, Kooperation und Zufriedenheit deutlich.', 'Laker u. a., MIT Sloan Management Review 2022', 'perspektive.jpg'),
 steps('Ihre Fragen, Ihre Agenda', [('Sammeln', 'Eine Frage pro Karte.'), ('Abstimmen', 'Jede Person hat drei Punkte.'), ('Besprechen', '7 Minuten pro Thema. Dann Daumen hoch oder runter.'), ('Festhalten', 'Ergebnis notieren, Karte zu „erledigt“.')], 'ablauf.jpg'),
 chapter(10, 'Gemeinsam entscheiden'),
 task('Eine echte Frage, drei Wege', 'fragen.jpg', ['Dieselbe Frage, drei Verfahren. Sie erleben, wie unterschiedlich sich Entscheiden anfühlt.'], 'entscheiden', 'Zeit: 35 Minuten · Ergebnis: unsere Entscheidungstreppe', phases=[('Alle · 5 Minuten', 'Wir wählen eine echte offene Frage von unserer Pinnwand. Jede Gruppe geht zu ihrer Station.'), ('An der Station · 15 Minuten', 'Lesen Sie die Stationskarte im Begleitraum. Entscheiden Sie die Frage genau mit diesem Verfahren.'), ('Alle · 15 Minuten', 'Jede Gruppe berichtet: Wie schnell ging es? Wie gut wird die Entscheidung getragen? Wann passt welches Verfahren?')]),
 content('Welcher Weg wann?', ''.join(f'<div style="background:{bg};color:#fff;border-radius:10px;padding:24px 32px;margin-bottom:14px;width:{w}%"><div style="font-size:31px;font-weight:700">{h}</div><div style="font-size:24px;margin-top:4px;opacity:.9">{x}</div></div>' for h, x, bg, w in [('Ich entscheide', 'Krise, Recht, keine Zeit', DK, 100), ('Einzelentscheid mit Rat', 'Eine Person ist zuständig, andere wissen mehr', '#2A0F55', 90), ('Konsent', 'Das Team muss es mittragen', VI, 80), ('Widerstand messen', 'Mehrere Optionen, viele Meinungen', '#9746FA', 70)])),
 content('Einwand oder Vorliebe?', cards([('Ein Einwand', '„Dann ist die Sprechstunde am 28. nicht besetzt.“'), ('Eine Vorliebe', '„Ich hätte lieber den 29. frei.“')], cols=2) + quote('„Können Sie damit leben, dass wir es so ausprobieren?<br>Was müsste sich ändern, damit Sie es können?“')),
 chapter(11, 'Wer entscheidet was?'),
 content('Sieben Stufen', '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:12px">' + ''.join(f'<div style="background:{VI if i % 2 == 0 else "#2A0F55"};color:#fff;border-radius:12px;padding:24px 16px;min-height:400px"><div style="font-size:70px;font-weight:700">{i+1}</div><div style="font-size:24px;font-weight:700;margin:12px 0">{h}</div><div style="font-size:20px;line-height:1.4">{x}</div></div>' for i, (h, x) in enumerate([('Ansagen', 'Ich entscheide und sage es.'), ('Überzeugen', 'Ich entscheide und erkläre.'), ('Befragen', 'Ich frage Sie, dann entscheide ich.'), ('Einigen', 'Wir entscheiden gemeinsam.'), ('Beraten', 'Ich berate, Sie entscheiden.'), ('Erkundigen', 'Sie entscheiden, ich frage nach.'), ('Delegieren', 'Sie entscheiden allein.')])) + '</div>'),
 task('Ihre Entscheidungsfelder', 'schweigen.jpg', ['Wer entscheidet was in Ihrem Team? Sie vergleichen Ihre Einschätzungen, ohne sich gegenseitig zu beeinflussen.'], 'delegation', 'Zeit: 25 Minuten · Ergebnis: eine Stufe für jedes Ihrer Felder', phases=[('Allein · 3 Minuten', 'Schreiben Sie zwei echte Entscheidungsfelder aus Ihrem Team auf, zum Beispiel Urlaubsplanung oder Dienste tauschen.'), ('Zu viert · 20 Minuten', 'Eine Person nennt ihr Feld. Alle wählen verdeckt eine Stufe von 1 bis 7 auf dem Handy. Auf Zeichen zeigen alle gleichzeitig. Sprechen Sie über die Unterschiede. Dann das nächste Feld.'), ('Allein · 2 Minuten', 'Halten Sie für Ihre Felder fest, auf welcher Stufe Sie sie künftig sehen.')]),
 chapter(12, 'Fragen, die weiterbringen'),
 hack(5, 'Wer nachfragt, wird gemocht', 'Menschen, die mehr Fragen stellen, vor allem Nachfragen, werden von ihrem Gegenüber mehr gemocht. Die meisten erwarten das nicht.', 'Huang u. a., Harvard 2017', 'grow.jpg'),
 hack(6, 'Nur 2 Prozent', 'Von 932 Gesprächen endeten nur rund zwei Prozent dann, wenn beide es wollten. Wir merken kaum, wann das Gegenüber fertig ist.', 'Mastroianni u. a., PNAS 2021', 'saetze.jpg'),
 task('Nur nachfragen', 'grow.jpg', ['Ein echtes Gespräch, kein Rollenspiel. Sie erleben, was passiert, wenn jemand nur fragt.'], None, 'Zeit: 15 Minuten · Ergebnis: Ihre eigene Erfahrung mit Nachfragen', phases=[('Zu zweit · 2 Minuten', 'A erzählt, was sie gerade im Team beschäftigt.'), ('Zu zweit · 4 Minuten', 'B fragt nur nach. Kein Ratschlag, keine eigene Geschichte, keine Bewertung.'), ('Tausch · 6 Minuten', 'Jetzt erzählt B, und A fragt nach.'), ('Zu zweit · 3 Minuten', 'Was haben Sie erfahren, was sonst untergegangen wäre? Wie hat es sich angefühlt?')]),
 task('Killerphrasen kontern', 'druck.jpg', ['Sätze, die Gespräche beenden, bevor sie anfangen. Sie finden Rückfragen, die das Gespräch wieder öffnen.'], None, 'Zeit: 20 Minuten · Ergebnis: eine Konter-Sammlung an der Pinnwand', phases=[('Alle · 5 Minuten', 'Schreiben Sie Sätze auf Karten, die Sie wirklich hören. Eine Killerphrase pro Karte.'), ('Zu zweit · 10 Minuten', 'Ziehen Sie eine Karte. Finden Sie in einer Minute eine Rückfrage als Konter. Schreiben Sie sie auf die Rückseite. Dann die nächste Karte.'), ('Alle · 5 Minuten', 'Die besten Konter kommen an die Pinnwand.')]),
 chapter(13, 'Befindlichkeiten und Gefühle'),
 hack(8, 'Melden lohnt sich', 'Menschen unterschätzen deutlich, wie sehr es andere schätzen, wenn man sich einfach bei ihnen meldet. Je überraschender, desto größer die Freude.', 'Liu u. a. 2022', 'beduerfnisse.jpg'),
 task('Gehört werden', 'saetze.jpg', ['Bevor wir über die Gefühle im Team sprechen, beginnen wir bei uns selbst.'], None, 'Zeit: 10 Minuten', phases=[('Zu zweit · 3 Minuten', 'A erzählt von einem Moment, in dem sie sich nicht gehört gefühlt hat. B hört nur zu, ohne zu fragen oder zu kommentieren.'), ('Tausch · 3 Minuten', 'Jetzt erzählt B, und A hört zu.'), ('Zu zweit · 4 Minuten', 'Was hat es mit Ihnen gemacht, nicht gehört zu werden? Und wie war es, nur zuzuhören?')]),
 task('Was steckt dahinter?', 'beduerfnisse.jpg', ['Hinter vielen Sätzen im Team steckt ein Bedürfnis. Sie übersetzen, was eigentlich gemeint ist.'], None, 'Zeit: 20 Minuten · Ergebnis: unser Übersetzungsplakat', phases=[('Alle · 5 Minuten', 'Schreiben Sie Sätze auf Karten, die Sie in Ihren Teams wirklich hören. Zum Beispiel: „Mich fragt ja eh keiner.“'), ('In der Gruppe · 12 Minuten', 'Nehmen Sie sich drei Karten. Welches Bedürfnis ist verletzt? Welcher Antreiber spricht vielleicht mit? Schreiben Sie eine Antwort aus dem Erwachsenen-Ich dazu.'), ('Alle · 3 Minuten', 'Die Karten kommen an unser Übersetzungsplakat.')]),
 content('Fünf Grundbedürfnisse', cards([('Bindung', 'Ich gehöre dazu.'), ('Orientierung und Kontrolle', 'Ich verstehe, was passiert.'), ('Selbstwertschutz und Selbstwerterhöhung', 'Ich bin etwas wert und werde gesehen.'), ('Lustgewinn und Unlustvermeidung', 'Die Arbeit tut mir gut.'), ('Kohärenz', 'Es passt zusammen.')], cols=3), 'Hinter einer Befindlichkeit steckt fast immer ein Bedürfnis.'),
 content('Drei Rollen', f'''<div style="display:flex;gap:50px;align-items:center"><svg viewBox="0 0 400 300" style="width:560px;flex:none"><polygon points="200,40 360,270 40,270" fill="#F3E7FF" stroke="#6F01F5" stroke-width="3"/><circle cx="200" cy="40" r="38" fill="#6F01F5"/><text x="200" y="46" text-anchor="middle" fill="#fff" font-size="17" font-weight="700" font-family="Arial">Retter</text><circle cx="360" cy="270" r="38" fill="#CB0101"/><text x="360" y="276" text-anchor="middle" fill="#fff" font-size="15" font-weight="700" font-family="Arial">Verfolger</text><circle cx="40" cy="270" r="38" fill="#190333"/><text x="40" y="276" text-anchor="middle" fill="#fff" font-size="17" font-weight="700" font-family="Arial">Opfer</text></svg>
  <div style="flex:1">{rows([('Opfer', '„Ich kann da nichts machen.“', LAV, DK, DK), ('Verfolger', '„Wer hat das verbockt?“', LAV, RED, DK), ('Retter', '„Lassen Sie mal, ich mach das schon.“', LAV, VI, DK)])}</div></div>'''),
 steps('Vier Schritte im Moment', [('Wahrnehmen', '„Ich sehe, dass Sie das aufregt.“'), ('Benennen', '„Sie ärgern sich, weil …“'), ('Bedürfnis klären', '„Was brauchen Sie gerade?“'), ('Weg vereinbaren', '„Jetzt klären oder morgen in Ruhe?“')], 'saetze.jpg'),
 task('Zwei Minuten pro Satz', 'erwartungen.jpg', ['Jetzt geht es schnell. Sie antworten auf Ihre eigenen Sätze mit den vier Schritten.'], None, 'Zeit: 10 Minuten · Ergebnis: Antworten für den Alltag', phases=[('Alle', 'Ich lese einen Satz von unserem Plakat vor.'), ('In der Gruppe · 2 Minuten', 'Schreiben Sie eine Antwort in vier Schritten auf eine Karte: wahrnehmen, benennen, Bedürfnis klären, Weg vereinbaren.'), ('Alle', 'Wir vergleichen die Antworten. Dann der nächste Satz. Mehrere Runden.')]),
 steps('Eine Nacht drüber schlafen', [('Nicht sofort antworten', 'Den Entwurf schreiben, nicht senden.'), ('Kurz bestätigen', '„Ich melde mich morgen bis 10 Uhr.“'), ('Am Morgen prüfen', 'Was ist die Sache, was das Gefühl, was mein Anteil?'), ('Persönlich klären', 'Per Mail nur Termin und Vereinbarung.')], 'startplan.jpg'),
]

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    tmp = ROOT / 'slides'; tmp.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1600, 'height': 900})
        for i, h in enumerate(SLIDES):
            f = tmp / f'{i+1:02d}.html'; f.write_text(h)
            pg.goto(f.as_uri()); pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / f'{i+1:02d}.jpg'), type='jpeg', quality=86)
        b.close()
    print(len(SLIDES))
