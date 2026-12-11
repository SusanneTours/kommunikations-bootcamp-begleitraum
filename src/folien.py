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
    return page(f'''<h1 class="t">Deine Trainerin</h1>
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
    <div style="font-size:104px">Danke!</div><div style="font-size:34px;margin-top:18px">Kommt gut durch die Feiertage.</div>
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
    return page(f'<h1 class="t">Wo steht dein Team?</h1><div style="position:absolute;left:30px;right:30px;bottom:60px;display:flex;gap:14px;align-items:flex-end">{cols}</div><div style="position:absolute;right:32px;bottom:18px;font-size:14px;color:#5B4F72">nach feinherb</div>')

T1 = [('10:00','Ankommen im Gespräch'),('10:20','Wo steht dein Team?'),('10:40','Unsere Spannungsfelder'),('11:30','Prioritäten klären'),('13:30','Die Prioritäten-Ansage'),('14:30','Mails, die ankommen'),('15:15','Deine Antreiber'),('16:00','Grenzen setzen'),('17:00','Regeln für Erreichbarkeit'),('17:20','Tagesabschluss'),('17:45','Ende')]
T2 = [('09:00','Rückblick'),('09:20','Meetings, die tragen'),('10:30','Gemeinsam entscheiden'),('11:20','Wer entscheidet was?'),('11:45','Fragen, die weiterbringen'),('13:30','Feedback und Überzeugen'),('14:20','Befindlichkeiten und Gefühle'),('15:15','Troika-Beratung'),('15:45','Mein Plan'),('16:00','Ende')]
LAV, DK, VI, RED = '#F3E7FF', '#190333', '#6F01F5', '#CB0101'

SLIDES = [
 title(), trainer(),
 agenda('Tag 1', 'perspektive.jpg', T1, 'Kaffee 11:15 und 15:45 Uhr · Mittag 12:30 bis 13:30 Uhr'),
 chapter(1, 'Unsere Spannungsfelder'),
 task('Ankommen', 'erwartungen.jpg', ['Schreib auf Moderationskarten, eine Antwort pro Karte:', '1. Wer bist du, wofür bist du zuständig?<br>2. Wann klappt Kommunikation in deinem Bereich richtig gut?<br>3. Was macht sie gerade schwer?', '<b>Dann kommst du nach vorn, hängst deine Karten an die Pinnwand und stellst dich dabei vor.</b>']),
 treppe(),
 task('Wo steht dein Team?', 'korridor.jpg', ['Scanne den QR-Code und lies die fünf Stufen.', 'Tippe zwei Stufen an:<br><b>Wo steht dein Team heute?<br>Wo soll es in einem Jahr stehen?</b>', 'Deine Auswahl ist anonym. Du kannst sie jederzeit ändern.', 'Danach schauen wir uns gemeinsam das Ergebnis der Gruppe an.'], 'spannungsfelder?sub=treppe', 'Zeit: 5 Minuten'),
 task('Was steht im Weg?', 'grow.jpg', ['Was braucht dein Team, um eine Stufe höher zu kommen?'], None, 'Zeit: 15 Minuten', phases=[('Allein · 3 Minuten', 'Denk an Zuständigkeiten, Vertretungen, Abläufe und Absprachen. Was fehlt, was bremst?'), ('Zu dritt · 10 Minuten', 'Erzählt euch reihum: Wo steht mein Team, wo soll es hin, was steht im Weg? Schreibt eure Hürden auf, eine Hürde pro Karte, in Stichworten.'), ('Alle · 2 Minuten', 'Hängt eure Karten zu den anderen an die Pinnwand. Damit arbeiten wir gleich weiter.')]),
 task('Aus Karten werden Fragen', 'fragen.jpg', ['Sortiert alle Karten an der Pinnwand.', 'Formuliert für jede Gruppe die Spannung dahinter:', '<b>„Wie können wir … und gleichzeitig …?“</b>', 'Danach drei Punkte pro Person: Was kostet uns am meisten Kraft?'], None, 'Zeit: 30 Minuten in Gruppen'),
 pause('Kaffeepause', '11:15 bis 11:30 Uhr', 'saetze.jpg'),
 chapter(2, 'Prioritäten klären'),
 task('Unsere heimlichen Regeln', 'druck.jpg', ['<b>Nach welchen Regeln priorisiert ihr eigentlich jetzt schon?</b>', 'Niemand hat sie eingeführt. Trotzdem entscheiden sie jeden Tag, was zuerst drankommt.', '<span style="opacity:.85">Zum Beispiel:</span><br>„Wer zuerst kommt, kommt zuerst dran.“<br>„Steht ‚dringend‘ im Betreff, springt es nach vorn.“<br>„Fragt die Hausspitze nach, wird neu sortiert.“', 'Ruft rein, was bei euch gilt. Wir sammeln am Flipchart.<br><b>Wem nützt die Regel? Wem schadet sie?</b>'], None, 'Zeit: 10 Minuten'),
 hack(1, 'Alle 2 Minuten eine Störung', 'Wer mit Microsoft 365 arbeitet, wird im Schnitt alle zwei Minuten unterbrochen. 275-mal am Tag. Dazu kommen täglich 117 Mails und 153 Teams-Nachrichten.', 'Microsoft Work Trend Index 2025', 'korridor.jpg'),
 hack(2, 'Gesagt ist nicht verstanden', 'Führungskräfte sollten die fünf wichtigsten Prioritäten ihres Unternehmens nennen. Sie hatten fünf Versuche. Nur 55 % trafen auch nur eine davon.', 'Sull, Homkes und Sull, Harvard Business Review 2015', 'startplan.jpg'),
 content('Prioritäten entstehen im Gespräch', cards([('Nach oben', '„Wenn ich das bis Freitag mache, bleibt der Bericht liegen. Was ist dir wichtiger?“'), ('Zur Seite', '„Was passiert, wenn es erst nächste Woche kommt?“'), ('Im Team', '„Zuerst kommt der Haushalt, weil die Frist am Freitag ist. Die Ablage hat Zeit bis Januar.“')], cols=3) + quote('„Was passiert, wenn das eine Woche liegen bleibt?“')),
 task('Das Gespräch über Prioritäten', 'korridor.jpg', ['Welches Gespräch über Prioritäten steht bei dir an?'], 'prioritaeten?sub=gespraech', 'Zeit: 25 Minuten', phases=[('Allein · 3 Minuten', 'Nach oben, zur Seite oder im Team?'), ('Zu dritt · 15 Minuten', 'Eine Person schildert ihre Situation. Schreibt gemeinsam auf eine Karte: Was frage ich? Was biete ich im Tausch an? Was vereinbaren wir?'), ('Alle · 7 Minuten', 'Karten an die Pinnwand. Welche Sätze nehmt ihr mit?')]),
 pause('Mittagspause', '12:30 bis 13:30 Uhr', 'start.jpg'),
 chapter(3, 'Die Prioritäten-Ansage'),
 hack(3, 'Der Dringlichkeitsirrtum', 'Wer eine Mail bekommt, glaubt, die Absenderin erwarte eine schnellere Antwort, als sie es tut. Ein Satz zur erwarteten Antwortzeit nimmt den Druck raus.', 'Giurge und Bohns 2021, acht Experimente', 'schwierig.jpg'),
 steps('Fünf Sätze an dein Team', [('Was zählt bis Weihnachten?', '„Bis Weihnachten zählen für uns zwei Dinge: …“'), ('Was ist gerade los?', '„Wir sind dünn besetzt, und …“'), ('Was lassen wir liegen?', '„Bis zum 6. Januar lassen wir bewusst liegen: …“'), ('Wer macht was?', '„… übernimmt …, ich kümmere mich um …“'), ('Wie schnell antworten wir?', '„Mails ohne [Dringend] haben Zeit bis zum nächsten Arbeitstag.“')]),
 task('Deine Ansage', 'danach.jpg', ['Schreib die Ansage an dein Team so, dass sie am Montag rausgehen kann.', '<b>Fünf Sätze, nicht mehr.</b>'], 'ansage', 'Zeit: 15 Minuten'),
 task('Mit den Augen des Teams', 'perspektive.jpg', ['Zu dritt: Eine Person liest deine Ansage so, wie dein Team sie lesen würde.', 'Sie sagt nur:', '<b>„Das weiß ich jetzt.“<br>„Das weiß ich noch nicht.“</b>', 'Danach überarbeitest du.'], None, 'Zeit: 20 Minuten'),
 chapter(4, 'Mails, die ankommen'),
 content('Aus welchem Ich schreibst du?', cards([('Kritisches Eltern-Ich', '„Wie bereits MEHRFACH erwähnt …“'), ('Fürsorgliches Eltern-Ich', '„Lass mal, ich kümmere mich drum.“'), ('Erwachsenen-Ich', '„Ich brauche bis Freitag die Zahlen. Passt das?“'), ('Angepasstes Kind', '„Sorry für die Störung, nur wenn es passt …“'), ('Freies Kind', '„Ernsthaft?!?!“')], cols=3)),
 task('Lies als Empfänger', 'skillwill.jpg', ['Geht von Mail zu Mail:', '<b>Was kostet mich diese Mail? Was soll ich tun, bis wann?</b>', 'Aus welchem Ich-Zustand ist sie geschrieben?', 'Danach: eure Regeln für Mails.'], 'mails', 'Zeit: 25 Minuten in Gruppen'),
 content('Das Wichtigste zuerst', ''.join(f'<div style="display:flex;gap:26px;align-items:center;background:#fff;border:1px solid #E3DCEF;border-radius:10px;padding:20px 26px;margin-bottom:14px"><div style="width:80px;height:80px;border-radius:12px;background:#6F01F5;color:#fff;font-size:42px;font-weight:700;display:grid;place-items:center;flex:none">{l}</div><div><div style="font-size:30px;font-weight:700">{h}</div><div style="font-size:24px;margin-top:4px">{x}</div></div></div>' for l, h, x in [('G', 'Was soll passieren?', 'Der erste Satz: „Ich brauche von dir … bis …“'), ('R', 'Was muss die Person wissen?', 'Nur das Nötigste.'), ('O', 'Gibt es eine Wahl?', 'Wenn nicht, weglassen.'), ('W', 'Wer macht was bis wann?', 'Klar am Ende, mit Antwortzeit.')])),
 chapter(5, 'Deine Antreiber'),
 task('Dein Antreibertest', 'kurve.jpg', ['Beantworte die 50 Aussagen spontan auf deinem Handy.', '<b>Welche zwei Antreiber sind bei dir am stärksten?</b>'], 'antreiber', 'Zeit: 10 Minuten'),
 task('Welcher Antreiber schreibt hier?', 'startplan.jpg', ['Fünf Mails, fünf Antreiber.', '<b>Welche Mail könnte von dir sein?</b>', 'Und welcher Antreiber hält dich vom Nein ab?'], 'antreiber?sub=amails', 'Zeit: 10 Minuten'),
 content('Die fünf Antreiber', cards([('Sei perfekt', 'Gut genug ist gut genug.'), ('Beeil dich', 'Ich darf mir Zeit nehmen.'), ('Streng dich an', 'Ich darf es mir leicht machen.'), ('Mach es allen recht', 'Ich darf Nein sagen und bleibe okay.'), ('Sei stark', 'Ich darf um Hilfe bitten.')], cols=3), 'Jeder Antreiber hat einen Satz, der entlastet.'),
 pause('Kaffeepause', '15:45 bis 16:00 Uhr', 'ergebnisse.jpg'),
 chapter(6, 'Grenzen setzen'),
 task('Eine echte Anfrage', 'schwierig.jpg', ['Schreib eine echte Anfrage auf eine Karte, bei der du lieber Nein gesagt hättest.', 'Zieht fremde Karten und schreibt drei Antworten:<br>• aus dem angepassten Kind<br>• aus dem kritischen Eltern-Ich<br>• aus dem Erwachsenen-Ich', '<b>Welche wirkt wie?</b>'], None, 'Zeit: 25 Minuten in Gruppen'),
 content('Als wer spreche ich?', f'''<div style="display:flex;gap:60px;align-items:center"><svg viewBox="0 0 320 320" style="width:520px;flex:none"><circle cx="160" cy="160" r="150" fill="#F3E7FF" stroke="#6F01F5" stroke-width="2"/><circle cx="160" cy="185" r="105" fill="#D9BCFD"/><circle cx="160" cy="215" r="62" fill="#6F01F5"/><text x="160" y="52" text-anchor="middle" font-family="Arial" font-weight="700" font-size="20" fill="#190333">Rolle</text><text x="160" y="128" text-anchor="middle" font-family="Arial" font-weight="700" font-size="20" fill="#190333">Person</text><text x="160" y="222" text-anchor="middle" font-family="Arial" font-weight="700" font-size="17" fill="#fff">Persönlichkeit</text></svg>
  <div style="flex:1">{rows([('Rolle', '„Als Führungskraft bin ich verantwortlich für …“', LAV, VI, DK), ('Person', '„Als Kollegin würde ich dir gern helfen.“', LAV, '#9746FA', DK), ('Persönlichkeit', '„Als Mensch kann ich dich gut verstehen.“', LAV, DK, DK)])}</div></div><div style="font-size:20px;color:#6b5a85;margin-top:24px">Modell nach Nowak (2015)</div>'''),
 content('Rolle · Verantwortung · Handeln', rows([('Rolle', 'Als wer bin ich gerade hier?', LAV, VI, DK), ('Verantwortung', 'Wofür stehe ich in dieser Rolle ein, und wofür nicht?', LAV, VI, DK), ('Handeln', 'Was tue ich deshalb, und was lasse ich?', DK, VI, '#fff')])),
 task('Zwei Ebenen, eine Antwort', 'perspektive.jpg', ['Nehmt eure Antwort aus dem Erwachsenen-Ich.', 'Schreibt sie noch einmal:<br><b>„Als Mensch verstehe ich …,<br>als Führungskraft entscheide ich …“</b>', 'Welche Antwort ist klarer?<br>Wo vermischt es sich?'], 'grenzen?sub=wer', 'Zeit: 15 Minuten'),
 content('Ja · Nein · Ja', rows([('Ja zu dem, was dir wichtig ist', '„Mir ist wichtig, dass die Anfragen heute beantwortet werden.“', LAV, VI, DK), ('Ein klares Nein', '„Deshalb übernehme ich den Bericht nicht bis morgen.“', DK, RED, '#fff'), ('Ja zu einem Angebot', '„Bis Freitag kann ich ihn dir schicken.“', LAV, VI, DK)])),
 task('Das Minimum, das alle tragen', 'ergebnisse.jpg', ['Sammelt alle Regeln zu Kanal, Antwortzeit, Feierabend, CC und Betreff.', '<b>Streicht, bis nur das Minimum bleibt:</b><br>höchstens drei „Das tun wir immer“<br>und drei „Das tun wir nie“.'], 'grenzen?sub=regeln', 'Zeit: 25 Minuten in Gruppen'),
 task('Was hat sich verschoben?', 'skillwill.jpg', ['Schau auf unsere Spannungsfelder.', '<b>Was hat sich heute für dich verschoben?</b>', 'Ein Satz in der Runde.']),
 agenda('Tag 2', 'beduerfnisse.jpg', T2, 'Kaffee 10:15 und 15:05 Uhr · Mittag 12:30 bis 13:30 Uhr'),
 task('Guten Morgen', 'startplan.jpg', ['Was ist von gestern hängen geblieben?', '<b>Was hast du seitdem schon anders gemacht?</b>', 'Wir sammeln alles in einer Mindmap.']),
 chapter(7, 'Meetings, die tragen'),
 hack(4, 'Meetingfreie Tage', 'In 76 Unternehmen stiegen nach Einführung meetingfreier Tage Produktivität, Kooperation und Zufriedenheit deutlich.', 'Laker u. a., MIT Sloan Management Review 2022', 'perspektive.jpg'),
 steps('Eure Fragen, eure Agenda', [('Sammeln', 'Eine Frage pro Karte.'), ('Abstimmen', 'Jede Person hat drei Punkte.'), ('Besprechen', '7 Minuten pro Thema. Dann Daumen hoch oder runter.'), ('Festhalten', 'Ergebnis notieren, Karte zu „erledigt“.')], 'ablauf.jpg'),
 pause('Kaffeepause', '10:15 bis 10:30 Uhr', 'saetze.jpg'),
 chapter(8, 'Gemeinsam entscheiden'),
 task('Eine echte Frage, drei Wege', 'fragen.jpg', ['Nehmt eine offene Frage von unserer Pinnwand.', 'Jede Gruppe entscheidet sie mit dem Verfahren ihrer Station.', '<b>Wie schnell ging es? Wie gut wird die Entscheidung getragen?</b>'], 'entscheiden', 'Zeit: 35 Minuten'),
 content('Welcher Weg wann?', ''.join(f'<div style="background:{bg};color:#fff;border-radius:10px;padding:24px 32px;margin-bottom:14px;width:{w}%"><div style="font-size:31px;font-weight:700">{h}</div><div style="font-size:24px;margin-top:4px;opacity:.9">{x}</div></div>' for h, x, bg, w in [('Ich entscheide', 'Krise, Recht, keine Zeit', DK, 100), ('Einzelentscheid mit Rat', 'Eine Person ist zuständig, andere wissen mehr', '#2A0F55', 90), ('Konsent', 'Das Team muss es mittragen', VI, 80), ('Widerstand messen', 'Mehrere Optionen, viele Meinungen', '#9746FA', 70)])),
 content('Einwand oder Vorliebe?', cards([('Ein Einwand', '„Dann ist die Sprechstunde am 28. nicht besetzt.“'), ('Eine Vorliebe', '„Ich hätte lieber den 29. frei.“')], cols=2) + quote('„Kannst du damit leben, dass wir es so ausprobieren?<br>Was müsste sich ändern, damit du kannst?“')),
 chapter(9, 'Wer entscheidet was?'),
 content('Sieben Stufen', '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:12px">' + ''.join(f'<div style="background:{VI if i % 2 == 0 else "#2A0F55"};color:#fff;border-radius:12px;padding:24px 16px;min-height:400px"><div style="font-size:70px;font-weight:700">{i+1}</div><div style="font-size:24px;font-weight:700;margin:12px 0">{h}</div><div style="font-size:20px;line-height:1.4">{x}</div></div>' for i, (h, x) in enumerate([('Ansagen', 'Ich entscheide und sage es.'), ('Überzeugen', 'Ich entscheide und erkläre.'), ('Befragen', 'Ich frage euch, dann entscheide ich.'), ('Einigen', 'Wir entscheiden gemeinsam.'), ('Beraten', 'Ich berate, ihr entscheidet.'), ('Erkundigen', 'Ihr entscheidet, ich frage nach.'), ('Delegieren', 'Ihr entscheidet allein.')])) + '</div>'),
 task('Eure Entscheidungsfelder', 'schweigen.jpg', ['Schreib zwei echte Entscheidungsfelder aus deinem Team auf.', 'Für jedes Feld wählen alle verdeckt eine Karte auf dem Handy.', '<b>Auf Zeichen halten alle gleichzeitig hoch.</b>', 'Sprecht über die Unterschiede.'], 'delegation', 'Zeit: 25 Minuten zu viert'),
 chapter(10, 'Fragen, die weiterbringen'),
 hack(5, 'Wer nachfragt, wird gemocht', 'Menschen, die mehr Fragen stellen, vor allem Nachfragen, werden von ihrem Gegenüber mehr gemocht. Die meisten erwarten das nicht.', 'Huang u. a., Harvard 2017', 'grow.jpg'),
 hack(6, 'Nur 2 Prozent', 'Von 932 Gesprächen endeten nur rund zwei Prozent dann, wenn beide es wollten. Wir merken kaum, wann das Gegenüber fertig ist.', 'Mastroianni u. a., PNAS 2021', 'saetze.jpg'),
 task('Nur nachfragen', 'grow.jpg', ['Zu zweit, ein echtes Thema:', 'A erzählt 2 Minuten, was sie gerade im Team beschäftigt.', '<b>B darf 4 Minuten nur nachfragen.</b> Kein Ratschlag, keine eigene Geschichte.', 'Dann tauscht ihr.']),
 task('Killerphrasen kontern', 'druck.jpg', ['Sammelt Sätze, die ihr wirklich hört.', 'Zieht zu zweit eine Karte.', '<b>Findet in einer Minute eine Rückfrage als Konter.</b>'], 'fragen?sub=killer', 'Zeit: 20 Minuten'),
 pause('Mittagspause', '12:30 bis 13:30 Uhr', 'start.jpg'),
 chapter(11, 'Feedback und Überzeugen'),
 hack(7, 'Feedback ist gefragter, als wir denken', 'Nur 2,6 Prozent sagten einer Person, dass sie etwas im Gesicht hatte. Wir unterschätzen, wie sehr andere ein konstruktives Feedback wollen.', 'Abi-Esber u. a. 2022', 'schweigen.jpg'),
 steps('Feedback in drei Teilen', [('Beobachtung', '„In den letzten drei Teamrunden bist du nach 20 Minuten gegangen.“'), ('Wirkung', '„Uns fehlen dann deine Infos bei den Entscheidungen.“'), ('Wunsch', '„Ich wünsche mir, dass du bleibst. Sonst sag mir vorher Bescheid.“')], 'schweigen.jpg'),
 task('Das Feedback, das du vor dir herschiebst', 'kurve.jpg', ['Schreib es auf, ohne Namen.', '<b>Lest es zu zweit gegen: Kommt es aus dem Erwachsenen-Ich?</b>'], 'feedback', 'Zeit: 20 Minuten'),
 task('Die 60-Sekunden-Botschaft', 'fragen.jpg', ['Ein echtes Anliegen an deine Leitung:', '1. Die Botschaft zuerst<br>2. Zwei Gründe<br>3. Der nächste Schritt', '<b>Sag es zu dritt einmal. Die anderen sagen je einen Satz: Was ist angekommen?</b>'], 'feedback?sub=botschaft', 'Zeit: 25 Minuten'),
 chapter(12, 'Befindlichkeiten und Gefühle'),
 hack(8, 'Melden lohnt sich', 'Menschen unterschätzen deutlich, wie sehr es andere schätzen, wenn man sich einfach bei ihnen meldet. Je überraschender, desto größer die Freude.', 'Liu u. a. 2022', 'beduerfnisse.jpg'),
 task('Gehört werden', 'saetze.jpg', ['Zu zweit, je 3 Minuten:', '<b>Erzähl von einem Moment, in dem du dich nicht gehört gefühlt hast.</b>', 'Die andere Person hört nur zu.']),
 task('Was steckt dahinter?', 'beduerfnisse.jpg', ['Sammelt Sätze, die ihr im Team wirklich hört.', '• Welches Bedürfnis ist verletzt?<br>• Welcher Antreiber spricht vielleicht mit?', '<b>Formuliert eine Antwort aus dem Erwachsenen-Ich.</b>'], 'gefuehle', 'Zeit: 20 Minuten in Gruppen'),
 content('Fünf Grundbedürfnisse', cards([('Bindung', 'Ich gehöre dazu.'), ('Orientierung und Kontrolle', 'Ich verstehe, was passiert.'), ('Selbstwert', 'Ich werde gesehen.'), ('Lust und Unlust', 'Die Arbeit tut mir gut.'), ('Kohärenz', 'Es passt zusammen.')], cols=3), 'Hinter einer Befindlichkeit steckt fast immer ein Bedürfnis.'),
 content('Drei Rollen', f'''<div style="display:flex;gap:50px;align-items:center"><svg viewBox="0 0 400 300" style="width:560px;flex:none"><polygon points="200,40 360,270 40,270" fill="#F3E7FF" stroke="#6F01F5" stroke-width="3"/><circle cx="200" cy="40" r="38" fill="#6F01F5"/><text x="200" y="46" text-anchor="middle" fill="#fff" font-size="17" font-weight="700" font-family="Arial">Retter</text><circle cx="360" cy="270" r="38" fill="#CB0101"/><text x="360" y="276" text-anchor="middle" fill="#fff" font-size="15" font-weight="700" font-family="Arial">Verfolger</text><circle cx="40" cy="270" r="38" fill="#190333"/><text x="40" y="276" text-anchor="middle" fill="#fff" font-size="17" font-weight="700" font-family="Arial">Opfer</text></svg>
  <div style="flex:1">{rows([('Opfer', '„Ich kann da nichts machen.“', LAV, DK, DK), ('Verfolger', '„Wer hat das verbockt?“', LAV, RED, DK), ('Retter', '„Lass mal, ich mach das schon.“', LAV, VI, DK)])}</div></div>'''),
 steps('Vier Schritte im Moment', [('Wahrnehmen', '„Ich sehe, dass dich das aufregt.“'), ('Benennen', '„Du ärgerst dich, weil …“'), ('Bedürfnis klären', '„Was brauchst du gerade?“'), ('Weg vereinbaren', '„Jetzt klären oder morgen in Ruhe?“')], 'saetze.jpg'),
 task('Zwei Minuten pro Satz', 'erwartungen.jpg', ['Ich lese einen eurer Sätze vor.', '<b>Schreibt in eurer Gruppe eine Antwort in vier Schritten auf eine Karte.</b>', 'Dann vergleichen wir. Mehrere Runden.']),
 steps('Eine Nacht drüber schlafen', [('Nicht sofort antworten', 'Den Entwurf schreiben, nicht senden.'), ('Kurz bestätigen', '„Ich melde mich morgen bis 10 Uhr.“'), ('Am Morgen prüfen', 'Was ist die Sache, was das Gefühl, was mein Anteil?'), ('Persönlich klären', 'Per Mail nur Termin und Vereinbarung.')], 'startplan.jpg'),
 pause('Kaffeepause', '15:05 bis 15:15 Uhr', 'ergebnisse.jpg'),
 chapter(13, 'Troika-Beratung'),
 steps('Drei Köpfe, ein Fall', [('Erklären · 2 Min.', 'Die Fallgeberin schildert ihren Fall und ihre Frage.'), ('Umdrehen · 5 Min.', 'Sie dreht sich um. Die beiden anderen beraten sich laut.'), ('Zurückdrehen · 2 Min.', 'Sie sagt, was sie mitnimmt.')], 'grow.jpg'),
 task('Was kann ich ab Montag tun?', 'danach.jpg', ['Schau auf unsere Spannungsfelder.', '<b>Was kannst du ab Montag tun, ohne Erlaubnis und ohne Budget?</b>', 'Halte es in deinem Plan fest.'], 'plan', 'Zeit: 10 Minuten'),
 end(),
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
