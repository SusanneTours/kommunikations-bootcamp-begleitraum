/* ---------- Fotos für "Unsere Ergebnisse": Dateien in den Ordner fotos/ legen und hier eintragen ----------
   orte: stress, antreiber, prioritaeten, mails, grenzen, meetings, entscheiden, delegation, befindlichkeiten, drama, gefuehle, nacht, beratung */
const ERGEBNISSE = [
 {
  "titel": "Ankommen: unsere Vorstellungsrunde",
  "bild": "fotos/vorstellung.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Ihre Erwartungen an die zwei Tage",
  "bild": "fotos/erwartungen.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Motivation: weg von, hin zu",
  "bild": "fotos/motivation.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Die Veränderungskurve",
  "bild": "fotos/veraenderungskurve.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Gruppenarbeit: Was können wir tun?",
  "bild": "fotos/gruppenarbeit.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Gruppe 1: Bindung",
  "bild": "fotos/gruppe1-bindung.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Gruppe 2: Orientierung und Kontrolle",
  "bild": "fotos/gruppe2-orientierung.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Gruppe 3: Selbstwertschutz und Selbstwerterhöhung",
  "bild": "fotos/gruppe3-selbstwert.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Gruppe 4: Lustgewinn und Unlustvermeidung",
  "bild": "fotos/gruppe4-lust.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Kohärenz: gemeinsam ergänzt",
  "bild": "fotos/kohaerenz.jpg",
  "orte": [
   "spannungsfelder"
  ]
 },
 {
  "titel": "Rückblick auf Tag 1: Mindmap der ersten Gruppe",
  "bild": "fotos/rueckblick-gruppe1.jpg",
  "orte": [
   "rueckblick"
  ]
 },
 {
  "titel": "Rückblick auf Tag 1: Mindmap der zweiten Gruppe",
  "bild": "fotos/rueckblick-gruppe2.jpg",
  "orte": [
   "rueckblick"
  ]
 },
 {
  "titel": "Die Transaktionsanalyse",
  "bild": "fotos/transaktionsanalyse.jpg",
  "orte": [
   "ich"
  ]
 },
 {
  "titel": "Antreiber in den Mails",
  "bild": "fotos/mail-e-antreiber.jpg",
  "orte": [
   "mails",
   "antreiber"
  ]
 },
 {
  "titel": "Mail E triggert: zwei Varianten",
  "bild": "fotos/mail-e-triggert.jpg",
  "orte": [
   "mails"
  ]
 },
 {
  "titel": "GROW",
  "bild": "fotos/grow.jpg",
  "orte": [
   "mails",
   "feedback"
  ]
 },
 {
  "titel": "Ziel des Meetings",
  "bild": "fotos/ziel-meeting.jpg",
  "orte": [
   "meetings"
  ]
 },
 {
  "titel": "Feedback: Wahrnehmung, Wirkung, Wunsch",
  "bild": "fotos/feedback.jpg",
  "orte": [
   "feedback"
  ]
 },
 {
  "titel": "Fallbeispiel: Aufgaben als Kursleiter",
  "bild": "fotos/fall-kursleitung.jpg",
  "orte": [
   "feedback"
  ]
 },
 {
  "titel": "Das Johari-Fenster",
  "bild": "fotos/johari.jpg",
  "orte": [
   "feedback"
  ]
 }
];
const FOLIEN = __FOLIEN__; // Anzahl der Folienbilder in folien/

/* ---------- Speicher (nur auf diesem Gerät) ---------- */
const KEY = 'kommunikations-bootcamp-begleitraum-v1';
let S = (()=>{ try{ return JSON.parse(localStorage.getItem(KEY)) || {}; }catch(e){ return {}; } })();
function save(){ try{ localStorage.setItem(KEY, JSON.stringify(S)); }catch(e){} }
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
function toast(t){ const el=$('#toast'); el.textContent=t; el.classList.add('on'); clearTimeout(toast.t); toast.t=setTimeout(()=>el.classList.remove('on'),1600); }
async function copy(text){ try{ await navigator.clipboard.writeText(text); toast('Kopiert'); }catch(e){ const ta=document.createElement('textarea'); ta.value=text; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); toast('Kopiert'); }catch(_){ toast('Bitte markieren und kopieren'); } ta.remove(); } }

/* ---------- Router ---------- */
function route(){
  const raw = (location.hash || '#start').slice(1);
  const [id, query] = raw.split('?');
  const page = document.getElementById('p-' + id) ? id : 'start';
  $$('section.page').forEach(s => s.classList.toggle('show', s.id === 'p-' + page));
  $$('nav.side a').forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + page));
  const qp = new URLSearchParams(query || '');
  const sub = qp.get('sub'); if (sub) { const nav = document.querySelector('#p-' + page + ' .subnav[id]'); if (nav) showSub(nav, sub); }
  $('#side').classList.remove('open');
  window.scrollTo(0, 0);
}
function toggleNav(){ $('#side').classList.toggle('open'); }
document.addEventListener('click', e => { const side = $('#side'); if (side.classList.contains('open') && !side.contains(e.target) && !e.target.closest('.topbar')) side.classList.remove('open'); });
window.addEventListener('hashchange', route);
function showSub(nav, sub){
  nav.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.sub === sub));
  nav.closest('section').querySelectorAll('.sub').forEach(s => s.classList.toggle('show', s.id === 'sub-' + sub));
  if (sub === 'ergebnis') renderAResult();
}
$$('.subnav[id]').forEach(nav => nav.addEventListener('click', e => { const b = e.target.closest('button[data-sub]'); if (b) showSub(nav, b.dataset.sub); }));

/* ---------- Lightbox und Fotos ---------- */
function zoom(src){ const lb=$('#lightbox'); lb.querySelector('img').src=src; lb.classList.add('on'); }
document.addEventListener('click', e => { const z = e.target.closest('[data-zoom]'); if (z) zoom(z.dataset.zoom); });
document.addEventListener('keydown', e => { if (e.key==='Escape') { $('#lightbox').classList.remove('on'); $('#dBig').classList.remove('on'); } });
(function(){
  const fig = f => `<figure><img loading="lazy" src="${f.bild}" alt="${esc(f.titel)}" data-zoom="${f.bild}"><figcaption>${esc(f.titel)}</figcaption></figure>`;
  $('#gallery').innerHTML = ERGEBNISSE.length ? `<div class="gallery">${ERGEBNISSE.map(fig).join('')}</div>` : `<div class="empty">Nach dem Training finden Sie hier die Fotos unserer Flipcharts und Pinnwände.</div>`;
  $$('.unsere-fotos[data-ort]').forEach(el => {
    const fs = ERGEBNISSE.filter(f => (f.orte||[]).includes(el.dataset.ort));
    if (fs.length) el.innerHTML = `<div class="fcbox"><span class="eyebrow">Unsere Ergebnisse</span><div class="gallery">${fs.map(fig).join('')}</div></div>`;
  });
})();

