import sys, pathlib
root = pathlib.Path(sys.argv[1])
CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffe3dc,#1c1512);--ink:light-dark(#1a1817,#f5ece8);--mut:light-dark(#5d4f4b,#c2b1ab);--line:light-dark(#e9c6bc,#3a2c27);--teal:light-dark(#0d7680,#4fb6c0);--claret:light-dark(#990f3d,#ef6b92)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 "Libre Franklin",system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
a{color:var(--teal);font-weight:600}
:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
.wrap{max-width:1240px;margin:0 auto}
.band{padding-block:clamp(24px,3.5vw,48px);padding-left:max(5vw,16px);padding-right:max(5vw,16px)}
.mast{border-bottom:3px solid var(--ink);padding-top:22px;padding-bottom:6px}
.logo{font-weight:800;font-size:clamp(34px,5vw,52px);line-height:1;letter-spacing:-.03em;margin:0;text-decoration:none;color:var(--ink);display:inline-block}
.logo span{color:var(--claret)}
.site{display:flex;flex-wrap:wrap;gap:4px 22px;padding-top:10px}
.site a{font-size:15px;text-decoration:none;padding:8px 0;color:var(--mut)}
.site a:hover,.site a[aria-current]{color:var(--ink);text-decoration:underline}
article{max-width:68ch}
h1{font-size:clamp(32px,4vw,46px);line-height:1.05;letter-spacing:-.02em;font-weight:800;margin:0 0 16px;text-wrap:balance}
h2{font-size:24px;line-height:1.15;margin:32px 0 8px;font-weight:800}
.lede{font-size:19px;color:var(--mut)}
.list{list-style:none;padding:0;margin:16px 0 0;border-top:1px solid var(--ink)}
.list li{border-bottom:1px solid var(--line);padding:14px 0}
.list a{font-size:19px;color:var(--ink)}
.list span{display:block;color:var(--mut);font-size:15px}
footer{border-top:3px solid var(--ink);font-size:14px;color:var(--mut)}
footer nav{display:flex;flex-wrap:wrap;gap:6px 20px;margin-bottom:12px}
footer nav a{color:var(--ink)}"""
NAV = [("index.html", "Today"), ("archive.html", "Archive"), ("about.html", "About"), ("contact.html", "Contact"), ("privacy.html", "Privacy")]
def page(fname, title, desc, body):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{l}</a>' for h,l in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Worldpulse</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23990f3d'/%3E%3Ctext x='16' y='23' font-size='20' font-family='Arial' font-weight='700' fill='%23ffe3dc' text-anchor='middle'%3EW%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;800&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<header class="band mast">
  <div class="wrap"><a class="logo" href="index.html">World<span>pulse</span></a></div>
  <nav class="wrap site" aria-label="Site">{nav}</nav>
</header>
<main class="band"><div class="wrap">
{body}
</div></main>
<footer class="band"><div class="wrap">
<nav aria-label="Footer">{nav.replace(' aria-current="page"','')}</nav>
<p><b style="color:var(--ink)">Worldpulse</b> is a daily snapshot of what people around the world are reading, watching and searching.</p>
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
