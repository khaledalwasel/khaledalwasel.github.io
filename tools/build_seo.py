"""يحدّث وسوم SEO والمحتوى المقروء لمحركات البحث و sitemap.xml و robots.txt و llms.txt (يُشغَّل بعد أي إضافة)."""
import json, re, html, datetime
U = "https://khaledalwasel.github.io/"
s = open("index.html", encoding="utf-8").read()
def arr(name, end):
    a = s.index(f"const {name} = ["); b = s.index(end, a)
    return [json.loads(l.strip().rstrip(",")) for l in s[a:b].split("\n") if l.strip().startswith("{")]
B, Q, T = arr("BOOKS", "\n];"), arr("QUOTES", "];"), arr("THOUGHTS", "];")
esc = lambda t: html.escape(re.sub(r"\s+", " ", t or "").strip())
cut = lambda t, n: (t[:n].rsplit(" ", 1)[0] + "…") if len(t) > n else t
DESC = f"مدونة الأستاذ خالد الواصل (أبو عبدالرحمن)، معلم لغة عربية ومشرف نادي القرّاء: {len(B)} كتابًا قرأها وعلّق عليها، و{len(Q)} اقتباسًا منتقى، و{len(T)} خاطرة."
head = f'''<!--SEO-->
<meta name="description" content="{esc(DESC)}">
<meta name="author" content="خالد الواصل">
<link rel="canonical" href="{U}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_SA">
<meta property="og:site_name" content="مدونة خالد الواصل">
<meta property="og:title" content="خالد الواصل — كتب واقتباسات وخواطر">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@KhaledAlwasel">
<meta name="twitter:image" content="{U}assets/og.jpg">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"Person","@id":U+"#person","name":"خالد بن عبدالرحمن بن سليمان الواصل","alternateName":["خالد الواصل","أبو عبدالرحمن"],"jobTitle":"معلم لغة عربية","description":"معلم لغة عربية، مشرف نادي القرّاء في مدينته، محب للقراءة","nationality":"SA","url":U,"sameAs":["https://x.com/khaledalwasel"]},
 {"@type":"Blog","@id":U+"#blog","name":"مدونة خالد الواصل","url":U,"inLanguage":"ar","description":DESC,"author":{"@id":U+"#person"},"image":U+"assets/og.jpg","dateCreated":"2026-12-10"}]}, ensure_ascii=False)}</script>
<!--/SEO-->'''
s = re.sub(r'<meta name="robots" content="noindex">\n?', "", s)
s = re.sub(r"<!--SEO-->.*?<!--/SEO-->\n?", "", s, flags=re.S)
s = s.replace("<title>", head + "\n<title>", 1)
def bl(o): return f'<li><b>{esc(o.get("title"))}</b>{" — " + esc(o["author"]) if o.get("author") else ""}: {esc(cut(o["text"], 220))}</li>'
def ql(o): return f'<li>«{esc(cut(o["text"], 220))}»{" — " + esc(o["book"]) if o.get("book") else ""}</li>'
def tl(o): return f'<li>{esc(cut(o["text"], 220))}</li>'
ns = ('<!--SEO-LIST--><noscript><section><h2>كتب</h2><ul>' + "".join(map(bl, B)) + '</ul><h2>اقتباسات</h2><ul>' + "".join(map(ql, Q))
      + '</ul><h2>خواطر</h2><ul>' + "".join(map(tl, T)) + '</ul></section></noscript><!--/SEO-LIST-->')
s = re.sub(r"<!--SEO-LIST-->.*?<!--/SEO-LIST-->", "", s, flags=re.S)
s = s.replace("</main>", ns + "\n</main>", 1)
open("index.html", "w", encoding="utf-8").write(s)
today = datetime.date.today().isoformat()
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>{U}</loc><lastmod>{today}</lastmod></url>\n</urlset>\n')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {U}sitemap.xml\n")
open("llms.txt", "w", encoding="utf-8").write(f"# مدونة خالد الواصل\n\n> {DESC}\n\n- الرابط: {U}\n- حساب X: https://x.com/khaledalwasel\n- الأقسام: كتب ({len(B)})، اقتباسات ({len(Q)})، خواطر ({len(T)})\n")
print("OK", len(B), len(Q), len(T))