/* ---------- Freie Felder ---------- */
const F = S.f || (S.f = {});
$$('[data-bind]').forEach(el => { el.value = F[el.dataset.bind] || ''; el.addEventListener('input', () => { F[el.dataset.bind] = el.value; save(); }); });

/* ---------- Antreibertest (nach Kälin & Müri) ---------- */
const ITEMS = ["Wenn ich eine Arbeit mache, dann mache ich sie gründlich.","Ich fühle mich verantwortlich, dass diejenigen, die mit mir zu tun haben, sich wohlfühlen.","Ich bin ständig auf Trab.","Wenn ich raste, roste ich.","Anderen gegenüber zeige ich meine Schwächen nicht gerne.","Häufig gebrauche ich den Satz: „Es ist schwierig, etwas so genau zu sagen.“","Ich sage oft mehr, als eigentlich nötig wäre.","Ich habe Mühe, Leute zu akzeptieren, die nicht genau sind.","Es fällt mir schwer, Gefühle zu zeigen.","„Nur nicht lockerlassen“, ist meine Devise.","Wenn ich eine Meinung äußere, begründe ich sie.","Wenn ich einen Wunsch habe, erfülle ich ihn mir schnell.","Ich liefere einen Bericht erst ab, wenn ich ihn mehrere Male überarbeitet habe.","Leute, die „herumtrödeln“, regen mich auf.","Es ist für mich wichtig, von anderen akzeptiert zu werden.","Ich habe eher eine harte Schale, aber einen weichen Kern.","Ich versuche oft herauszufinden, was andere von mir erwarten, um mich danach zu richten.","Leute, die unbekümmert in den Tag hineinleben, kann ich nur schwer verstehen.","Bei Diskussionen unterbreche ich die anderen oft.","Ich löse meine Probleme selbst.","Aufgaben erledige ich möglichst rasch.","Im Umgang mit anderen bin ich auf Distanz bedacht.","Ich sollte viele Aufgaben noch besser erledigen.","Ich kümmere mich persönlich auch um nebensächliche Dinge.","Erfolge fallen nicht vom Himmel, ich muss sie hart erarbeiten.","Für dumme Fehler habe ich wenig Verständnis.","Ich schätze es, wenn andere meine Fragen rasch und bündig beantworten.","Es ist mir wichtig, von anderen zu erfahren, ob ich meine Sache gut gemacht habe.","Wenn ich eine Aufgabe einmal begonnen habe, führe ich sie auch zu Ende.","Ich stelle meine Wünsche und Bedürfnisse zugunsten der Bedürfnisse anderer Personen zurück.","Ich bin anderen gegenüber oft hart, um von ihnen nicht verletzt zu werden.","Ich trommle oft ungeduldig mit den Fingern auf den Tisch (ich bin ungeduldig).","Beim Erklären von Sachverhalten verwende ich gerne die klare Aufzählung: Erstens …, zweitens …, drittens …","Ich glaube, dass die meisten Dinge nicht so einfach sind, wie viele meinen.","Es ist mir unangenehm, andere Leute zu kritisieren.","Bei Diskussionen nicke ich häufig mit dem Kopf.","Ich strenge mich an, um meine Ziele zu erreichen.","Mein Gesichtsausdruck ist eher ernst.","Ich bin nervös.","So schnell kann mich nichts erschüttern.","Meine Probleme gehen die anderen nichts an.","Ich sage oft: „Tempo, Tempo, das muss rascher gehen!“","Ich sage oft: „genau“, „exakt“, „logisch“, „klar“ u. Ä.","Ich sage oft: „Das verstehe ich nicht …“","Ich sage gerne: „Könnten Sie es nicht einmal versuchen?“, und sage nicht gerne: „Versuchen Sie es einmal.“","Ich bin diplomatisch.","Ich versuche, die an mich gestellten Erwartungen zu übertreffen.","Ich mache manchmal zwei Tätigkeiten gleichzeitig.","„Die Zähne zusammenbeißen“, heißt meine Devise.","Trotz enormer Anstrengungen will mir vieles einfach nicht gelingen."];
const ANT = [
 {k:'perfekt', t:'Sei perfekt', q:[1,8,11,13,23,24,33,38,43,47], staerke:'Gründlich, zuverlässig, genau. Auf Ihre Arbeit ist Verlass.', falle:'Nichts ist gut genug. Sie geben ungern ab, überarbeiten endlos und werden ungeduldig mit Fehlern anderer.', mail:'Lang, mit Anhängen, die Bitte steht ganz unten.', erl:'Gut genug ist gut genug. Fehler gehören dazu.'},
 {k:'schnell', t:'Beeil dich', q:[3,12,14,19,21,27,32,39,42,48], staerke:'Schnell, effizient, viel geschafft. Sie kommen zur Sache.', falle:'Hektik, Unterbrechen, Flüchtigkeitsfehler. Sie machen das Lauteste zuerst und haben keine Pausen.', mail:'Zwei Zeilen, kein Kontext, „asap“.', erl:'Ich darf mir Zeit nehmen. Manches darf länger dauern.'},
 {k:'anstrengen', t:'Streng dich an', q:[4,6,10,18,25,29,34,37,44,50], staerke:'Ausdauernd, beharrlich, Sie geben nicht auf.', falle:'Alles muss mühsam sein. Sie suchen den schweren Weg und kommen schwer zum Ende.', mail:'„Ich habe wirklich alles versucht, aber …“', erl:'Ich darf es mir leicht machen. Fertig ist auch gut.'},
 {k:'recht', t:'Mach es allen recht', q:[2,7,15,17,28,30,35,36,45,46], staerke:'Verbindend, rücksichtsvoll, gut im Team.', falle:'Sie sagen Ja, obwohl der Tisch voll ist. Kritik fällt Ihnen schwer, eigene Bedürfnisse kommen zuletzt.', mail:'„Nur wenn es Ihnen passt, kein Stress, sorry für die Störung …“', erl:'Ich darf Nein sagen und bleibe trotzdem okay.'},
 {k:'stark', t:'Sei stark', q:[5,9,16,20,22,26,31,40,41,49], staerke:'Belastbar, ruhig in der Krise, löst Probleme selbst.', falle:'Sie fragen nicht um Hilfe, zeigen keine Gefühle und gehen über Ihre Grenzen.', mail:'Knapp, sachlich, keine Bitte um Hilfe, obwohl es brennt.', erl:'Ich darf um Hilfe bitten. Gefühle zeigen ist Stärke.'}
];
const AN = S.ant || (S.ant = {});
function renderATest(){
  $('#aTest').innerHTML = ITEMS.map((t,i)=>`<div class="aitem ${AN[i+1]?'done':''}" data-i="${i+1}"><p><span>${i+1}</span>${esc(t)}</p><div class="sc">${[1,2,3,4,5].map(v=>`<button type="button" data-v="${v}" class="${AN[i+1]===v?'on':''}">${v}</button>`).join('')}</div></div>`).join('') + `<div class="alegend"><span>1 = gar nicht</span><span>5 = voll und ganz</span></div>`;
  aCount();
}
function aCount(){ const n=Object.keys(AN).length; $('#aBar').style.width=(n/50*100)+'%'; $('#aCount').textContent=`${n} von 50 beantwortet`; }
$('#aTest').addEventListener('click', e => { const b=e.target.closest('button[data-v]'); if(!b) return; const it=b.closest('.aitem'); const i=+it.dataset.i; AN[i]=+b.dataset.v; save(); it.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b)); it.classList.add('done'); aCount(); const nx=it.nextElementSibling; if(nx && nx.classList.contains('aitem') && !AN[i+1]) setTimeout(()=>nx.scrollIntoView({block:'center',behavior:'smooth'}),120); });
$('#aReset').onclick = () => { if(!confirm('Alle Antworten im Test löschen?')) return; Object.keys(AN).forEach(k=>delete AN[k]); save(); renderATest(); toast('Gelöscht'); };
$('#aShow').onclick = () => { showSub($('#antnav'),'ergebnis'); window.scrollTo(0,0); };
function renderAResult(){
  const n=Object.keys(AN).length;
  if(n<50){ $('#aResult').innerHTML = `<div class="empty">Noch ${50-n} Aussagen offen. Beantworten Sie alle 50, dann sehen Sie hier Ihr Ergebnis.<br><br><button class="btn small" type="button" onclick="showSub($('#antnav'),'test')">Zum Test</button></div>`; return; }
  const sc = ANT.map(a=>({...a, s:a.q.reduce((x,i)=>x+(AN[i]||0),0)})); const max=Math.max(...sc.map(a=>a.s));
  const sorted=[...sc].sort((a,b)=>b.s-a.s);
  $('#aResult').innerHTML = `<div class="card"><h3>Ihre Antreiber</h3>${sc.map(a=>`<div class="abar ${a.s===max?'top':''}"><span>${a.t}</span><i><em style="width:${(a.s-10)/40*100}%"></em></i><span>${a.s}</span></div>`).join('')}<p class="hint" style="margin-top:10px">Pro Antreiber sind 10 bis 50 Punkte möglich. Der Strich zeigt 30 Punkte. Bis 30 Punkte: eher förderlich. Ab 30: kann unter Druck bremsen. Ab 40: ein Warnsignal, gut auf sich zu achten.</p></div>`
   + sorted.slice(0,2).map(a=>akarte(a, a===sorted[0]?'Ihr stärkster Antreiber':'Ihr zweiter Antreiber')).join('')
   + `<div class="card lav"><p style="margin:0">Ein Test ist ein Spiegel, kein Urteil. Antreiber haben Sie weit gebracht. Es geht darum, sie zu kennen, damit sie Sie unter Druck nicht steuern.</p></div>`;
}
const akarte = (a, eb) => `<div class="card akarte"><span class="eyebrow">${eb}</span><h3>${a.t}${a.s!=null?` · ${a.s} Punkte`:''}</h3><div class="row"><b>Stärke</b><span>${a.staerke}</span></div><div class="row"><b>Stressfalle</b><span>${a.falle}</span></div><div class="row"><b>Typische Mail</b><span>${a.mail}</span></div><div class="erl">Erlauber: „${a.erl}“</div></div>`;
$('#aFive').innerHTML = ANT.map(a=>akarte({...a,s:null},'Antreiber')).join('');
renderATest();


