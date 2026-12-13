#!/usr/bin/env python3
"""Static site generator for leopold.glass — writes index.html (EN) and de/index.html (DE).
Edit texts in T below, then run: python3 build.py"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://leopold.glass"
MAIL = "info@sklarnaleopold.cz"
TEL = "+420 777 716 326"
TEL_LINK = "+420777716326"
FORM = "https://formspree.io/f/xojoqqpw"

# Logos: put files in img/logos/<slug>.svg|png — if missing, a neutral wordmark is shown.
LOGO_CLIENTS = [
    ("fermat", "FERMAT"),
    ("teijin", "Teijin Automotive"),
    ("thk", "THK RHYTHM"),
    ("dako", "DAKO-CZ"),
    ("slovacke", "Slovácké strojírny"),
]
NAMED_CLIENTS = ["Škoda Auto", "ZETOR TRACTORS", "JULI Motorenwerk", "ExperBuy Deutschland",
                 "GST Austria", "TOS Čelákovice"]

T = {
"en": dict(
  path="/", other="de", other_path="/de/", other_label="Deutsch",
  title="Machine Safety Windows for CNC Machine Tools · EN ISO 23125 · Leopold Glass",
  desc="Complete safety viewing windows for lathes and machining centres: toughened glass + polycarbonate bonded in a frame. Classes A–C to EN ISO 23125, EU delivery, declaration of conformity.",
  nav=["Products", "Resistance classes", "Replacement", "References", "Contact"],
  cta="Request a quote",
  eyebrow="Machine safety windows · EN ISO 23125 · EN ISO 16090-1",
  h1="Safety windows for machine tools. Ready to install.",
  sub="We build complete viewing windows — toughened glass and polycarbonate bonded into a frame — for lathes, machining centres and transfer machines. Resistance classes A to C, delivered across the EU with a declaration of conformity.",
  cta2="See resistance classes",
  facts=[("A₁–C₃", "resistance classes"), ("1 day", "to your quote"), ("4–6 weeks", "production"), ("since 1991", "family glass workshop")],
  sec_products="What we supply",
  products=[
    ("Complete window panels", "Toughened glass on the machine side, polycarbonate as the retaining layer, bonded and sealed in a frame — optionally with an air gap. Built to your drawing."),
    ("Glazing for your frames", "Machine builders send us their own frames and we glaze them in series, panel after panel, to the same specification."),
    ("Replacement windows", "Like-for-like replacement of aged windows on machines in use, measured from your drawing or the old panel."),
  ],
  sec_build="How a window is built",
  build_lbl=dict(machine="MACHINE SIDE", operator="OPERATOR SIDE", esg="Toughened glass (ESG)", esg2="protects the PC from coolant and chips",
                 pc="Polycarbonate", pc2="absorbs the impact energy", frame="Frame", frame2="bonded and sealed all round", gap="Air gap (optional)"),
  build_note="The build-up — polycarbonate thickness, glass thickness and frame — is specified per resistance class and machine. For class C3 (up to 8,000 J) that means at least 15 mm polycarbonate plus toughened glass on the machine side.",
  sec_classes="Resistance classes — EN ISO 23125, Table A.2",
  th=["Class", "Chuck ø (mm)", "Projectile", "Max. impact energy"],
  quote_need="<strong>For a quote we need:</strong> width × height (mm), resistance class or machine type, quantity. A drawing helps but can follow later.",
  sec_repl="Polycarbonate ages. Your windows should not.",
  repl_text="Cooling lubricants attack polycarbonate without any visible sign. After nine months of contact, a window can retain only around 60 % of its original retention capacity. That is why our windows keep the polycarbonate behind toughened glass — and why viewing windows should be replaced after five years at the latest.",
  repl_cta="Quote for replacement windows",
  sec_docs="Documentation",
  docs=[("Declaration of conformity", "Supplied with every delivery."),
        ("Tested build-up", "Our glazing composition was tested by the Military Technical Institute (VTÚ) in Slavičín, Czech Republic. Test report on request."),
        ("EN ISO 23125 · EN ISO 16090-1", "Lathes and machining centres. We follow revisions of both standards.")],
  sec_refs="Machine builders and plants we supply",
  refs_more="Also supplied:",
  sec_process="How it works",
  steps=[("Enquiry", "Dimensions, class or machine type, quantity."), ("Quote", "Including shipping, within 1 working day."),
         ("Production", "4–6 weeks from order, depending on class and quantity."), ("Delivery", "EU courier, glass packaging, declaration of conformity.")],
  ship="Shipping across the EU is quoted together with the windows. EU B2B invoices under reverse charge.",
  sec_form="Request a quote",
  f=dict(company="Company", name="Contact name", email="Email", phone="Phone (optional)", cls="Resistance class",
         notsure="Not sure — tell us the machine", qty="Quantity (pcs)", dims="Dimensions and details",
         dims_ph="e.g. 520 × 380 mm, class B2, machine type …", send="Send enquiry",
         consent="We use your details only to answer this enquiry.",
         drawing="Have a drawing? Send it to {mail} after submitting.", ok="Thank you — your enquiry has arrived. We will reply within 1 working day.",
         err="Sending failed. Please email us at {mail}."),
  sec_contact="Contact",
  about="Sklo Leopold s.r.o. is a glass workshop in Oslavany near Brno, Czech Republic, run by the same family since 1991. We laminate, bend and assemble technical safety glazing — machine viewing windows are our main product.",
  company_lbl="Company", vat_lbl="VAT ID", addr="Oslavany, Czech Republic",
  footer="Manufacturer of machine safety windows · EU delivery",
),
"de": dict(
  path="/de/", other="en", other_path="/", other_label="English",
  title="Sichtscheiben für Werkzeugmaschinen · EN ISO 23125 · Leopold Glass",
  desc="Komplette Maschinenschutzscheiben für Drehmaschinen und Bearbeitungszentren: ESG + Polycarbonat im Rahmen verklebt. Klassen A–C nach EN ISO 23125, EU-Lieferung, Konformitätserklärung.",
  nav=["Produkte", "Widerstandsklassen", "Austausch", "Referenzen", "Kontakt"],
  cta="Angebot anfordern",
  eyebrow="Maschinenschutzscheiben · EN ISO 23125 · EN ISO 16090-1",
  h1="Sichtscheiben für Werkzeugmaschinen. Einbaufertig.",
  sub="Wir fertigen komplette Sichtscheiben – Einscheibensicherheitsglas und Polycarbonat, im Rahmen verklebt – für Drehmaschinen, Bearbeitungszentren und Transfermaschinen. Widerstandsklassen A bis C, EU-weite Lieferung mit Konformitätserklärung.",
  cta2="Widerstandsklassen ansehen",
  facts=[("A₁–C₃", "Widerstandsklassen"), ("1 Tag", "bis zum Angebot"), ("4–6 Wochen", "Fertigung"), ("seit 1991", "Glaswerkstatt in Familienhand")],
  sec_products="Was wir liefern",
  products=[
    ("Komplette Sichtscheiben", "ESG auf der Maschinenseite, Polycarbonat als Rückhalteschicht, im Rahmen verklebt und abgedichtet – auf Wunsch mit Luftspalt. Nach Ihrer Zeichnung."),
    ("Verglasung Ihrer Rahmen", "Maschinenhersteller schicken uns ihre eigenen Rahmen, wir verglasen sie in Serie – Scheibe für Scheibe nach derselben Spezifikation."),
    ("Ersatzscheiben", "Austausch gealterter Scheiben an Maschinen im Einsatz – nach Zeichnung oder nach der alten Scheibe."),
  ],
  sec_build="Aufbau einer Sichtscheibe",
  build_lbl=dict(machine="MASCHINENSEITE", operator="BEDIENERSEITE", esg="Einscheibensicherheitsglas (ESG)", esg2="schützt das PC vor Kühlschmierstoff und Spänen",
                 pc="Polycarbonat", pc2="nimmt die Aufprallenergie auf", frame="Rahmen", frame2="umlaufend verklebt und abgedichtet", gap="Luftspalt (optional)"),
  build_note="Der Aufbau – Polycarbonatstärke, Glasstärke und Rahmen – wird je Widerstandsklasse und Maschine festgelegt. Für Klasse C3 (bis 8.000 J) bedeutet das mindestens 15 mm Polycarbonat plus ESG auf der Maschinenseite.",
  sec_classes="Widerstandsklassen – EN ISO 23125, Tabelle A.2",
  th=["Klasse", "Spannfutter ø (mm)", "Projektil", "Max. Aufprallenergie"],
  quote_need="<strong>Für ein Angebot brauchen wir:</strong> Breite × Höhe (mm), Widerstandsklasse oder Maschinentyp, Stückzahl. Eine Zeichnung hilft, kann aber nachgereicht werden.",
  sec_repl="Polycarbonat altert. Ihre Sichtscheiben sollten es nicht.",
  repl_text="Kühlschmierstoffe greifen Polycarbonat an – ohne sichtbare Spuren. Nach neun Monaten Kontakt kann eine Scheibe nur noch rund 60 % ihres ursprünglichen Rückhaltevermögens haben. Deshalb liegt bei uns das Polycarbonat hinter ESG – und deshalb sollten Sichtscheiben spätestens nach fünf Jahren getauscht werden.",
  repl_cta="Angebot für Ersatzscheiben",
  sec_docs="Dokumentation",
  docs=[("Konformitätserklärung", "Liegt jeder Lieferung bei."),
        ("Geprüfter Aufbau", "Unser Scheibenaufbau wurde vom Militärtechnischen Institut (VTÚ) in Slavičín, Tschechien, geprüft. Prüfbericht auf Anfrage."),
        ("EN ISO 23125 · EN ISO 16090-1", "Drehmaschinen und Bearbeitungszentren. Wir verfolgen die Revisionen beider Normen.")],
  sec_refs="Maschinenhersteller und Werke, die wir beliefern",
  refs_more="Außerdem geliefert an:",
  sec_process="Ablauf",
  steps=[("Anfrage", "Maße, Klasse oder Maschinentyp, Stückzahl."), ("Angebot", "Inklusive Versand, innerhalb eines Werktags."),
         ("Fertigung", "4–6 Wochen ab Bestellung, je nach Klasse und Menge."), ("Lieferung", "EU-Kurier, Glasverpackung, Konformitätserklärung.")],
  ship="Der Versand in alle EU-Länder wird zusammen mit den Scheiben angeboten. EU-B2B-Rechnungen im Reverse-Charge-Verfahren.",
  sec_form="Angebot anfordern",
  f=dict(company="Unternehmen", name="Ansprechpartner", email="E-Mail", phone="Telefon (optional)", cls="Widerstandsklasse",
         notsure="Nicht sicher – Maschine angeben", qty="Stückzahl", dims="Maße und Details",
         dims_ph="z. B. 520 × 380 mm, Klasse B2, Maschinentyp …", send="Anfrage senden",
         consent="Wir verwenden Ihre Angaben nur zur Beantwortung dieser Anfrage.",
         drawing="Zeichnung vorhanden? Senden Sie sie nach dem Absenden an {mail}.", ok="Vielen Dank – Ihre Anfrage ist angekommen. Sie erhalten innerhalb eines Werktags eine Antwort.",
         err="Senden fehlgeschlagen. Bitte schreiben Sie an {mail}."),
  sec_contact="Kontakt",
  about="Sklo Leopold s.r.o. ist eine Glaswerkstatt in Oslavany bei Brünn, Tschechien, seit 1991 in Familienhand. Wir laminieren, biegen und montieren technische Sicherheitsverglasungen – Sichtscheiben für Werkzeugmaschinen sind unser Hauptprodukt.",
  company_lbl="Firma", vat_lbl="USt-IdNr.", addr="Oslavany, Tschechien",
  footer="Hersteller von Maschinenschutzscheiben · EU-Lieferung",
),
}

CLASSES = [("ca", "A₁–A₃", "&lt; 130", "30 × 19 mm / 0.625 kg", "310–2 000 J"),
           ("cb", "B₁–B₃", "130–260", "40 × 25 mm / 1.25 kg", "1 562–4 000 J"),
           ("cc", "C₁–C₃", "260–500", "50 × 30 mm / 2.50 kg", "3 124–8 000 J")]

CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--accent:#E8A020;--accent-d:#B9770C;--ink:#16222E;--text:#22313F;--muted:#5D6D7C;--line:#DDE2E7;--surface:#F4F6F8;--dark:#16222E;--font:'IBM Plex Sans',system-ui,sans-serif}
html{scroll-behavior:smooth}
body{font-family:var(--font);color:var(--text);font-size:16px;line-height:1.6;background:#fff}
a{color:inherit}
.w{max-width:1120px;margin:0 auto;padding:0 24px}
header{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hd{display:flex;align-items:center;gap:28px;height:64px}
.logo{font-weight:600;font-size:18px;text-decoration:none;color:var(--ink);letter-spacing:-.01em;display:flex;align-items:center;gap:10px}
.logo i{display:block;width:22px;height:22px;border:3px solid var(--accent);border-radius:3px}
nav{display:flex;gap:22px;margin-left:auto}
nav a{font-size:14px;text-decoration:none;color:var(--muted)}
nav a:hover{color:var(--ink)}
.lang{font-size:13px;color:var(--muted);text-decoration:none;border:1px solid var(--line);border-radius:4px;padding:4px 10px}
.btn{display:inline-block;padding:12px 22px;background:var(--accent);color:#fff;border:0;border-radius:4px;font:600 15px var(--font);text-decoration:none;cursor:pointer}
.btn:hover{background:var(--accent-d)}
.btn.sm{padding:8px 16px;font-size:14px}
.btn.ghost{background:transparent;border:1px solid rgba(255,255,255,.35);color:#fff}
.btn.ghost:hover{background:rgba(255,255,255,.08)}
.hero{background:var(--dark);color:#E6ECF1;padding:84px 0 0;overflow:hidden}
.hero-g{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.eyebrow{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600;margin-bottom:16px}
h1{font-size:46px;line-height:1.1;font-weight:600;color:#fff;letter-spacing:-.02em;margin-bottom:20px}
.sub{font-size:18px;color:#B5C2CD;max-width:560px;margin-bottom:32px}
.ctas{display:flex;gap:12px;flex-wrap:wrap}
.facts{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(255,255,255,.12);margin-top:72px}
.fact{padding:22px 0 26px}
.fact b{display:block;font-size:24px;color:#fff;font-weight:600}
.fact span{font-size:13px;color:#91A1AF}
.hero-art svg{width:100%;height:auto;display:block}
section{padding:88px 0}
section.alt{background:var(--surface)}
h2{font-size:32px;line-height:1.2;font-weight:600;color:var(--ink);letter-spacing:-.015em;margin-bottom:36px;max-width:720px}
.k{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-d);font-weight:600;margin-bottom:10px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:6px;padding:28px;border-top:3px solid var(--accent)}
.card h3{font-size:18px;color:var(--ink);margin-bottom:10px;font-weight:600}
.card p{font-size:15px;color:var(--muted)}
.build{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.build svg{width:100%;height:auto}
.note{font-size:15px;color:var(--muted);border-left:3px solid var(--accent);padding-left:18px}
table{width:100%;border-collapse:collapse;font-size:15px;background:#fff;border:1px solid var(--line);border-radius:6px;overflow:hidden}
th{text-align:left;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:14px 18px;border-bottom:1px solid var(--line);background:var(--surface)}
td{padding:16px 18px;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:0}
.cb_{display:inline-block;font-size:13px;font-weight:700;padding:3px 10px;border-radius:3px}
.ca{background:#E3EEF8;color:#17439A}.cb{background:#E2F1EA;color:#1B6050}.cc{background:#F7E4E0;color:#A02814}
.need{margin-top:18px;font-size:15px;color:var(--muted)}
.need strong{color:var(--ink)}
.repl{background:var(--dark);color:#C9D4DD}
.repl h2{color:#fff}
.repl-g{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.repl p{font-size:17px;margin-bottom:28px}
.meter{background:#0F1923;border:1px solid rgba(255,255,255,.1);border-radius:8px;padding:32px}
.bar{margin-bottom:22px}
.bar:last-child{margin-bottom:0}
.bar-l{display:flex;justify-content:space-between;font-size:14px;margin-bottom:8px;color:#B5C2CD}
.bar-t{height:14px;background:rgba(255,255,255,.08);border-radius:2px;overflow:hidden}
.bar-f{height:100%;background:var(--accent)}
.bar-f.low{background:#C2523C}
.docs{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.doc{padding:24px 0;border-top:2px solid var(--ink)}
.doc h3{font-size:17px;color:var(--ink);margin-bottom:8px}
.doc p{font-size:15px;color:var(--muted)}
.logos{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-bottom:28px}
.lg{height:96px;display:flex;align-items:center;justify-content:center;border:1px solid var(--line);border-radius:6px;background:#fff;padding:18px}
.lg img{max-width:100%;max-height:48px;filter:grayscale(1);opacity:.75}
.lg span{font-weight:600;font-size:15px;color:#8796A3;text-align:center;letter-spacing:.02em}
.more{font-size:15px;color:var(--muted)}
.more b{color:var(--ink);font-weight:600}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;counter-reset:s}
.step{padding-top:18px;border-top:1px solid var(--line)}
.step::before{counter-increment:s;content:"0" counter(s);display:block;font-size:28px;font-weight:600;color:var(--accent);margin-bottom:8px}
.step h3{font-size:17px;color:var(--ink);margin-bottom:6px}
.step p{font-size:15px;color:var(--muted)}
.ship{margin-top:32px;font-size:15px;color:var(--muted)}
.contact-g{display:grid;grid-template-columns:1.3fr .7fr;gap:48px}
form{background:#fff;border:1px solid var(--line);border-radius:8px;padding:32px}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px}
label{display:block;font-size:13px;font-weight:500;color:var(--muted);margin-bottom:6px}
input,select,textarea{width:100%;padding:11px 12px;border:1px solid #C9D1D8;border-radius:4px;font:15px var(--font);color:var(--text);background:#fff}
input:focus,select:focus,textarea:focus{outline:2px solid var(--accent);outline-offset:-1px;border-color:var(--accent)}
textarea{min-height:110px;resize:vertical;margin-bottom:16px}
.req{color:var(--accent-d)}
.small{font-size:13px;color:var(--muted);margin-top:14px}
.msg{display:none;padding:16px;border-radius:6px;margin-top:16px;font-size:15px}
.msg.ok{display:block;background:#E2F1EA;color:#1B6050}
.msg.err{display:block;background:#F7E4E0;color:#A02814}
.side p{font-size:15px;color:var(--muted);margin-bottom:24px}
.side dl{font-size:15px}
.side dt{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-top:14px}
.side dd a{text-decoration:none;font-weight:500;color:var(--ink)}
footer{background:var(--dark);color:#91A1AF;font-size:14px;padding:32px 0}
.ft{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer b{color:#fff;font-weight:600}
@media(max-width:900px){
 nav{display:none}
 .hero-g,.build,.repl-g,.contact-g{grid-template-columns:1fr}
 .hero-art{max-width:420px}
 h1{font-size:34px}
 .cards,.docs{grid-template-columns:1fr}
 .steps,.facts{grid-template-columns:1fr 1fr}
 .logos{grid-template-columns:repeat(2,1fr)}
 section{padding:64px 0}
 h2{font-size:26px}
}
@media(max-width:560px){.fg{grid-template-columns:1fr}.hd .btn{display:none}td,th{padding:12px 10px;font-size:14px}}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def hero_svg():
    # Exploded view of a window panel: glass, PC, frame
    return """<svg viewBox="0 0 420 360" role="img" aria-label="Window panel">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9FC4D8" stop-opacity=".55"/><stop offset="1" stop-color="#5D8EA8" stop-opacity=".25"/></linearGradient>
