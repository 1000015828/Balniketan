"""
Generates index.html for Bal Niketan Secondary School, Chandrapur.
Run: python3 build_site.py
Writes to ./build/index.html (assets/school-hero.jpg must sit alongside it).
"""

import os

OUT_DIR = "build"
os.makedirs(OUT_DIR, exist_ok=True)

SCHOOL_NAME = "Bal Niketan Secondary School"
LOCATION = "Chandrapur, Nepal"

# ---------------------------------------------------------------------------
# Content model — kept as plain Python data so sections can be generated
# programmatically instead of hand-typed HTML.
# ---------------------------------------------------------------------------

FACILITIES = [
    ("🏫", "Modern Classrooms", "Bright, well-ventilated classrooms built for focused learning."),
    ("💻", "Computer Lab", "Modern computer facilities for digital literacy and practical skills."),
    ("🔬", "Science Lab", "Well-equipped labs for practical experiments and discovery."),
    ("📚", "Library", "A rich collection of books and learning resources for every grade."),
    ("🏠", "Hostel", "Safe residential facility for out-of-town students."),
    ("⚽", "Sports Ground", "Space for football, volleyball, basketball, cricket and athletics."),
    ("🚌", "Transportation", "Safe and reliable transport across Chandrapur and nearby areas."),
    ("🍽️", "Cafeteria", "Clean, hygienic food facilities for students and staff."),
    ("🩺", "First Aid / Health Care", "On-site first-aid support and medical assistance when required."),
    ("🔒", "Security / CCTV", "A secure campus monitored around the clock."),
]

HOSTEL_FEATURES = [
    ("🛏️", "Separate Accommodation", "Separate, supervised residential blocks for boarding students."),
    ("🍛", "Dining Hall", "A shared dining hall serving nutritious daily meals."),
    ("📚", "Study Room", "Quiet, dedicated space for homework and revision."),
    ("👨‍🏫", "Warden Supervision", "Dedicated wardens on-site for round-the-clock supervision."),
    ("🔒", "Safe Environment", "A secure, disciplined home away from home."),
    ("🚿", "Clean Washrooms", "Well-maintained, hygienic washroom facilities."),
]

GRADE_LEVELS = ["Nursery", "LKG", "UKG", "Grade 1–3", "Grade 4–5", "Grade 6–8", "Grade 9–10", "Grade 11", "Grade 12"]

SUBJECTS = [
    "English", "Nepali", "Mathematics", "Science", "Social Studies",
    "Computer Science", "Health & Physical Education", "Moral Education",
    "Art & Craft", "Optional Mathematics",
]

PLUS_TWO_STREAMS = ["Management", "Humanities"]

TEACHING_METHOD = [
    ("🧩", "Activity-Based Learning", "Concepts introduced through hands-on activity, not rote memorisation."),
    ("👥", "Small Group Instruction", "Smaller groups so teachers can track individual progress closely."),
    ("📊", "Regular Assessment", "Ongoing assessment rather than a single high-stakes test."),
    ("💬", "Open Classroom Discussion", "Students encouraged to ask, question and discuss ideas openly."),
]

ADMISSION_STEPS = [
    ("01", "Inquiry", "Visit the school office or call to check seat availability for the desired grade."),
    ("02", "Document Submission", "Submit the completed form along with the required documents."),
    ("03", "Interaction / Entrance", "A short interaction (and a basic entrance check for higher grades)."),
    ("04", "Fee Payment", "Complete the admission fee payment at the school office."),
    ("05", "Confirmation", "Receive confirmation and orientation details for the new session."),
]

ADMISSION_DOCUMENTS = [
    "Filled admission form",
    "Birth certificate (original + photocopy)",
    "Transfer certificate from previous school (if applicable)",
    "Previous grade's report card / mark sheet",
    "Recent passport-size photographs",
    "Copy of parent/guardian citizenship or ID",
]