/* ---------- Mail-Galerie ---------- */
const GALERIE = [
 {von:'Teamleitung', an:'Team (8 Personen)', betreff:'Kurze Frage', text:['Hallo zusammen,','wie Sie ja alle wissen, ist im Moment sehr viel los, und auch die Bereichsleitung hat in der letzten Runde noch einmal betont, wie wichtig die Fallzahlen zum Jahresende sind. Ich habe mir deshalb Gedanken gemacht, wie wir das am besten hinbekommen, auch mit Blick auf die Urlaube und die Weihnachtsfeier, zu der übrigens noch Zusagen fehlen.','Langer Rede kurzer Sinn: Können Sie mir Ihre offenen Fälle schicken?','Viele Grüße'], loes:'Die eigentliche Bitte steht ganz unten, ohne Frist und ohne Format. Drei Themen in einer Mail. Der Betreff sagt nichts.'},
 {von:'Sachgebietsleitung', an:'Herr B.', betreff:'WICHTIG!!! Fristen', text:['Herr B.,','wie bereits MEHRFACH mitgeteilt, sind die Fristen EINZUHALTEN. Ich erwarte, dass das ab sofort funktioniert. Andernfalls werde ich das an anderer Stelle thematisieren müssen.'], loes:'Kritisches Eltern-Ich: Großbuchstaben, Drohung, kein konkreter Auftrag. Was genau soll Herr B. bis wann anders machen? Kritik gehört ins Gespräch, nicht in die Mail.'},
 {von:'Teamleitung', an:'Team', betreff:'Diverses', text:['Hallo,','1. Die Druckerpatronen sind bestellt. 2. Bitte denken Sie an die Zeiterfassung. 3. Ab Januar ändert sich das Verfahren bei den Widersprüchen, Details siehe Anhang (34 Seiten). 4. Wer hat den Schlüssel vom Archiv?','Danke'], loes:'Vier Themen, eines davon wichtig und versteckt (Punkt 3). Wer nur den Betreff liest, verpasst es. Ein Thema pro Mail.'},
 {von:'Bereichsleitung', an:'Teamleitung', betreff:'AW: AW: AW: WG: AW: Termin', text:['Siehe unten. Bitte kümmern.'], loes:'Kein Kontext, kein Ziel, keine Frist. Die Person muss die ganze Kette lesen und raten, was gemeint ist.'},
 {von:'Teamleitung', an:'Frau D.', betreff:'Kleine Bitte, wenn es passt', text:['Liebe Frau D.,','entschuldigen Sie bitte, dass ich Sie schon wieder störe, ich weiß ja, dass Sie gerade sehr viel zu tun haben. Wäre es eventuell irgendwann möglich, dass Sie vielleicht mal schauen, ob der Bescheid noch rausgehen könnte? Nur wenn es zeitlich irgendwie passt, sonst ist es auch nicht schlimm.','Danke und sorry nochmal!'], loes:'Angepasstes Kind: Entschuldigung, Weichmacher, kein Auftrag. Frau D. weiß nicht, dass die Frist morgen abläuft.'},
 {von:'Teamleitung', an:'Herr K. · CC: 12 Personen', betreff:'Bitte um Erledigung', text:['Bitte um Erledigung.','Anhang: Vorgang_final_neu2.pdf'], loes:'Was, bis wann, warum? Und warum lesen zwölf Menschen in CC mit? CC nur für die, die etwas tun oder wissen müssen.'}
];
$('#galerie').innerHTML = GALERIE.map((m,i)=>`<div class="mail"><div class="mh"><b>Mail ${i+1}</b> · <b>Von:</b> ${esc(m.von)} · <b>An:</b> ${esc(m.an)}<br><b>Betreff:</b> ${esc(m.betreff)}</div>${m.text.map(p=>`<p>${esc(p)}</p>`).join('')}<details><summary>Unsere Einschätzung</summary><div class="loes">${esc(m.loes)}</div></details></div>`).join('');