<linearGradient id="p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E6EEF2" stop-opacity=".35"/><stop offset="1" stop-color="#C9D6DD" stop-opacity=".12"/></linearGradient></defs>
<g transform="translate(40 40) skewY(-14)">
 <rect x="150" y="70" width="210" height="190" rx="6" fill="none" stroke="#7C8C99" stroke-width="16"/>
 <rect x="95" y="95" width="190" height="170" rx="3" fill="url(#p)" stroke="#C9D6DD" stroke-width="2"/>
 <rect x="40" y="120" width="190" height="170" rx="3" fill="url(#g)" stroke="#9FC4D8" stroke-width="2"/>
 <line x1="60" y1="140" x2="110" y2="140" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
 <line x1="60" y1="152" x2="90" y2="152" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
</g>
<g font-family="IBM Plex Sans,sans-serif" font-size="12" fill="#91A1AF" letter-spacing=".06em">
 <text x="58" y="352">ESG</text><text x="140" y="352">PC</text><text x="232" y="352">FRAME</text>
 <circle cx="50" cy="348" r="4" fill="#9FC4D8"/><circle cx="132" cy="348" r="4" fill="#C9D6DD"/><circle cx="224" cy="348" r="4" fill="#7C8C99"/>
</g></svg>"""


def section_svg(L):
    b = L["build_lbl"]
    return f"""<svg viewBox="0 0 620 380" role="img" aria-label="{esc(b['esg'])}, {esc(b['pc'])}, {esc(b['frame'])}">