STUDENT_LIFE = [
    ("⚽", "Sports", "Inter-house and inter-school tournaments across the year."),
    ("🎭", "Clubs", "Debate, science, eco and literary clubs run by students."),
    ("🎉", "Cultural Programs", "Annual cultural day celebrating music, dance and drama."),
    ("🚌", "Educational Tours", "Field visits and educational tours tied to the curriculum."),
    ("🏆", "Competitions", "Inter-school quiz, art and sports competitions."),
]

NOTICES = [
    ("Admission", "Admission Open", "Admissions are now open for the new academic session."),
    ("Meeting", "Parent–Teacher Meeting", "Parents are requested to attend the upcoming meeting."),
    ("Sports", "Sports Week", "Annual sports activities will be conducted soon."),
    ("Exam", "Terminal Exam Routine", "The terminal examination routine has been published at the notice board."),
    ("Holiday", "Holiday Notice", "The school will remain closed for the upcoming public holiday."),
]

ACHIEVEMENTS = [
    ("25+", "Years of Service"),
    ("1000+", "Students"),
    ("50+", "Teachers & Staff"),
    ("100%", "Commitment to Education"),
]


def facility_cards(items):
    return "\n".join(
        f'<div class="card"><div class="icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>'
        for icon, title, desc in items
    )


def method_cards(items):
    return "\n".join(
        f'<div class="card"><div class="icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>'
        for icon, title, desc in items
    )


def chip_list(items):
    return "\n".join(f'<span class="chip">{item}</span>' for item in items)


def subject_pills(items):
    return "\n".join(f'<span class="pill">{item}</span>' for item in items)


def admission_timeline(steps):
    rows = []
    for i, (num, title, desc) in enumerate(steps):
        delay = f" reveal-delay-{min(i,3)}" if i else ""
        rows.append(
            f'<div class="tl-row reveal{delay}">'
            f'<div class="tl-num">{num}</div>'
            f'<div class="tl-card"><h3>{title}</h3><p>{desc}</p></div>'
            f'</div>'
        )
    return "\n".join(rows)


def document_list(docs):
    return "\n".join(f"<li>{d}</li>" for d in docs)


def notice_rows(notices):
    return "\n".join(
        f'<div class="notice"><span class="tag">{tag}</span><p><b>{title} —</b> {desc}</p></div>'
        for tag, title, desc in notices
    )


def stat_blocks(stats):
    return "\n".join(
        f'<div class="stat"><h2>{num}</h2><p>{label}</p></div>' for num, label in stats
    )


HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{SCHOOL_NAME} — {LOCATION}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500&family=Work+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<style>
:root{{
    --ink:#0b2f4f; --ink-deep:#081f38; --gold:#d9a441; --gold-soft:#eec87a;
    --terracotta:#b5533c; --cloud:#f7f4ec; --stone:#e3dbc9;
    --charcoal:#26241f; --charcoal-soft:#5a564c;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html{{scroll-behavior:smooth;}}
body{{background:var(--cloud);color:var(--charcoal);font-family:'Work Sans',sans-serif;line-height:1.7;overflow-x:hidden;}}
h1,h2,h3{{font-family:'Fraunces',serif;color:var(--ink);font-weight:600;letter-spacing:-0.01em;}}
.eyebrow{{font-family:'IBM Plex Mono',monospace;font-size:12px;letter-spacing:0.18em;text-transform:uppercase;color:var(--terracotta);display:block;margin-bottom:14px;}}
a{{color:inherit;}}

.paver-strip{{height:22px;width:100%;background:radial-gradient(circle at 10px 0, transparent 12px, var(--gold) 12.5px 13px, transparent 13.5px),repeating-linear-gradient(90deg,var(--terracotta) 0 20px,var(--gold) 20px 40px,var(--charcoal-soft) 40px 60px,var(--stone) 60px 80px);background-size:20px 22px, auto;opacity:.92;}}
.paver-strip.animated{{animation:driftPattern 26s linear infinite;}}
@keyframes driftPattern{{from{{background-position:0 0,0 0;}}to{{background-position:0 0,640px 0;}}}}

.reveal{{opacity:0;transform:translateY(28px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1);}}
.reveal.is-visible{{opacity:1;transform:translateY(0);}}
.reveal-delay-1.is-visible{{transition-delay:.08s;}}
.reveal-delay-2.is-visible{{transition-delay:.16s;}}
.reveal-delay-3.is-visible{{transition-delay:.24s;}}

header{{background:rgba(8,31,56,.72);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);padding:14px 6%;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:1000;border-bottom:1px solid rgba(217,164,65,.25);transition:background .3s,border-color .3s;flex-wrap:wrap;gap:10px;}}
header.scrolled{{background:rgba(8,31,56,.94);border-bottom:1px solid rgba(217,164,65,.5);}}
.logo{{display:flex;align-items:center;gap:14px;}}
.logo-icon{{width:46px;height:46px;border-radius:50%;background:var(--gold);color:var(--ink-deep);display:flex;align-items:center;justify-content:center;font-family:'Fraunces',serif;font-weight:700;font-size:18px;}}
.logo h1{{font-size:18px;color:#fff;font-weight:600;}}
.logo p{{font-family:'IBM Plex Mono',monospace;font-size:9.5px;letter-spacing:.12em;color:var(--gold);text-transform:uppercase;margin-top:2px;}}
nav{{display:flex;align-items:center;gap:2px;flex-wrap:wrap;}}
nav a{{color:#e9e4d6;text-decoration:none;margin-left:4px;padding:7px 12px;font-size:13px;font-weight:500;border-radius:20px;transition:.25s;}}
nav a:hover{{background:rgba(217,164,65,.16);color:var(--gold);}}

.hero{{position:relative;min-height:88vh;background:linear-gradient(180deg,rgba(8,31,56,.25) 0%,rgba(8,31,56,.68) 58%,rgba(8,31,56,.96) 100%),url("assets/school-hero.jpg");background-size:cover;background-attachment:fixed;background-position:center 30%;display:flex;align-items:flex-end;padding:70px 8% 0;isolation:isolate;}}
.hero::before{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 75% 10%, rgba(217,164,65,.16), transparent 55%);pointer-events:none;}}
.hero-inner{{max-width:780px;color:#fff;padding-bottom:44px;position:relative;z-index:2;}}
.hero .eyebrow{{color:var(--gold);opacity:0;animation:fadeUp .8s ease forwards;animation-delay:.15s;}}
.hero h2{{font-size:clamp(36px,5.2vw,56px);color:#fff;line-height:1.08;margin-bottom:20px;font-weight:600;opacity:0;animation:fadeUp .9s ease forwards;animation-delay:.3s;}}
.hero h2 em{{font-style:italic;font-weight:500;color:var(--gold);}}
.hero p{{font-size:18px;color:#e3ddcd;max-width:520px;margin-bottom:28px;opacity:0;animation:fadeUp .9s ease forwards;animation-delay:.45s;}}
.btn-row{{display:flex;gap:14px;flex-wrap:wrap;opacity:0;animation:fadeUp .9s ease forwards;animation-delay:.6s;margin-bottom:26px;}}
.quick-links{{display:flex;gap:10px;flex-wrap:wrap;padding-bottom:56px;opacity:0;animation:fadeUp .9s ease forwards;animation-delay:.72s;}}
.quick-links a{{font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;color:var(--gold-soft);border:1px solid rgba(238,200,122,.4);padding:9px 16px;border-radius:20px;transition:.2s;}}
.quick-links a:hover{{background:rgba(217,164,65,.14);border-color:var(--gold);}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(18px);}}to{{opacity:1;transform:translateY(0);}}}}

.btn{{display:inline-block;padding:15px 30px;border-radius:2px;text-decoration:none;font-weight:600;font-size:14px;letter-spacing:.02em;transition:.25s;border:1.5px solid var(--gold);}}
.btn-solid{{background:var(--gold);color:var(--ink-deep);}}
.btn-solid:hover{{background:var(--gold-soft);transform:translateY(-2px);box-shadow:0 8px 22px rgba(217,164,65,.35);}}
.btn-outline{{background:transparent;color:#fff;}}
.btn-outline:hover{{background:rgba(255,255,255,.1);transform:translateY(-2px);}}

section{{padding:100px 8%;}}
.section-head{{max-width:640px;margin:0 auto 50px;text-align:left;}}
.section-head.center{{margin:0 auto 56px;text-align:center;}}
.section-head h2{{font-size:clamp(28px,3.4vw,42px);}}

.about{{display:grid;grid-template-columns:1.05fr 1fr;gap:56px;align-items:center;}}
.about-frame{{position:relative;border-radius:2px;overflow:hidden;}}
.about-frame img{{width:100%;display:block;transition:transform .6s ease;}}
.about-frame:hover img{{transform:scale(1.04);}}
.about-frame::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:10px;background:repeating-linear-gradient(90deg,var(--terracotta) 0 16px,var(--gold) 16px 32px,var(--charcoal-soft) 32px 48px,var(--stone) 48px 64px);}}
.about-text p{{color:var(--charcoal-soft);margin-bottom:14px;}}

.principal{{background:#fff;border:1px solid var(--stone);padding:32px;margin-top:36px;position:relative;}}
.principal::before{{content:"“";font-family:'Fraunces',serif;font-size:64px;color:var(--gold);position:absolute;top:8px;left:20px;line-height:1;}}
.principal blockquote{{font-style:italic;font-size:17px;color:var(--charcoal-soft);margin-left:36px;}}
.principal cite{{display:block;margin-top:14px;margin-left:36px;font-style:normal;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--terracotta);}}

.stats{{background:var(--ink-deep);display:grid;grid-template-columns:repeat(4,1fr);text-align:center;padding:60px 8%;gap:20px;position:relative;}}
.stats::before{{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--gold),transparent);}}
.stat h2{{font-family:'Fraunces',serif;font-size:44px;color:var(--gold);font-weight:600;}}
.stat p{{font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#cfd8e3;margin-top:6px;}}

.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:2px;background:var(--stone);border:1px solid var(--stone);}}
.card{{background:var(--cloud);padding:32px 26px;transition:.3s;position:relative;}}
.card::before{{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform .35s ease;}}
.card:hover{{background:#fffdf7;}}
.card:hover::before{{transform:scaleX(1);}}
.card .icon{{font-size:28px;margin-bottom:12px;display:inline-block;transition:transform .3s;}}
.card:hover .icon{{transform:translateY(-3px) scale(1.08);}}
.card h3{{font-size:16.5px;margin-bottom:8px;font-weight:600;}}
.card p{{color:var(--charcoal-soft);font-size:14px;}}

.bg-alt{{background:#eef1f6;}}
.bg-white{{background:#fff;}}

.chip-row{{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0 8px;}}
.chip{{font-family:'IBM Plex Mono',monospace;font-size:11.5px;letter-spacing:.04em;background:var(--ink-deep);color:var(--gold-soft);padding:9px 16px;border-radius:20px;}}
.pill{{display:inline-block;background:#fff;border:1px solid var(--stone);color:var(--charcoal);font-size:13.5px;padding:8px 14px;border-radius:20px;margin:4px 6px 0 0;}}

.timeline{{max-width:900px;margin:0 auto;position:relative;}}
.timeline::before{{content:"";position:absolute;left:29px;top:14px;bottom:14px;width:2px;background:linear-gradient(180deg,var(--gold),var(--terracotta));}}
@media(min-width:760px){{.timeline::before{{left:50%;transform:translateX(-1px);}}}}
.tl-row{{display:grid;grid-template-columns:60px 1fr;gap:24px;margin-bottom:40px;position:relative;}}
@media(min-width:760px){{
    .tl-row{{grid-template-columns:1fr 60px 1fr;}}
    .tl-row:nth-child(even) .tl-card{{grid-column:1;text-align:right;}}
    .tl-row:nth-child(odd) .tl-card{{grid-column:3;}}
    .tl-row:nth-child(even) .tl-num,.tl-row:nth-child(odd) .tl-num{{grid-column:2;}}
}}
.tl-num{{width:56px;height:56px;border-radius:50%;background:var(--ink-deep);color:var(--gold);display:flex;align-items:center;justify-content:center;font-family:'Fraunces',serif;font-weight:600;font-size:18px;border:2px solid var(--gold);z-index:2;}}
.tl-card{{background:#fff;padding:22px 26px;border:1px solid var(--stone);}}
.tl-card h3{{font-size:17px;margin-bottom:6px;}}
.tl-card p{{color:var(--charcoal-soft);font-size:14px;}}

.doc-list{{max-width:640px;margin:0 auto;background:#fff;border:1px solid var(--stone);padding:30px 34px;}}
.doc-list li{{color:var(--charcoal-soft);margin-bottom:10px;list-style:none;position:relative;padding-left:22px;}}
.doc-list li::before{{content:"—";position:absolute;left:0;color:var(--terracotta);}}

.fee-note{{max-width:640px;margin:26px auto 0;background:var(--ink-deep);color:#e9e4d6;padding:20px 26px;border-left:4px solid var(--gold);font-size:14.5px;}}

.notice-list{{max-width:820px;margin:0 auto;}}
.notice{{background:#fff;border-left:4px solid var(--terracotta);padding:20px 24px;margin-bottom:14px;display:flex;gap:16px;align-items:flex-start;transition:.25s;}}
.notice:hover{{border-left-color:var(--gold);transform:translateX(4px);}}
.notice .tag{{font-family:'IBM Plex Mono',monospace;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--terracotta);white-space:nowrap;padding-top:3px;}}
.notice p{{color:var(--charcoal-soft);}}
.notice b{{color:var(--ink);}}

.gallery-grid{{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:170px;gap:10px;}}
.gallery-grid .g-large{{grid-column:span 2;grid-row:span 2;background:url("assets/school-hero.jpg") center 25%/cover;}}
.gallery-tile{{position:relative;overflow:hidden;display:flex;align-items:flex-end;background:var(--ink-deep);}}
.gallery-tile.pattern{{background:repeating-linear-gradient(135deg,var(--terracotta) 0 14px,var(--gold) 14px 28px,var(--charcoal-soft) 28px 42px,var(--stone) 42px 56px);}}
.gallery-tile span{{position:relative;z-index:2;color:#fff;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.06em;text-transform:uppercase;background:rgba(8,31,56,.55);padding:8px 12px;margin:10px;border-radius:14px;}}
@media(max-width:760px){{.gallery-grid{{grid-template-columns:repeat(2,1fr);}}.gallery-grid .g-large{{grid-column:span 2;grid-row:span 1;min-height:220px;}}}}

.contact{{display:grid;grid-template-columns:1fr 1fr;gap:40px;max-width:1100px;margin:0 auto;}}
.contact-box{{background:#fff;padding:38px;border:1px solid var(--stone);transition:.3s;}}
.contact-box:hover{{box-shadow:0 14px 40px rgba(11,47,79,.08);}}
.contact-box h3{{font-size:19px;margin-bottom:18px;}}
.contact-box p{{margin:14px 0;color:var(--charcoal-soft);}}
.contact-box p b{{color:var(--ink);}}
.map-frame{{margin-top:20px;border:1px solid var(--stone);overflow:hidden;height:220px;}}
.map-frame iframe{{width:100%;height:100%;border:0;filter:grayscale(.15);}}

form input,form select,form textarea{{width:100%;padding:13px 14px;margin-bottom:14px;border:1px solid var(--stone);background:var(--cloud);border-radius:2px;font-family:'Work Sans',sans-serif;font-size:14px;transition:border-color .2s;}}
form input:focus,form select:focus,form textarea:focus{{outline:none;border-color:var(--gold);}}
form textarea{{height:100px;resize:vertical;}}

footer{{background:var(--ink-deep);color:#e9e4d6;text-align:center;padding:48px 20px 30px;}}
footer h2{{color:#fff;font-size:21px;}}
footer p{{color:#b9c2cf;font-size:13px;margin-top:6px;}}
.social{{margin:20px 0;}}
.social a{{color:#e9e4d6;margin:0 10px;text-decoration:none;font-family:'IBM Plex Mono',monospace;font-size:12px;letter-spacing:.06em;text-transform:uppercase;border-bottom:1px solid transparent;transition:.2s;}}
.social a:hover{{border-bottom:1px solid var(--gold);color:var(--gold);}}
.fine{{font-size:12px;color:#7d8a97;margin-top:16px;}}

@media(max-width:900px){{
    .about,.contact{{grid-template-columns:1fr;}}
    .stats{{grid-template-columns:repeat(2,1fr);}}
    .hero{{background-attachment:scroll;}}
}}
@media(max-width:760px){{
    header{{flex-direction:column;}}
    .hero{{padding:50px 6% 0;min-height:78vh;}}
    section{{padding:60px 6%;}}
}}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible{{outline:2px solid var(--gold);outline-offset:2px;}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important;}}.reveal{{opacity:1;transform:none;}}}}
</style>
</head>
<body>

<header id="site-header">
<div class="logo">
<div class="logo-icon">BN</div>
<div><h1>{SCHOOL_NAME}</h1><p>{LOCATION} · Knowledge · Character · Excellence</p></div>
</div>
<nav>
<a href="#home">Home</a>
<a href="#about">About</a>
<a href="#academics">Academics</a>
<a href="#facilities">Facilities</a>
<a href="#hostel">Hostel</a>
<a href="#admission">Admission</a>
<a href="#student-life">Student Life</a>
<a href="#notices">Notices</a>
<a href="#gallery">Gallery</a>
<a href="#contact">Contact</a>
</nav>
</header>

<!-- 1. HOME -->
<section class="hero" id="home">
<div class="hero-inner">
<span class="eyebrow">{LOCATION}</span>
<h2>Every morning, this courtyard <em>fills with</em> a thousand futures.</h2>
<p>{SCHOOL_NAME} blends academic rigor, discipline and creativity in a campus built for students to grow — in the classroom, on the field, and beyond.</p>
<div class="btn-row">
<a href="#admission" class="btn btn-solid">Apply for Admission</a>
<a href="#contact" class="btn btn-outline">Contact Us</a>
</div>
<div class="quick-links">
<a href="#admission">Admission</a>
<a href="#notices">Notice Board</a>
<a href="#academics">Results &amp; Academics</a>
<a href="#contact">Contact</a>
</div>
</div>
</section>
<div class="paver-strip animated"></div>

<!-- 2. ABOUT US -->
<section id="about">
<div class="section-head reveal">
<span class="eyebrow">About us</span>
<h2>A campus built for the whole student</h2>
</div>
<div class="about reveal">
<div class="about-frame">
<img src="assets/school-hero.jpg" alt="Students gathered on the school courtyard in Chandrapur">
</div>
<div class="about-text">
<p><b>Our history —</b> {SCHOOL_NAME} has grown, year on year, into one of the trusted schools serving Chandrapur and the surrounding community.</p>
<p><b>Vision —</b> To be a school where every child discovers what they're capable of.</p>
<p><b>Mission —</b> To deliver quality, values-based education in a safe and inspiring environment, from Nursery through Grade 12.</p>
</div>
</div>
<div class="principal reveal">
<blockquote>Every child carries a unique talent — our work is simply to help it find its shape. Our doors are open to every family in Chandrapur who shares that belief.</blockquote>
<cite>Principal's Message · {SCHOOL_NAME}</cite>
</div>
</section>

<!-- STATS / ACHIEVEMENTS -->
<div class="stats reveal">
{stat_blocks(ACHIEVEMENTS)}
</div>

<!-- 3. ACADEMICS -->
<section id="academics" class="bg-alt">
<div class="section-head center reveal">
<span class="eyebrow">Academics</span>
<h2>Nursery Through Grade 12</h2>
</div>
<div class="reveal" style="max-width:820px;margin:0 auto;">
<p style="color:var(--charcoal-soft);text-align:center;margin-bottom:6px;">Grade levels offered</p>
<div class="chip-row" style="justify-content:center;">
{chip_list(GRADE_LEVELS)}
</div>
<p style="color:var(--charcoal-soft);text-align:center;margin:30px 0 6px;">Core subjects</p>
<div style="text-align:center;">
{subject_pills(SUBJECTS)}
</div>
<p style="color:var(--charcoal-soft);text-align:center;margin:30px 0 6px;">Grade 11–12 streams</p>
<div class="chip-row" style="justify-content:center;">
{chip_list(PLUS_TWO_STREAMS)}
</div>
</div>
<div class="cards reveal" style="margin-top:44px;">
{method_cards(TEACHING_METHOD)}
</div>
<p style="text-align:center;color:var(--charcoal-soft);max-width:640px;margin:30px auto 0;">
<b>Examination system —</b> Students are assessed through regular unit tests, terminal examinations and a final annual examination, alongside continuous classroom evaluation.
</p>
</section>

<!-- 4. FACILITIES -->
<section id="facilities">
<div class="section-head center reveal">
<span class="eyebrow">On campus</span>
<h2>Our Facilities</h2>
</div>
<div class="cards reveal">
{facility_cards(FACILITIES)}
</div>
</section>

<!-- 5. HOSTEL -->
<section id="hostel" class="bg-white">
<div class="about reveal">
<div class="about-frame">
<img src="assets/school-hero.jpg" alt="School building housing hostel students in Chandrapur">
</div>
<div class="about-text">
<span class="eyebrow">Boarding life</span>
<h2>A home away from home</h2>
<p>Separate, supervised accommodation for boarding students, with a dining hall, dedicated study room and warden supervision — a safe environment for students living away from their families.</p>
<a href="#contact" class="btn btn-solid" style="border-color:var(--gold);">Hostel Admission Enquiry</a>
</div>
</div>
<div class="cards reveal" style="margin-top:44px;">
{facility_cards(HOSTEL_FEATURES)}
</div>
</section>

<!-- 6. ADMISSION -->
<section id="admission" class="bg-alt">
<div class="section-head center reveal">
<span class="eyebrow">Join us</span>
<h2>Admission Process</h2>
</div>
<div class="timeline reveal">
{admission_timeline(ADMISSION_STEPS)}
</div>

<div class="reveal" style="max-width:640px;margin:50px auto 0;">
<h3 style="text-align:center;margin-bottom:16px;">Required Documents</h3>
<ul class="doc-list">
{document_list(ADMISSION_DOCUMENTS)}
</ul>
<div class="fee-note">Fee structure varies by grade and hostel requirements — please contact the school office for the current fee schedule.</div>
</div>

<div class="reveal" style="max-width:640px;margin:56px auto 0;background:#fff;border:1px solid var(--stone);padding:34px;">
<h3 style="margin-bottom:18px;">Online Admission Enquiry Form</h3>
<form onsubmit="sendMessage(event)">
<input type="text" placeholder="Student's Full Name" required>
<select required>
<option value="" disabled selected>Grade Applying For</option>
{''.join(f'<option>{g}</option>' for g in GRADE_LEVELS)}
</select>
<input type="text" placeholder="Parent / Guardian Name" required>
<input type="tel" placeholder="Phone Number" required>
<input type="email" placeholder="Email Address" required>
<textarea placeholder="Any additional notes"></textarea>
<button class="btn btn-solid" style="border-color:var(--gold);color:var(--ink-deep);" type="submit">Submit Enquiry</button>
</form>
</div>
</section>

<!-- 7. STUDENT LIFE -->
<section id="student-life">
<div class="section-head center reveal">
<span class="eyebrow">Beyond the classroom</span>
<h2>Student Life</h2>
</div>
<div class="cards reveal">
{facility_cards(STUDENT_LIFE)}
</div>
</section>

<!-- 8. NOTICE BOARD -->
<section id="notices" class="bg-alt">
<div class="section-head center reveal">
<span class="eyebrow">Stay informed</span>
<h2>Notice Board</h2>
</div>
<div class="notice-list reveal">
{notice_rows(NOTICES)}
</div>
</section>

<!-- 9. GALLERY -->
<section id="gallery">
<div class="section-head center reveal">
<span class="eyebrow">A look inside</span>
<h2>Gallery</h2>
</div>
<div class="gallery-grid reveal">
<div class="g-large"></div>
<div class="gallery-tile pattern"><span>Sports Day — photos coming soon</span></div>
<div class="gallery-tile pattern"><span>Hostel — photos coming soon</span></div>
<div class="gallery-tile pattern"><span>Science Lab — photos coming soon</span></div>
<div class="gallery-tile pattern"><span>Cultural Events — photos coming soon</span></div>
</div>
</section>
<div class="paver-strip"></div>

<!-- 10. CONTACT -->
<section id="contact">
<div class="section-head center reveal">
<span class="eyebrow">Reach out</span>
<h2>Contact Us</h2>
</div>
<div class="contact reveal">
<div class="contact-box">
<h3>Get In Touch</h3>
<p>📍 <b>Address:</b> {SCHOOL_NAME}, {LOCATION}</p>
<p>📞 <b>Phone:</b> +977-XXXXXXXXXX</p>
<p>✉️ <b>Email:</b> info@balniketanschool.edu.np</p>
<p>🕘 <b>Office Hours:</b> Sunday – Friday, 9:00 AM – 4:00 PM</p>
<div class="map-frame">
<iframe src="https://www.google.com/maps?q=Chandrapur,+Nepal&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map location of Chandrapur, Nepal"></iframe>
</div>
</div>
<div class="contact-box">
<h3>Send Us a Message</h3>
<form onsubmit="sendMessage(event)">
<input type="text" placeholder="Your Name" required>
<input type="email" placeholder="Your Email" required>
<input type="text" placeholder="Subject" required>
<textarea placeholder="Your Message" required></textarea>
<button class="btn btn-solid" style="border-color:var(--gold);color:var(--ink-deep);" type="submit">Send Message</button>
</form>
</div>
</div>
</section>

<footer>
<h2>{SCHOOL_NAME}</h2>
<p>{LOCATION} · Knowledge · Character · Excellence</p>
<div class="social">
<a href="#">Facebook</a>
<a href="#">YouTube</a>
<a href="#">Instagram</a>
</div>
<p class="fine">© 2026 {SCHOOL_NAME}. All Rights Reserved.</p>
</footer>

<script>
function sendMessage(event){{
    event.preventDefault();
    alert("Thank you! Your submission has been received.");
}}
const header = document.getElementById('site-header');
window.addEventListener('scroll', () => {{
    header.classList.toggle('scrolled', window.scrollY > 40);
}}, {{passive:true}});
const revealEls = document.querySelectorAll('.reveal');
const io = new IntersectionObserver((entries) => {{
    entries.forEach(entry => {{
        if(entry.isIntersecting){{
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
        }}
    }});
}}, {{threshold:0.12, rootMargin:'0px 0px -60px 0px'}});
revealEls.forEach(el => io.observe(el));
</script>
</body>
</html>
"""

with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"Built {OUT_DIR}/index.html ({len(HTML)} bytes)")