const AMAILS = [
 {a:'Sei perfekt', text:['Hallo zusammen,','im Anhang finden Sie die überarbeitete Fassung (Version 7) der Vertretungsregelung inklusive der Anlagen A bis D, einer Übersicht über die Änderungen gegenüber Version 6 sowie meiner Begründung zu den einzelnen Punkten. Ich habe zusätzlich die Rechtsgrundlagen geprüft und an drei Stellen Formulierungen präzisiert …','(vier Absätze später) … Es wäre schön, wenn Sie bis morgen zustimmen.']},
 {a:'Beeil dich', text:['Zahlen asap. Danke']},
 {a:'Mach es allen recht', text:['Hallo Frau M.,','nur wenn es Ihnen gerade passt, und wirklich kein Stress: Hätten Sie vielleicht irgendwann einen kurzen Blick auf den Entwurf? Sorry, dass ich störe, ich weiß, Sie haben selbst so viel. Danke tausendmal!']},
 {a:'Sei stark', text:['Bericht kommt Freitag. Gruß']},
 {a:'Streng dich an', text:['Hallo,','ich habe wirklich alles versucht und mehrere Abende daran gesessen, aber trotz aller Bemühungen ist es mir noch nicht gelungen, die Zahlen vollständig abzustimmen. Ich bleibe aber dran, auch wenn es schwierig ist.']}
];
$('#amails').innerHTML = AMAILS.map((m,i)=>`<div class="mail"><div class="mh"><b>Antreiber-Mail ${String.fromCharCode(65+i)}</b></div>${m.text.map(p=>`<p>${esc(p)}</p>`).join('')}<details><summary>Auflösen</summary><div class="loes"><b>${m.a}</b></div></details></div>`).join('');

/* ---------- Anfragekarten ---------- */
const ANFRAGEN = [
 ['Mail der Bereichsleitung, 19:48 Uhr','„Können Sie mir bis morgen früh noch eine Übersicht zu den Fallzahlen machen? Danke!“'],
 ['Eine Kollegin aus dem Nachbarteam','„Sie kennen sich doch mit dem neuen Verfahren aus. Können Sie nächste Woche mal eben eine Schulung für mein Team machen?“'],
 ['Ein Mitarbeiter, Freitag 15:30 Uhr','„Können Sie da kurz drüberschauen? Muss heute noch raus.“ Es sind 40 Seiten.'],
 ['Der Betriebsrat','„Wir bräuchten Sie in der AG Gefährdungsbeurteilung. Jeden zweiten Dienstag, ganztägig.“'],
 ['Ein Bürger, dritter Anruf heute','„Ich will jetzt sofort mit der Leitung sprechen. Sonst gehe ich zur Presse.“'],
 ['Das Orga-Team der Weihnachtsfeier','„Sie halten doch wieder die Rede und organisieren das Wichteln, oder?“']
];
let aIdx = -1;
function nextAnfrage(){ let n; do { n=Math.floor(Math.random()*ANFRAGEN.length); } while(n===aIdx && ANFRAGEN.length>1); aIdx=n; const [w,t]=ANFRAGEN[n]; $('#anfrage').innerHTML = `<span class="eyebrow">Anfragekarte ${n+1}</span><h3>${esc(w)}</h3><p style="margin:0;color:#EDE5FA;font-size:17px">${esc(t)}</p>`; }
$('#anfrageBtn').onclick = nextAnfrage; nextAnfrage();

/* ---------- Delegation Poker ---------- */
const STUFEN = [['Ansagen','Ich entscheide und sage es Ihnen.'],['Überzeugen','Ich entscheide und erkläre, warum.'],['Befragen','Ich hole Ihre Meinung ein, dann entscheide ich.'],['Einigen','Wir entscheiden gemeinsam.'],['Beraten','Ich berate, Sie entscheiden.'],['Erkundigen','Sie entscheiden, ich frage danach nach.'],['Delegieren','Sie entscheiden, ich muss es nicht wissen.']];
const DBSP = ['Wer zwischen den Jahren Urlaub nimmt und wer da ist.','Welche Fortbildung jemand im nächsten Jahr besucht.','Neue Regeln für die gemeinsame Ablage.','Zwei Mitarbeitende tauschen untereinander Dienste oder Sprechstunden.','Wie die wöchentliche Teambesprechung abläuft.','Wer welche Anfragen übernimmt.'];
$('#dBsp').innerHTML = `<ul class="clean">${DBSP.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`;
$('#dCards').innerHTML = STUFEN.map(([t,d],i)=>`<button type="button" data-d="${i}"><b>${i+1}</b><strong>${t}</strong><span>${d}</span></button>`).join('');
$('#dCards').addEventListener('click', e => { const b=e.target.closest('[data-d]'); if(!b) return; const i=+b.dataset.d; $('#dBigN').textContent=i+1; $('#dBigT').textContent=STUFEN[i][0]; $('#dBig').classList.add('on'); });
$('#dBig').onclick = () => $('#dBig').classList.remove('on');

/* ---------- Zitatkarten ---------- */
const ZITATE = [
 ['Mich fragt ja eh keiner.','Bindung, Selbstwert, Orientierung und Kontrolle','Mach es allen recht','Sie haben den Eindruck, Ihre Meinung zählt hier nicht. Ich will sie hören: Was würden Sie vorschlagen?'],
 ['Das war schon immer so.','Orientierung und Kontrolle','Sei perfekt','Was hat sich bisher bewährt? Was davon sollten wir auf jeden Fall behalten?'],
 ['Warum muss immer ich das machen?','Selbstwert, Kohärenz','Mach es allen recht oder Streng dich an','Sie haben das Gefühl, mehr zu tragen als andere. Lassen Sie uns gemeinsam auf die Verteilung schauen.'],
 ['Das haben die da oben entschieden. Uns hat keiner gefragt.','Orientierung und Kontrolle, Kohärenz','','Das ärgert Sie, weil Sie nicht beteiligt waren. Was müssten Sie wissen, damit es für Sie Sinn ergibt? Und wo können wir noch mitgestalten?'],
 ['Ich mach hier nur noch Dienst nach Vorschrift.','Lust und Unlust, Kohärenz','Sei stark','Das klingt, als hätten Sie die Freude an der Arbeit verloren. Was ist passiert? Lassen Sie uns in Ruhe darüber reden.'],
 ['Die anderen dürfen das ja auch.','Kohärenz, Selbstwert','','Ihnen ist wichtig, dass es gerecht zugeht. Erklären Sie mir, was Sie sehen. Dann sage ich Ihnen, wie ich es sehe.'],
 ['Das steht nicht in meiner Stellenbeschreibung.','Orientierung und Kontrolle, Selbstwertschutz','Sei stark','Sie wollen wissen, wofür Sie zuständig sind und wofür nicht. Lassen Sie uns das klären. Was macht Ihnen an der Aufgabe Sorgen?'],
 ['Ich habe das jetzt schon dreimal gesagt.','Selbstwert: gesehen werden','Sei perfekt','Sie fühlen sich nicht gehört. Das tut mir leid. Sagen Sie es mir bitte noch einmal, ich höre jetzt genau zu.'],
 ['Wenn das so weitergeht, bin ich bald krank.','Lust und Unlust, Orientierung und Kontrolle','Sei stark oder Streng dich an','Das nehme ich ernst. Lassen Sie uns heute noch zehn Minuten in Ruhe sprechen: Was belastet Sie am meisten?'],
 ['Ist ja egal, was ich denke.','Bindung, Selbstwert','Mach es allen recht','Mir ist es nicht egal. Was denken Sie?']
];
$('#zitate').innerHTML = ZITATE.map(([q,b,a,ant])=>`<div class="zit"><q>${esc(q)}</q><details><summary>Unsere Idee</summary><div class="loes"><b>Bedürfnis:</b> ${esc(b)}${a?`<br><b>Antreiber:</b> vielleicht ${esc(a)}`:''}<br><b>Antwort:</b> „${esc(ant)}“</div></details></div>`).join('');