<g font-family="IBM Plex Sans,sans-serif">
<text x="60" y="20" font-size="11" font-weight="600" fill="#B9770C" letter-spacing=".1em">{b['machine']}</text>
<text x="260" y="38" font-size="11" font-weight="600" fill="#5D6D7C" letter-spacing=".1em" text-anchor="end">{b['operator']}</text>
<path d="M20 50 L50 70 M20 90 L50 100 M20 130 L50 128" stroke="#C2523C" stroke-width="2" fill="none" marker-end="url(#a)"/>
<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" fill="#C2523C"/></marker></defs>
<rect x="60" y="44" width="200" height="22" fill="#5D6D7C"/>
<rect x="60" y="334" width="200" height="22" fill="#5D6D7C"/>
<rect x="66" y="66" width="22" height="268" fill="#9FC4D8" fill-opacity=".75" stroke="#5D8EA8"/>
<rect x="88" y="66" width="46" height="268" fill="#F4F6F8" stroke="#DDE2E7" stroke-dasharray="4 4"/>
<rect x="134" y="66" width="60" height="268" fill="#E3EAEE" stroke="#9AAAB6"/>
<rect x="60" y="66" width="6" height="268" fill="#22313F"/><rect x="194" y="66" width="6" height="268" fill="#22313F"/>
<rect x="200" y="66" width="60" height="268" fill="#fff"/>
<g stroke="#9AAAB6" stroke-width="1"><line x1="77" y1="190" x2="300" y2="110"/><line x1="111" y1="200" x2="300" y2="190"/><line x1="164" y1="210" x2="300" y2="270"/><line x1="230" y1="345" x2="300" y2="345"/></g>
<g font-size="15" font-weight="600" fill="#16222E">
<text x="310" y="106">{b['esg']}</text><text x="310" y="186">{b['gap']}</text><text x="310" y="266">{b['pc']}</text><text x="310" y="341">{b['frame']}</text></g>
<g font-size="13" fill="#5D6D7C">
<text x="310" y="125">{b['esg2']}</text><text x="310" y="285">{b['pc2']}</text><text x="310" y="360">{b['frame2']}</text></g>
</g></svg>"""


def logos_html():
    out = []
    for slug, name in LOGO_CLIENTS:
        f = next((f"img/logos/{slug}.{e}" for e in ("svg", "png", "webp") if os.path.exists(os.path.join(ROOT, f"img/logos/{slug}.{e}"))), None)
        inner = f'<img src="/{f}" alt="{esc(name)}" loading="lazy">' if f else f"<span>{esc(name)}</span>"
        out.append(f'<div class="lg">{inner}</div>')
    return "\n".join(out)


def page(lang):
    L = T[lang]
    nav_ids = ["products", "classes", "replacement", "references", "contact"]
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(nav_ids, L["nav"]))
    facts = "".join(f"<div class=fact><b>{a}</b><span>{b}</span></div>" for a, b in L["facts"])
    cards = "".join(f"<div class=card><h3>{a}</h3><p>{b}</p></div>" for a, b in L["products"])
    rows = "".join(f'<tr><td><span class="cb_ {c}">{k}</span></td><td>{d}</td><td>{p}</td><td><strong>{e}</strong></td></tr>' for c, k, d, p, e in CLASSES)
    th = "".join(f"<th>{h}</th>" for h in L["th"])
    docs = "".join(f"<div class=doc><h3>{a}</h3><p>{b}</p></div>" for a, b in L["docs"])
    steps = "".join(f"<div class=step><h3>{a}</h3><p>{b}</p></div>" for a, b in L["steps"])
    f = L["f"]
    mail_a = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    yrs = {"en": ("new window", "after 9 months in coolant"), "de": ("neue Scheibe", "nach 9 Monaten Kühlschmierstoff")}[lang]
    url = SITE + L["path"]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(L['title'])}</title>
<meta name="description" content="{esc(L['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="de" href="{SITE}/de/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:title" content="{esc(L['title'])}">
<meta property="og:description" content="{esc(L['desc'])}">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Sklo Leopold s.r.o.","alternateName":"Leopold Glass","url":"{SITE}","email":"{MAIL}","telephone":"{TEL_LINK}","vatID":"CZ21989184","address":{{"@type":"PostalAddress","addressLocality":"Oslavany","addressCountry":"CZ"}}}}</script>
</head>
<body>
<header><div class="w hd">
<a class="logo" href="{L['path']}"><i></i>Leopold Glass</a>
<nav>{nav}</nav>
<a class="lang" href="{L['other_path']}" hreflang="{L['other']}">{L['other_label']}</a>
<a class="btn sm" href="#contact">{L['cta']}</a>
</div></header>

<div class="hero"><div class="w">
<div class="hero-g">
<div>
<div class="eyebrow">{L['eyebrow']}</div>
<h1>{L['h1']}</h1>
<p class="sub">{L['sub']}</p>
<div class="ctas"><a class="btn" href="#contact">{L['cta']}</a><a class="btn ghost" href="#classes">{L['cta2']}</a></div>
</div>
<div class="hero-art">{hero_svg()}</div>
</div>
<div class="facts">{facts}</div>
</div></div>

<section id="products"><div class="w">
<div class="k">{L['nav'][0]}</div>
<h2>{L['sec_products']}</h2>
<div class="cards">{cards}</div>
</div></section>

<section class="alt"><div class="w build">
<div>{section_svg(L)}</div>
<div><div class="k">{L['sec_build']}</div><p class="note">{L['build_note']}</p></div>
</div></section>

<section id="classes"><div class="w">
<div class="k">{L['nav'][1]}</div>
<h2>{L['sec_classes']}</h2>
<div style="overflow-x:auto"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="need">{L['quote_need']}</p>
</div></section>

<section id="replacement" class="repl"><div class="w repl-g">
<div>
<div class="k" style="color:var(--accent)">{L['nav'][2]}</div>
<h2>{L['sec_repl']}</h2>
<p>{L['repl_text']}</p>
<a class="btn" href="#contact" data-topic="replacement">{L['repl_cta']}</a>
</div>
<div class="meter">
<div class="bar"><div class="bar-l"><span>{yrs[0]}</span><b>100 %</b></div><div class="bar-t"><div class="bar-f" style="width:100%"></div></div></div>
<div class="bar"><div class="bar-l"><span>{yrs[1]}</span><b>~60 %</b></div><div class="bar-t"><div class="bar-f low" style="width:60%"></div></div></div>
</div>
</div></section>

<section><div class="w">
<div class="k">{L['sec_docs']}</div>
<div class="docs">{docs}</div>
</div></section>

<section id="references" class="alt"><div class="w">
<div class="k">{L['nav'][3]}</div>
<h2>{L['sec_refs']}</h2>
<div class="logos">{logos_html()}</div>
<p class="more"><b>{L['refs_more']}</b> {' · '.join(NAMED_CLIENTS)}</p>
</div></section>

<section><div class="w">
<div class="k">{L['sec_process']}</div>
<div class="steps">{steps}</div>
<p class="ship">{L['ship']}</p>
</div></section>

<section id="contact" class="alt"><div class="w">
<div class="k">{L['nav'][4]}</div>
<h2>{L['sec_form']}</h2>
<div class="contact-g">
<form id="qf" action="{FORM}" method="POST">
<input type="hidden" name="_language" value="{lang}">
<input type="hidden" name="topic" id="topic" value="">
<div class="fg">
<div><label for="company">{f['company']} <span class=req>*</span></label><input id="company" name="company" required autocomplete="organization"></div>
<div><label for="contact_name">{f['name']} <span class=req>*</span></label><input id="contact_name" name="contact" required autocomplete="name"></div>
<div><label for="email">{f['email']} <span class=req>*</span></label><input id="email" type="email" name="email" required autocomplete="email"></div>
<div><label for="phone">{f['phone']}</label><input id="phone" type="tel" name="phone" autocomplete="tel"></div>
<div><label for="cls">{f['cls']}</label><select id="cls" name="resistance_class"><option value="">–</option><option>A₁ / A₂ / A₃</option><option>B₁ / B₂ / B₃</option><option>C₁ / C₂ / C₃</option><option>{f['notsure']}</option></select></div>
<div><label for="qty">{f['qty']}</label><input id="qty" type="number" name="quantity" min="1" placeholder="1"></div>
</div>
<label for="notes">{f['dims']}</label>
<textarea id="notes" name="notes" placeholder="{esc(f['dims_ph'])}"></textarea>
<button class="btn" type="submit">{f['send']}</button>
<p class="small">{f['drawing'].format(mail=mail_a)} {f['consent']}</p>
<div class="msg" id="msg"></div>
</form>
<div class="side">
<p>{L['about']}</p>
<dl>
<dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd>
<dt>Tel.</dt><dd><a href="tel:{TEL_LINK}">{TEL}</a></dd>
<dt>{L['company_lbl']}</dt><dd>Sklo Leopold s.r.o., {L['addr']}</dd>
<dt>{L['vat_lbl']}</dt><dd>CZ21989184</dd>
</dl>
</div>
</div>
</div></section>

<footer><div class="w ft">
<div><b>Leopold Glass</b> · Sklo Leopold s.r.o. · {L['addr']} · CZ21989184</div>
<div>{L['footer']}</div>
</div></footer>

<script>
document.querySelectorAll('[data-topic]').forEach(a=>a.addEventListener('click',()=>{{document.getElementById('topic').value=a.dataset.topic}}));
document.getElementById('qf').addEventListener('submit',async e=>{{
 e.preventDefault();const fm=e.target,m=document.getElementById('msg'),b=fm.querySelector('button');b.disabled=true;
 try{{const r=await fetch(fm.action,{{method:'POST',body:new FormData(fm),headers:{{Accept:'application/json'}}}});
  if(!r.ok)throw 0;fm.querySelectorAll('input,select,textarea').forEach(x=>{{if(x.type!=='hidden')x.value=''}});
  m.className='msg ok';m.textContent={f['ok']!r};
  window.dataLayer=window.dataLayer||[];window.dataLayer.push({{event:'generate_lead',language:'{lang}'}});
  if(typeof gtag==='function')gtag('event','generate_lead',{{language:'{lang}'}});
 }}catch(_){{m.className='msg err';m.innerHTML={f['err'].format(mail=mail_a)!r};b.disabled=false}}
}});
</script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "de"), exist_ok=True)
    for lang, rel in (("en", "index.html"), ("de", "de/index.html")):
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as fh:
            fh.write(page(lang))
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as fh:
        fh.write(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}/</loc></url><url><loc>{SITE}/de/</loc></url></urlset>
""")
    with open(os.path.join(ROOT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built")


if __name__ == "__main__":
    main()
