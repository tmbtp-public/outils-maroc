# -*- coding: utf-8 -*-
"""Génère le site statique depuis content.py + data/prix.json.

Usage: python3 build.py   (puis: git add -A && git commit && git push)
Pour rafraîchir les prix : modifier data/prix.json, changer la date, relancer.
"""
import json, os, re, datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE = None
PAGES = None

CAT_LABEL = {
    "filaire": "Perceuse filaire",
    "sansfil": "Sans fil",
    "atelier": "Atelier",
    "accessoire": "Accessoire",
}
CAT_ORDER = ["filaire", "sansfil", "atelier", "accessoire"]


def load():
    global SITE, PAGES
    import importlib, content
    importlib.reload(content)
    SITE, PAGES = content.SITE, content.PAGES
    with open(os.path.join(BASE_DIR, "data", "prix.json"), encoding="utf-8") as f:
        return json.load(f)


def mad(v):
    if isinstance(v, float) and v != int(v):
        s = f"{v:,.2f}"
    else:
        s = f"{int(v):,}"
    return s.replace(",", "\u202f").replace(".", ",") + " DH"


def table_categories(data):
    rows = []
    for cat in CAT_ORDER:
        items = [m for m in data["items"] if m["categorie"] == cat]
        if not items:
            continue
        prices = sorted(m["prix"] for m in items)
        who = {
            "filaire": "Percer le béton et la brique à la maison",
            "sansfil": "Visser et percer le bois, le métal, les petits travaux",
            "atelier": "Perçage répété, gros diamètres, précision",
            "accessoire": "Forets et consommables",
        }[cat]
        rows.append(
            f'<tr><td><strong>{CAT_LABEL[cat]}</strong></td>'
            f'<td class="num">{mad(prices[0])}</td>'
            f'<td class="num">{mad(prices[-1])}</td>'
            f'<td>{who}</td></tr>'
        )
    return (
        '<table><caption>Prix relevés au Maroc le %s. Le détail, enseigne par enseigne, '
        'est sur la page <a href="/guides/prix-perceuses-maroc.html">relevé de prix</a>.</caption>'
        '<thead><tr><th>Famille</th><th class="num">À partir de</th><th class="num">Jusqu\'à</th>'
        '<th>Pour quoi faire</th></tr></thead><tbody>%s</tbody></table>'
    ) % (data["releve"], "".join(rows))


def table_prix(data):
    out = []
    for cat in CAT_ORDER:
        items = sorted([m for m in data["items"] if m["categorie"] == cat], key=lambda x: x["prix"])
        if not items:
            continue
        out.append(f'<tr class="group"><th colspan="4">{CAT_LABEL[cat]}</th></tr>')
        for m in items:
            promo = ""
            if m.get("prix_barre"):
                promo = f' <span class="old">{mad(m["prix_barre"])}</span>'
            out.append(
                f'<tr><td>{m["modele"]}</td><td class="num">{mad(m["prix"])}{promo}</td>'
                f'<td>{m["enseigne"]}</td><td class="num">{m["releve"]}</td></tr>'
            )
    return (
        '<p class="releve-line"><strong>Prix relevés le %s.</strong> Ils changent : '
        'vérifiez la fiche du revendeur avant de commander, un prix plus vieux que quelques '
        'jours ne vaut plus rien.</p>'
        '<table><caption>%s</caption><thead><tr><th>Modèle</th><th class="num">Prix</th>'
        '<th>Enseigne</th><th class="num">Relevé le</th></tr></thead><tbody>%s</tbody></table>'
    ) % (data["releve"], data["note"], "".join(out))


HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{base}{path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{sitename}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{base}{path}">
<meta property="og:locale" content="fr_MA">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%2314476b'/%3E%3Ctext x='16' y='23' font-size='17' text-anchor='middle' fill='%23f7f5f0' font-family='Georgia'%3EO%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="/">Outils<span>Maroc</span></a>
  <nav class="site">
    <a href="/guides/quelle-perceuse-acheter-maroc.html">Choisir</a>
    <a href="/guides/prix-perceuses-maroc.html">Prix</a>
    <a href="/guides/perceuse-a-percussion-ou-visseuse.html">Percussion ou visseuse</a>
    <a href="/guides/percer-mur-beton-chevilles.html">Percer un mur</a>
    <a href="/guides/accessoires-perceuse-indispensables.html">Accessoires</a>
  </nav>
</div></header>
<main><div class="wrap">
"""

FOOT = """</div></main>
<footer class="site"><div class="wrap">
  <p><strong>{sitename}</strong> — {tagline}. Édition indépendante, Maroc.</p>
  <p>Les prix publiés sont relevés à la date indiquée sur des pages publiques de revendeurs marocains et peuvent avoir changé depuis. Ce site ne vend rien : il publie des guides et des relevés de prix.</p>
  <p>Certains liens vers AliExpress sont affiliés : si vous achetez après avoir cliqué, AliExpress nous verse une commission, sans que le prix que vous payez change. Les prix des revendeurs marocains sont relevés sans contrepartie.</p>
  <p><a href="/a-propos.html">À propos</a> · <a href="/contact.html">Contact</a> · <a href="/confidentialite.html">Confidentialité et cookies</a></p>
  <p>Contact : <a href="mailto:{email}">{email}</a> · Dernière mise à jour : {today}</p>
</div></footer>
</body></html>
"""


NEXT_STEPS = {
    "guides/quelle-perceuse-acheter-maroc.html": [
        ("/guides/prix-perceuses-maroc.html", "le relevé de prix des perceuses au Maroc"),
        ("/guides/perceuse-a-percussion-ou-visseuse.html", "perceuse à percussion ou visseuse"),
    ],
    "guides/prix-perceuses-maroc.html": [
        ("/guides/quelle-perceuse-acheter-maroc.html", "le guide de choix par usage"),
        ("/guides/accessoires-perceuse-indispensables.html", "les forets et chevilles à prévoir"),
    ],
    "guides/perceuse-a-percussion-ou-visseuse.html": [
        ("/guides/percer-mur-beton-chevilles.html", "percer un mur en béton sans le massacrer"),
        ("/guides/prix-perceuses-maroc.html", "les prix relevés au Maroc"),
    ],
    "guides/percer-mur-beton-chevilles.html": [
        ("/guides/accessoires-perceuse-indispensables.html", "les accessoires indispensables"),
        ("/guides/quelle-perceuse-acheter-maroc.html", "le guide de choix"),
    ],
    "guides/accessoires-perceuse-indispensables.html": [
        ("/guides/percer-mur-beton-chevilles.html", "la méthode et les chevilles"),
        ("/guides/quelle-perceuse-acheter-maroc.html", "le guide de choix"),
    ],
}


def next_steps(path):
    items = NEXT_STEPS.get(path.lstrip("/"))
    if not items:
        return ""
    rows = "".join('<p><a href="%s">%s</a></p>' % (href, label) for href, label in items)
    return '<hr><div class="note"><strong>\u00c0 lire ensuite</strong>' + rows + '</div>'



def aff_block():
    return ('<aside class="aff"><h2>Le même genre de produit sur AliExpress</h2><p>AliExpress vend aussi des perforateurs et perceuses, souvent moins cher à l\'achat. Deux choses changent : le prix est affiché en dollars, et depuis le 1<sup>er</sup> juillet 2022 tout achat en ligne est taxé à l\'importation au Maroc, TVA de 20 % comprise, quelle que soit la valeur du colis (voir la <a href="https://aliexpress.tmbtpstudio.com/douane-aliexpress-maroc.html">page douane</a>). Comptez deux à quatre semaines de livraison.</p><p><a class="cta" href="https://rzekl.com/g/1e8d114494a0ebaf6e2316525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2Fw%2Fwholesale-rotary-hammer.html&subid=outils" rel="sponsored nofollow noopener" target="_blank">Voir les perforateurs sur AliExpress</a></p><p class="small">Lien affilié : si vous achetez après avoir cliqué, AliExpress nous verse une commission. Le prix que vous payez ne change pas, et aucun revendeur marocain ne paie pour figurer dans nos relevés.</p></aside>')

def render(page, data, today):
    body = page["body"]
    body = body.replace("{prix_categories}", table_categories(data) + aff_block())
    body = body.replace("{prix_table}", table_prix(data) + aff_block())
    body = body.replace("{releve}", data["releve"])
    is_article = page["path"].startswith("/guides/")
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article" if is_article else ("WebPage" if page["path"] != "/" else "WebSite"),
        "headline": page["h1"],
        "description": page["description"],
        "datePublished": "2026-12-22",
        "dateModified": datetime.date.today().isoformat(),
        "inLanguage": "fr-MA",
        "author": {"@type": "Organization", "name": SITE["name"]},
        "publisher": {"@type": "Organization", "name": SITE["name"]},
        "mainEntityOfPage": SITE["base"] + page["path"],
    }, ensure_ascii=False)
    head = HEAD.format(title=page["title"], description=page["description"],
                       base=SITE["base"], path=page["path"], sitename=SITE["name"],
                       jsonld=jsonld)
    if page.get("meta", True):
        meta = (f'<p class="kicker">{page["kicker"]}</p>\n<h1>{page["h1"]}</h1>\n'
                f'<p class="meta">Publié le {page["date"]} · Lecture {page["read"]} · '
                f'Prix en dirhams (MAD)</p>')
    else:
        meta = f'<p class="kicker">{page["kicker"]}</p>\n<h1>{page["h1"]}</h1>\n'
    foot = FOOT.format(sitename=SITE["name"], tagline=SITE["tagline"],
                       email=SITE["email"], today=today)
    return head + meta + body + next_steps(page["path"]) + foot


def write(rel, text):
    path = os.path.join(BASE_DIR, rel)
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def main():
    data = load()
    today = datetime.date.today().strftime("%d/%m/%Y")
    total = 0
    urls = []
    for page in PAGES:
        html = render(page, data, today)
        rel = page["path"].lstrip("/") or "index.html"
        total += write(rel, html)
        urls.append((SITE["base"] + page["path"], datetime.date.today().isoformat()))
    write("404.html", HEAD.format(title="Page introuvable — Outils Maroc",
          description="Cette page n'existe pas.", base=SITE["base"], path="/404.html",
          sitename=SITE["name"], jsonld="{}") +
          '<p class="kicker">Erreur 404</p><h1>Cette page n\'existe pas</h1>'
          '<p>Le lien est peut-être ancien. Revenez à <a href="/">l\'accueil</a> ou consultez '
          'le <a href="/guides/prix-perceuses-maroc.html">relevé de prix</a>.</p>' +
          FOOT.format(sitename=SITE["name"], tagline=SITE["tagline"], email=SITE["email"], today=today))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, d in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><changefreq>weekly</changefreq>"
                  f"<priority>{'1.0' if u.endswith('/') else '0.8'}</priority></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE["base"])
    write("CNAME", SITE["domain"] + "\n")
    print(f"OK {len(PAGES)} pages, {total} octets de HTML, prix au {data['releve']}")


if __name__ == "__main__":
    main()