/* ---------- Emotionale Sätze ---------- */
const EMO = [
 ['Ich mach das nicht mehr mit!','Ich merke, dass Sie an Ihrer Grenze sind. Was ist gerade das Schlimmste für Sie? Lassen Sie uns schauen, was Sie jetzt brauchen.'],
 ['Das ist so ungerecht, immer trifft es uns.','Sie ärgern sich, weil Sie wieder einspringen müssen. Ihnen ist wichtig, dass es fair verteilt ist. Was wäre aus Ihrer Sicht fair?'],
 ['Ich habe Angst, dass ich das nicht schaffe.','Danke, dass Sie das sagen. Sie machen sich Sorgen wegen der Menge. Was würde Ihnen am meisten helfen?'],
 ['Sie haben mir gar nichts zu sagen!','Ich merke, Sie sind richtig wütend. Lassen Sie uns das nicht hier im Flur klären. Haben Sie in einer Stunde Zeit?'],
 ['Warum erfahre ich das als Letzte?','Sie ärgern sich, weil Sie außen vor waren. Das verstehe ich. Ich sage Ihnen jetzt, was ich weiß.'],
 ['Mir reicht\'s, ich lass mich versetzen.','Das klingt, als wäre gerade viel zusammengekommen. Bevor Sie entscheiden: Erzählen Sie mir, was los ist.'],
 ['(Die Mitarbeiterin fängt im Gespräch an zu weinen.)','Kurz Ruhe geben, Taschentuch, Wasser. „Lassen Sie sich Zeit. Wir können auch eine Pause machen.“ Nicht sofort trösten oder lösen.'],
 ['Das ist doch lächerlich, was Sie da verlangen.','Sie halten das für überzogen. Was genau stört Sie daran? Ich will verstehen, was Sie sehen.']
];
$('#emosaetze').innerHTML = EMO.map(([q,a],i)=>`<div class="emo"><span class="eyebrow">Satz ${i+1}</span><q>${esc(q)}</q><details><summary>Eine mögliche Antwort</summary><div class="loes">${esc(a)}</div></details></div>`).join('');

/* ---------- Fälle Kollegiale Beratung ---------- */
const KBF = [
 ['Die Kollegin mit den vielen Anliegen','Frau S. ist sehr engagiert und vertritt im Team viele Anliegen, oft auch die von anderen. Die Teamrunden drehen sich zunehmend um ihre Themen. Andere ziehen sich zurück und sagen nichts mehr. Wenn die Teamleitung eine Entscheidung trifft, die Frau S. nicht passt, kommt am nächsten Tag eine lange Mail mit Kopie an mehrere Stellen.','Wie bekomme ich die Teamrunden wieder für alle geöffnet, ohne Frau S. vor den Kopf zu stoßen?'],
 ['Das Team im Jahresendstress','Zwei Mitarbeitende fallen länger aus. Die anderen fangen auf, die Stimmung ist gereizt, kleine Fehler häufen sich. In der Teamrunde sagt jemand: „Wir können nicht mehr.“ Die Teamleitung selbst arbeitet abends nach.','Wie komme ich mit dem Team gut bis zum Jahresende, ohne dass jemand umfällt?'],
 ['Der Kollege im Rückzug','Herr P. war jahrelang einer der Engagiertesten. Seit einigen Monaten ist er still, macht genau das, was verlangt wird, und antwortet in Mails nur noch knapp. Auf die Frage „Alles in Ordnung?“ sagt er: „Passt schon.“','Wie spreche ich das an, ohne ihn zu bedrängen?'],
 ['Zwei Standorte, ein Team','Das Team arbeitet an zwei Standorten. Informationen kommen nicht überall an, am zweiten Standort fühlt man sich „vergessen“. Absprachen laufen über Flurfunk, Mails gehen mal an alle, mal nicht.','Wie sorge ich dafür, dass alle gleich gut informiert sind?']
];
$('#kbfaelle').innerHTML = KBF.map(([t,s,f],i)=>`<div class="card kbfall"><span class="eyebrow">Fall ${String.fromCharCode(65+i)}</span><h3>${esc(t)}</h3><p>${esc(s)}</p><p style="margin:0"><b>Die Frage:</b> ${esc(f)}</p></div>`).join('');

/* ---------- Killerphrasen ---------- */
const KILLER = [
 ['Das haben wir schon immer so gemacht.','Was hat sich daran bewährt? Und was hat sich seitdem verändert?'],
 ['Das klappt bei uns nicht.','Was genau würde nicht klappen?'],
 ['Dafür haben wir keine Zeit.','Wofür nehmen wir uns gerade die Zeit, und ist das wichtiger?'],
 ['Dafür sind wir nicht zuständig.','Wer ist zuständig, und wie bringen wir es dorthin?'],
 ['Das sehen die da oben eh anders.','Angenommen, wir hätten die Zustimmung: Was würden wir dann tun?'],
 ['Da kann ja jeder kommen.','Was bräuchten Sie, um dem Vorschlag eine Chance zu geben?'],
 ['Das ist doch alles Theorie.','Was wäre für Sie ein erster praktischer Schritt?'],
 ['Das haben wir schon mal versucht.','Was haben wir damals gelernt? Was wäre heute anders?']
];
$('#killer').innerHTML = KILLER.map(([k,c])=>`<div class="zit"><q>${esc(k)}</q><details><summary>Ein möglicher Konter</summary><div class="loes">„${esc(c)}“</div></details></div>`).join('');

