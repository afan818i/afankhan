import sys, pathlib
root = pathlib.Path(sys.argv[1])
CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1114);--ink:light-dark(#121417,#eef0f3);--mut:light-dark(#5b6068,#a5abb4);--line:light-dark(#e2e4e8,#262a30);--soft:light-dark(#f4f5f7,#171a1f);--acc:light-dark(#c8102e,#ff5468);--navy:#0e1a2b;--onnavy:#e9eef5;--navmut:#9fb0c6}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
a{color:var(--acc);font-weight:600}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.wrap{max-width:1240px;margin:0 auto;padding-left:max(4vw,16px);padding-right:max(4vw,16px)}
.util{border-bottom:1px solid var(--line);font-size:13px;color:var(--mut)}
.util .wrap{padding-block:8px}
.mast .wrap{display:flex;align-items:center;gap:12px;padding-block:22px 18px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink)}
.word{font-family:"Source Serif 4",Georgia,serif;font-weight:700;font-size:clamp(32px,4.6vw,48px);letter-spacing:-.02em;line-height:1}
.secnav{border-block:1px solid var(--ink)}
.links{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none}
.links a{flex:none;font-size:15px;font-weight:600;padding:14px 10px;border-bottom:3px solid transparent;white-space:nowrap;color:var(--ink);text-decoration:none}
.links a:hover{border-bottom-color:var(--acc)}
.links a[aria-current]{border-bottom-color:var(--ink)}
main .wrap{padding-block:44px 56px}
article{max-width:70ch}
h1{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(34px,4.4vw,48px);line-height:1.08;letter-spacing:-.015em;font-weight:700;margin:0 0 16px;text-wrap:balance}
h2{font-family:"Source Serif 4",Georgia,serif;font-size:25px;line-height:1.2;margin:36px 0 8px;font-weight:700}
.lede{font-size:20px;color:var(--mut);line-height:1.5}
.list{list-style:none;padding:0;margin:20px 0 0;border-top:3px solid var(--ink)}
.list li{border-bottom:1px solid var(--line);padding:16px 0;display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr);gap:4px 24px}
.list a{font-size:17px;color:var(--ink);text-decoration:none}
.list a:hover{text-decoration:underline}
.list span{font-family:"Source Serif 4",Georgia,serif;font-size:19px;font-weight:700;line-height:1.3}
footer{background:var(--navy);color:var(--navmut);font-size:14px}
footer .wrap{padding-block:36px 28px}
footer .word{color:#fff;font-size:28px}
footer nav{display:flex;flex-wrap:wrap;gap:6px 22px;margin:14px 0}
footer nav a{color:var(--onnavy);font-weight:500;text-decoration:none}
footer nav a:hover{text-decoration:underline}
footer p{margin:0;max-width:62ch}
@media(max-width:600px){.list li{grid-template-columns:minmax(0,1fr)}}"""
NAV = [("index.html", "Today’s edition"), ("index.html#world", "World"), ("index.html#biz", "Business"), ("index.html#tech", "Tech & AI"), ("index.html#sci", "Science & space"), ("index.html#sport", "Sports"), ("index.html#ent", "Culture"), ("index.html#game", "Gaming"), ("archive.html", "Archive")]
FNAV = [("index.html", "Today’s edition"), ("archive.html", "Archive"), ("about.html", "About"), ("contact.html", "Contact"), ("privacy.html", "Privacy policy")]
def page(fname, title, desc, body):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{l}</a>' for h,l in NAV)
    fnav = "".join(f'<a href="{h}">{l}</a>' for h,l in FNAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Worldpulse</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230e1a2b'/%3E%3Cpath d='M4 17h6l3-7 5 13 3-6h7' fill='none' stroke='%23e2263d' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<div class="util"><div class="wrap">A new edition every morning, 06:45 Pakistan time</div></div>
<header class="mast"><div class="wrap"><a class="brand" href="index.html" aria-label="Worldpulse home"><svg width="40" height="40" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="21" fill="#0e1a2b"/><ellipse cx="22" cy="22" rx="9" ry="21" fill="none" stroke="#3b5577" stroke-width="1.5"/><path d="M1 22h42" stroke="#3b5577" stroke-width="1.5"/><path d="M5 23h8l4-9 6 16 4-8h12" fill="none" stroke="#ff4d63" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="word">Worldpulse</span></a></div></header>
<nav class="secnav" aria-label="Sections"><div class="wrap links">{nav}</div></nav>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<span class="word">Worldpulse</span>
<nav aria-label="Footer">{fnav}</nav>
<p>A daily front page of what people around the world are reading, watching and searching. Briefs are researched and drafted with the help of Claude, an AI made by Anthropic.</p>
</div></footer>
</body>
</html>
"""
    (root/fname).write_text(html)

page("about.html", "About", "What Worldpulse is, how each daily edition is made, and how we handle sources and corrections.", """<article>
<h1>About Worldpulse</h1>
<p class="lede">Worldpulse is a free daily front page of what the world is talking about: the news, launches, matches, films and online moments that people everywhere are reading, watching and searching.</p>
<h2>What you get each morning</h2>
<p>A new edition goes live every morning, Pakistan time. Each one has a lead story, around two dozen short briefs across world news, business, technology and AI, science and space, sports, film and culture, and gaming, plus the numbers of the day and the dates coming up next.</p>
<h2>How each edition is made</h2>
<p>Briefs are researched across published reporting and drafted with the help of Claude, an AI assistant made by Anthropic. Every brief is written in our own words, kept short, and linked to the original source so you can read the full reporting there. We only include items we can match to a dated, published report.</p>
<h2>Our standards</h2>
<p>We aim to be accurate, brief and fair. We report what happened and who said it, without taking sides on political questions. Estimates and forecasts are labelled as such. When a story is still developing, the brief says so.</p>
<h2>Corrections</h2>
<p>If you spot a mistake, please tell us through the <a href="contact.html">contact page</a>. Corrections are made in the next edition and noted on the brief.</p>
<h2>Past editions</h2>
<p>Every edition is kept in the <a href="archive.html">archive</a>, so you can look back at what was trending on any day.</p>
</article>""")

page("contact.html", "Contact", "How to reach Worldpulse with corrections, story tips or questions.", """<article>
<h1>Contact</h1>
<p class="lede">Corrections, story tips, questions and feedback are all welcome.</p>
<h2>Write to us</h2>
<p>Open a message on our public feedback board: <a href="https://github.com/afan818i/afankhan/issues">github.com/afan818i/afankhan/issues</a>. A free GitHub account is needed to post.</p>
<p>We read every message and usually reply within two working days.</p>
<h2>Corrections</h2>
<p>Please include the date of the edition and the headline of the brief, and a link to a source that shows the correct information if you have one.</p>
<h2>Story tips</h2>
<p>If something is trending where you live and we have missed it, tell us what it is and where people are talking about it.</p>
</article>""")

page("privacy.html", "Privacy policy", "How Worldpulse handles visitor data, cookies and advertising.", """<article>
<h1>Privacy policy</h1>
<p class="lede">Last updated 27 November 2026.</p>
<p>This policy explains what information is collected when you visit Worldpulse and how it is used.</p>
<h2>Information we collect</h2>
<p>Worldpulse has no accounts, sign-ups or forms, so we do not ask you for personal information. If you contact us, we receive the details you choose to share and use them only to reply to you.</p>
<p>Like most websites, our hosting provider (GitHub Pages) may record technical data such as your IP address and browser type in server logs, for security and to keep the site running. Fonts are loaded from Google Fonts, which receives your IP address when the page loads.</p>
<h2>Cookies and advertising</h2>
<p>Worldpulse may show ads served by Google. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google’s use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and other sites on the internet.</p>
<p>You can opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads">Google Ads Settings</a>, or opt out of some third-party vendors’ use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/">aboutads.info</a>. To learn more, see <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from sites that use its services</a>.</p>
<p>Where the law requires it, for example for visitors in the European Economic Area and the United Kingdom, you will be asked for consent before personalised ads or advertising cookies are used.</p>
<h2>Links to other websites</h2>
<p>Every brief links to its original source. Those websites have their own privacy policies, and we are not responsible for how they handle your information.</p>
<h2>Children</h2>
<p>Worldpulse is a general news site and is not directed at children under 13. We do not knowingly collect information from children.</p>
<h2>Changes to this policy</h2>
<p>If we change this policy, we will update the date at the top of this page.</p>
<h2>Contact</h2>
<p>Questions about this policy can be sent through our <a href="contact.html">contact page</a>.</p>
</article>""")

import re, datetime, html as H
items=""
for f in sorted((root/"editions").glob("*.html"), reverse=True):
    t=f.read_text()
    m=re.search(r"<h1>(.*?)</h1>", t, re.S)
    lead=H.unescape(re.sub("<[^>]+>","",m.group(1))).strip() if m else ""
    try: label=datetime.date.fromisoformat(f.stem).strftime("%A %-d %B %Y")
    except ValueError: label=f.stem
    items+=f'<li><a href="editions/{f.name}">{H.escape(label)}</a><span>{H.escape(lead)}</span></li>'
page("archive.html", "Archive", "Every past Worldpulse edition, newest first.", f"""<article>
<h1>Archive</h1>
<p class="lede">Every past edition of Worldpulse, newest first.</p>
<ul class="list">{items}</ul>
</article>""")

BASE = "https://afan818i.github.io/afankhan/"
urls = ["", "archive.html", "about.html", "contact.html", "privacy.html"] + [f"editions/{f.name}" for f in sorted((root/"editions").glob("*.html"), reverse=True)]
today = datetime.date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{u}</loc>{'<lastmod>'+today+'</lastmod>' if u in ('', 'archive.html') else ''}</url>\n" for u in urls) + "</urlset>\n"
(root/"sitemap.xml").write_text(sm)
(root/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