/* ---------- Hack News ---------- */
const HACKS = [
 ['Alle 2 Minuten eine Störung','Wer mit Microsoft 365 arbeitet, wird im Schnitt alle zwei Minuten durch ein Meeting, eine Mail oder eine Nachricht unterbrochen. Das sind 275 Unterbrechungen am Tag. Dazu kommen pro Tag 117 Mails und 153 Teams-Nachrichten.','Microsoft Work Trend Index 2025','https://www.microsoft.com/en-us/worklab/work-trend-index/breaking-down-infinite-workday'],
 ['Gesagt ist nicht verstanden','Ein Forschungsteam um Donald Sull bat Tausende mittlere Führungskräfte, die fünf wichtigsten Prioritäten ihres Unternehmens zu nennen. Bei fünf Versuchen traf nur gut die Hälfte überhaupt eine davon. Prioritäten, die nicht ausgesprochen und nachgefragt werden, kommen nicht an.','Sull, Homkes und Sull, Harvard Business Review 2015','https://www.perdoo.com/resources/blog/your-strategy-is-failing-and-its-not-the-strategys-fault'],
 ['Der Dringlichkeitsirrtum','Wer eine Mail bekommt, glaubt, die Absenderin erwarte eine schnellere Antwort, als sie es tut. Das stresst, vor allem nach Feierabend. Ein kurzer Satz zur erwarteten Antwortzeit löst das.','Giurge und Bohns 2021, acht Experimente','https://news.cornell.edu/node/322477'],
 ['Meetingfreie Tage','Eine Untersuchung in 76 Unternehmen fand nach Einführung meetingfreier Tage deutlich mehr Produktivität, mehr Kooperation und mehr Zufriedenheit.','Laker u. a., MIT Sloan Management Review 2022','https://sloanreview.mit.edu/article/the-surprising-impact-of-meeting-free-days/'],
 ['Wer nachfragt, wird gemocht','Menschen, die mehr Fragen stellen, vor allem Nachfragen, werden von ihrem Gegenüber mehr gemocht. Die meisten erwarten das nicht.','Huang u. a., Harvard 2017','https://www.hks.harvard.edu/centers/cpl/publications/it-doesnt-hurt-ask-question-asking-increases-liking'],
 ['Nur 2 Prozent','Eine Studie mit 932 Gesprächen fand: Nur rund zwei Prozent endeten dann, wenn beide es wollten. Wir merken kaum, wann das Gegenüber fertig ist.','Mastroianni u. a., PNAS 2021','https://news.harvard.edu/gazette/story/2021/03/researchers-find-conversations-dont-end-when-people-want-them-to/'],
 ['Feedback ist gefragter, als wir denken','Nur 2,6 Prozent der Leute sagten einer Person, dass sie etwas im Gesicht hatte. Fünf Experimente zeigen: Wir unterschätzen, wie sehr andere ein konstruktives Feedback wollen.','Abi-Esber u. a. 2022','https://pubmed.ncbi.nlm.nih.gov/35324242/'],
 ['Melden lohnt sich','Menschen unterschätzen deutlich, wie sehr es andere schätzen, wenn man sich einfach bei ihnen meldet. Je überraschender, desto größer die Freude.','Liu u. a. 2022','https://pubmed.ncbi.nlm.nih.gov/35816566/']
];
$('#hacks').innerHTML = HACKS.map(([t,x,q,u],i)=>`<div class="card hack"><span class="eyebrow">Hack News ${i+1}</span><h3>${esc(t)}</h3><p>${esc(x)}</p><p class="hint" style="margin:0">Quelle: <a href="${u}" target="_blank" rel="noopener">${esc(q)}</a></p></div>`).join('');

/* ---------- Satzstarter ---------- */
const SENT = [
 ['In Mails: Ziel und Auftrag klar machen',['Ich schreibe Ihnen, weil …','Mein Ziel ist, dass wir bis … ','Von Ihnen brauche ich bis … ','Die Entscheidung liegt bei …, ich gebe Ihnen bis … Bescheid.']],
 ['In Mails: Eingrenzen',['In dieser Mail geht es nur um … Zu … schreibe ich Ihnen gesondert.','Ich beantworte heute Punkt 1. Die anderen Punkte nehmen wir in die Teamrunde.','Dafür bin ich nicht zuständig. Ansprechpartnerin ist …','Bitte antworten Sie nur mir, nicht allen.']],
 ['In Mails: Abgrenzen und Nein sagen',['Das kann ich bis … nicht übernehmen. Möglich ist …','Ich lese Mails zweimal am Tag. Sie hören bis … von mir.','Ich verstehe Ihren Ärger. In der Sache bleibt es bei …','Den Ton dieser Mail möchte ich so nicht stehen lassen. Lassen Sie uns dazu sprechen.']],
 ['In Mails: Das Pingpong beenden',['Ich fasse zusammen, was wir bisher wissen: …','Unser Ziel war … Was wir jetzt noch erreichen können, ist …','Das klären wir besser im Gespräch. Passt Ihnen … um … Uhr?','Damit ist für mich alles geklärt. Ich melde mich, wenn sich etwas ändert.']],
 ['Im Gespräch: Einsteigen',['Ich möchte mit Ihnen über … sprechen, weil …','Mir ist aufgefallen, dass …','Mir ist wichtig, dass …','Ich habe 15 Minuten. Mein Ziel ist, dass wir am Ende …']],
 ['Im Gespräch: Erwartungen klar machen',['Ich erwarte von Ihnen, dass …, weil …','Konkret heißt das: …','Woran merken wir beide, dass es klappt?','Was brauchen Sie von mir, damit das gelingt?']],
 ['Im Gespräch: Grenzen setzen',['Ich verstehe Ihren Standpunkt. Meine Entscheidung ist trotzdem …','Das ist nicht verhandelbar. Verhandelbar ist …','So möchte ich nicht miteinander sprechen. Lassen Sie uns sachlich bleiben.','Das liegt nicht in meiner Verantwortung. Entscheiden kann das …']],
 ['Im Gespräch: Widersprechen, ohne abzuwerten',['Ich sehe das anders, und zwar weil …','Da habe ich andere Informationen: …','Was bringt Sie zu dieser Einschätzung?','Wir sehen das unterschiedlich. Was heißt das für unser weiteres Vorgehen?']],
 ['Im Gespräch: Vereinbaren statt anordnen',['Was schlagen Sie vor?','Wir vereinbaren: … bis …','Wie halten wir nach, ob es klappt?','Fassen Sie bitte kurz zusammen, was wir vereinbart haben.']],
 ['Mails mit Auftrag',['Ich brauche von Ihnen bis … ','Kurz zum Hintergrund: …','Bitte geben Sie mir bis … Bescheid, ob …','Danke! Ich melde mich bis … mit …']],
 ['Nein sagen',['Mir ist wichtig, dass … Deshalb übernehme ich das nicht.','Bis morgen schaffe ich das nicht. Bis Freitag kann ich es Ihnen zusagen.','Das passt gerade nicht. Was ich Ihnen anbieten kann, ist …','Ich will nur zusagen, was ich auch halten kann.']],
 ['Prioritäten klären',['Was passiert, wenn das eine Woche liegen bleibt?','Wenn ich das übernehme, bleibt … liegen. Was ist Ihnen wichtiger?','Bis wann brauchen Sie es wirklich?','Zuerst kommt …, weil … Das andere hat Zeit bis …']],
 ['Als wer ich spreche',['Als Mensch verstehe ich gut, dass …','Als Ihre Führungskraft entscheide ich …','Ich sage das jetzt in meiner Rolle als …','Was ich persönlich denke, ist das eine. In meiner Rolle bin ich verantwortlich für …']],
 ['Feedback geben',['Ich habe eine Rückmeldung zu …, möchten Sie sie hören?','Mir ist aufgefallen, dass …','Das hat zur Folge, dass …','Ich wünsche mir, dass …']],
 ['Gefühle auffangen',['Ich sehe, dass Sie das gerade sehr beschäftigt.','Sie ärgern sich, weil …','Was brauchen Sie gerade?','Wollen wir das jetzt klären oder morgen in Ruhe?']],
 ['Gemeinsam entscheiden',['Wie wir heute entscheiden: …','Ist das ein schwerwiegender Einwand oder eine Vorliebe?','Können Sie damit leben, dass wir es so ausprobieren?','Was müsste sich ändern, damit Sie mitgehen können?']],
 ['Aus dem Drama-Dreieck aussteigen',['Was brauchen Sie, um das selbst zu lösen?','Was ist passiert, und was machen wir jetzt?','Was davon ist wirklich meine Aufgabe?']],
 ['Einsteigen, unterbrechen, wieder aufnehmen',['Ich möchte mit Ihnen über … sprechen. Mir ist wichtig, dass wir eine Lösung finden.','Ich merke, wir drehen uns im Kreis. Ich möchte hier unterbrechen und morgen um 10 Uhr weitersprechen.','Ich habe noch einmal über unser Gespräch nachgedacht. Mir ist wichtig, dass es nicht zwischen uns steht.']],
 ['Konflikte',['Danke für Ihre Nachricht. Ich melde mich morgen bis 10 Uhr bei Ihnen.','Lassen Sie uns das kurz persönlich besprechen. Passt Ihnen …?','Mir ist wichtig, dass wir das gemeinsam klären.']]
];
$('#sentences').innerHTML = SENT.map(([t,arr])=>`<div class="card"><h3>${esc(t)}</h3>${arr.map(s=>`<div class="sent"><q>${esc(s)}</q><button class="btn ghost small" data-copy="${esc(s)}" aria-label="Kopieren">Kopieren</button></div>`).join('')}</div>`).join('');
document.addEventListener('click', e => { const b=e.target.closest('[data-copy]'); if(b) copy(b.dataset.copy); });

/* ---------- Prompts ---------- */
const PROMPTS = [
 ['Eine Mail prüfen lassen','Du bist ein erfahrener Coach für Führungskommunikation. Prüfe meine Mail unten:\n1. Steht die Bitte im ersten Satz? Mit Frist?\n2. Aus welchem Ich-Zustand der Transaktionsanalyse ist sie geschrieben?\n3. Schreib sie neu nach GROW: Ziel zuerst, nötiger Hintergrund, Optionen, wer macht was bis wann.\nHalte sie kurz und freundlich. Hier ist die Mail:\n[Mail ohne Namen einfügen]'],
 ['Ein freundliches Nein formulieren','Hilf mir, eine Anfrage freundlich, aber klar abzulehnen. Nutze den Aufbau Ja-Nein-Ja nach William Ury: Erst was mir wichtig ist, dann ein klares Nein ohne lange Rechtfertigung, dann ein Angebot. Gib mir zwei Varianten, eine für ein Gespräch und eine als Mail.\nDie Anfrage: [Situation allgemein beschreiben]'],
 ['Ein schwieriges Gespräch üben','Lass uns ein Gespräch üben. Du spielst eine Mitarbeiterin oder einen Mitarbeiter, ich bin die Führungskraft.\nSituation: [Situation allgemein beschreiben]\nReagiere realistisch, auch emotional, aber nicht übertrieben. Antworte immer nur mit einem Satz oder zwei. Wenn ich „Stopp“ schreibe, gib mir Feedback: Was hat gewirkt, was nicht, und welcher Satz hätte besser gepasst?'],
 ['Eine wütende Mail beantworten','Ich habe eine verärgerte Mail bekommen. Hilf mir, nicht sofort zu reagieren. Fasse zuerst zusammen, worum es in der Sache geht und welches Bedürfnis vermutlich dahintersteckt. Schlag mir dann eine kurze Antwort vor, die nichts klärt, sondern ein persönliches Gespräch anbietet.\nDie Mail: [ohne Namen einfügen]']
];
$('#prompts').innerHTML = PROMPTS.map(([t,p])=>`<div class="card prompt"><h3>${esc(t)}</h3><pre>${esc(p)}</pre><button class="btn small" data-copy="${esc(p)}">Prompt kopieren</button></div>`).join('');

/* ---------- Mein Plan ---------- */
function planText(){ const f=k=>(F[k]||'').trim()||'…';
 return `MEIN PLAN · Kommunikations-Bootcamp\n\nAb Montag tue ich:\n${f('p15')}\n\nMein Satz für das nächste Gespräch über Prioritäten:\n${f('prio_satz')}\n\nMein Vorhaben für Januar\nGoal: ${f('g')}\nReality: ${f('r')}\nOptions: ${f('o')}\nWay forward: ${f('w')}\n\nDiese heimliche Regel würde ich ändern:\n${f('heimlich')}\n\nMein Nein-Satz:\n${f('nein')}\n\nMeine Antwort auf zwei Ebenen:\n${f('ebenen')}\n\nTeamregeln, das tun wir immer:\n${f('r_immer')}\n\nTeamregeln, das tun wir nie:\n${f('r_nie')}\n\nMein Feedback\nBeobachtung: ${f('fb_b')}\nWirkung: ${f('fb_w')}\nWunsch: ${f('fb_u')}`; }
$('#planCopy').onclick = () => copy(planText());
$('#planPrint').onclick = () => { $('#print-area').innerHTML = planText().split('\n\n').map(b=>{ const [h,...r]=b.split('\n'); return `<h3>${esc(h)}</h3>${r.map(x=>`<p>${esc(x)}</p>`).join('')}`; }).join(''); document.body.classList.add('printing'); window.print(); setTimeout(()=>document.body.classList.remove('printing'),500); };

/* ---------- Folien ---------- */
(function(){const N=FOLIEN,src=i=>"folien/"+String(i+1).padStart(2,"0")+".jpg";let cur=0;
const g=$('#folGrid');g.innerHTML=Array.from({length:N},(_,i)=>`<button type="button" data-f="${i}"><img loading="lazy" src="${src(i)}" alt="Folie ${i+1}"><span>Folie ${i+1}</span></button>`).join('');
const v=$('#folView'),im=$('#folImg'),c=$('#folCount');
function go(n){cur=Math.max(0,Math.min(N-1,n));im.src=src(cur);im.alt="Folie "+(cur+1);c.textContent=String(cur+1);[cur+1,cur-1].forEach(k=>{if(k>=0&&k<N){new Image().src=src(k)}});}
function open(n){v.classList.add("on");document.body.style.overflow="hidden";go(n);}
function close(){v.classList.remove("on");document.body.style.overflow="";if(document.fullscreenElement)document.exitFullscreen?.();}
g.addEventListener("click",e=>{const b=e.target.closest("[data-f]");if(b)open(+b.dataset.f);});
$('#folStart').onclick=()=>open(0);
$('#folPrev').onclick=e=>{e.stopPropagation();go(cur-1)};
$('#folNext').onclick=e=>{e.stopPropagation();go(cur+1)};
$('#folClose').onclick=close;
$('#folFs').onclick=e=>{e.stopPropagation();const fe=document.fullscreenElement||document.webkitFullscreenElement;if(!fe){(v.requestFullscreen||v.webkitRequestFullscreen||function(){}).call(v);}else{(document.exitFullscreen||document.webkitExitFullscreen).call(document);}};
im.onclick=e=>{const r=im.getBoundingClientRect();go(e.clientX>r.left+r.width/3?cur+1:cur-1);};
addEventListener("keydown",e=>{if(!v.classList.contains("on"))return;if(["ArrowRight","PageDown"," ","Enter"].includes(e.key)){e.preventDefault();go(cur+1)}else if(["ArrowLeft","PageUp","Backspace"].includes(e.key)){e.preventDefault();go(cur-1)}else if(e.key==="Escape"){close()}});
let tx=null;v.addEventListener("touchstart",e=>tx=e.touches[0].clientX,{passive:true});v.addEventListener("touchend",e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)go(d<0?cur+1:cur-1);tx=null;});
})();

route();

/* ---------- Führungstreppe: anonyme Abstimmung ---------- */
(function(){
  const STUFEN = [
    ['Ich arbeite mit', 'Ich arbeite fachlich voll mit. Führung läuft nebenbei. Oft bin ich die beste Fachkraft im Team.', 'Ich bearbeite selbst Vorgänge wie alle anderen.'],
    ['Alle fragen mich', 'Ich bin für alles die Anlaufstelle. Ohne mich läuft wenig. Ich entscheide fast alles selbst. Für Führungsaufgaben bleibt wenig Zeit.', 'Jede Rückfrage landet auf meinem Tisch.'],
    ['Ich regle die Abläufe', 'Zuständigkeiten, Vertretungen und Abläufe sind geklärt. Ich lege fest, was getan wird und wie.', 'Es gibt einen Vertretungsplan und klare Wege für jeden Vorgang.'],
    ['Wir arbeiten nach Zielen', 'Ich sage, was erreicht werden soll. Wie, entscheidet das Team selbst. Ich habe Zeit, den Bereich weiterzuentwickeln.', '„Anträge sind in zwei Wochen bearbeitet.“ Wie, regelt das Team.'],
    ['Wir wissen, wofür', 'Das Team organisiert sich weitgehend selbst. Ich sorge für Sinn, Zusammenhalt und den Blick aufs Ganze.', 'Das Team weiß, wofür es da ist, und verteilt Aufgaben selbst.']
  ];
  const box = $('#treppe'); if (!box) return;
  S.treppe = S.treppe || {};
  if (!S.treppe.id) { S.treppe.id = Array.from(crypto.getRandomValues(new Uint8Array(12)), b => (b % 36).toString(36)).join(''); save(); }
  function draw(){
    box.innerHTML = [4,3,2,1,0].map(i => `<div class="st"><span class="nr">${i+1}</span><div><b>${esc(STUFEN[i][0])}</b><p>${esc(STUFEN[i][1])}<br><i>z. B. ${esc(STUFEN[i][2])}</i></p>
      <div class="wahl"><button type="button" data-t="heute" data-s="${i+1}" class="${S.treppe.heute===i+1?'on':''}">Hier steht mein Team heute</button><button type="button" class="z ${S.treppe.ziel===i+1?'on':''}" data-t="ziel" data-s="${i+1}">Hier wollen wir in einem Jahr stehen</button></div></div></div>`).join('');
  }
  function show(d){
    const max = Math.max(1, ...d.heute, ...d.ziel);
    $('#tStand').textContent = d.stimmen ? `${d.stimmen} ${d.stimmen===1?'Person hat':'Personen haben'} heute abgestimmt.` : 'Heute hat noch niemand abgestimmt.';
    $('#tErgebnis').innerHTML = `<div class="tleg"><span><i></i>Heute</span><span><i class="z"></i>In einem Jahr</span></div><div class="terg">` + [4,3,2,1,0].map(i => `<div class="r"><span>${i+1} · ${esc(STUFEN[i][0])}</span><div class="bars"><div class="bl"><div class="bar"><i style="width:${d.heute[i]/max*100}%"></i></div><em>${d.heute[i]}</em></div><div class="bl"><div class="bar z"><i style="width:${d.ziel[i]/max*100}%"></i></div><em>${d.ziel[i]}</em></div></div></div>`).join('') + '</div>';
  }
  async function load(){
    try { const r = await fetch('/api/treppe', {cache:'no-store'}); if (r.ok) show(await r.json()); else $('#tStand').textContent = 'Ergebnis gerade nicht erreichbar.'; }
    catch(e){ $('#tStand').textContent = 'Ergebnis gerade nicht erreichbar.'; }
  }
  async function send(){
    try { const r = await fetch('/api/treppe', {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({id:S.treppe.id, heute:S.treppe.heute||null, ziel:S.treppe.ziel||null})});
      if (r.ok) { show(await r.json()); toast('Gespeichert'); } else toast('Hat nicht geklappt. Bitte noch einmal.'); }
    catch(e){ toast('Keine Verbindung. Bitte noch einmal.'); }
  }
  box.addEventListener('click', e => { const b = e.target.closest('button[data-t]'); if (!b) return;
    const t = b.dataset.t, v = +b.dataset.s; S.treppe[t] = S.treppe[t] === v ? null : v; save(); draw(); send(); });
  $('#tLaden').addEventListener('click', load);
  draw(); load();
  setInterval(() => { if ($('#sub-treppe').classList.contains('show') && $('#p-spannungsfelder').classList.contains('show') && !document.hidden) load(); }, 8000);
})();

/* ---------- Hinweis vor dem Abschalten ---------- */
(function(){
  const ab = new Date('2027-09-17T00:00:00'), off = new Date('2027-12-18T00:00:00'), now = new Date();
  if (now < ab) return;
  const tage = Math.max(0, Math.ceil((off - now) / 86400000));
  const el = $('#offlineHinweis');
  el.innerHTML = tage > 0
    ? `<b>Dieser Begleitraum geht am 18. Dezember 2027 offline.</b> Noch ${tage} Tage: Speichern Sie die Inhalte jetzt als PDF. <span>Zu den PDFs →</span>`
    : `<b>Dieser Begleitraum geht in Kürze offline.</b> Speichern Sie die Inhalte jetzt als PDF. <span>Zu den PDFs →</span>`;
  el.hidden = false;
})();
