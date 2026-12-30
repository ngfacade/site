import os,re,shutil
P=lambda n: open(f"parts/{n}").read()
HEAD='''<link rel="preload" href="fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:'Poppins';font-style:normal;font-weight:400;font-display:swap;src:url(fonts/poppins-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:500;font-display:swap;src:url(fonts/poppins-latin-500-normal.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:600;font-display:swap;src:url(fonts/poppins-latin-600-normal.woff2) format('woff2')}
@font-face{font-family:'Poppins';font-style:normal;font-weight:700;font-display:swap;src:url(fonts/poppins-latin-700-normal.woff2) format('woff2')}
</style>
'''  # police hébergée dans fonts/ ; balises canonical, og et ld+json ajoutées dans les pages publiées (30.12.2026)
def header(active,devis='#devis'):
    cur=lambda k:' aria-current="page"' if k==active else ''
    return f'''<header class="header" id="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="NG Façades, accueil"><img src="img/logo-couleur.svg" alt="NG Façades"></a>
    <nav class="nav" id="nav" aria-label="Menu principal">
      <a href="index.html"{cur("accueil")}>Accueil</a>
      <a href="services.html"{cur("services")}>Nos services</a>
      <a href="realisations.html"{cur("realisations")}>Nos réalisations</a>
      <a class="btn btn-primary" href="{devis}">Demander un devis</a>
    </nav>
    <button class="burger" id="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>
'''
footer=P("footer.html").replace('href="#top"','href="index.html"').replace('href="#histoire"','href="index.html#histoire"').replace('href="#services"','href="services.html"').replace('<a href="#">Nos réalisations</a>','<a href="realisations.html">Nos réalisations</a>')
home=P("home.html")
ids=["isolation","crepi","pierre","brique","peinture","entretien","facade-ventilee","carbonatation"]
it=iter(ids)
home=re.sub(r'<a class="card" href="#services">',lambda m:f'<a class="card" href="services.html#{next(it)}">',home)
home=home.replace('<a class="btn btn-ghost all" href="#services">','<a class="btn btn-ghost all" href="services.html">')
PAGES={
 "index":dict(title="Façades et isolation à Genève et Lausanne | NG Façades",desc="NG Façades crée, rénove et isole les façades de maisons et d'immeubles à Genève et à Lausanne : crépi, pierre, peinture, isolation par l'extérieur. Visite sur place et devis gratuits.",active="accueil",label="page d'accueil",css="",main=home+P("deroule.html")),
 "services":dict(title="Isolation, crépi et rénovation de façade | NG Façades",desc="Isolation, crépi, pierre, brique, peinture, entretien, façade ventilée et protection anti-carbonatation : les services de NG Façades à Genève et à Lausanne.",active="services",label="page Nos services",css=P("pagehead.css")+P("services-b.css"),main=P("services-b.html")+P("deroule.html")),
 "realisations":dict(title="Nos réalisations de façades à Genève | NG Façades",desc="Découvrez des chantiers de façades réalisés par NG Façades : isolation, crépi, peinture, façade ventilée et entretien.",active="realisations",label="page Nos réalisations",note="vrais chantiers",css=P("pagehead.css")+P("realisations.css"),main=P("realisations.html")),
 "mentions-legales":dict(title="Mentions légales | NG Façades",desc="Mentions légales et politique de confidentialité du site NG Façades.",active="",label="page Mentions légales et confidentialité",css=P("legal.css"),main=P("legal.html"),contact=False,note="passages surlignés à compléter"),
}
def page(k):
    p=PAGES[k]
    top=f'<title>{p["title"]}</title>\n<meta name="description" content="{p["desc"]}">\n{HEAD}<style>\n{P("style.css")}{p["css"]}</style>\n'
    body=f'''
{P("sprite.html")}
<div class="maquette">Maquette · {p["label"]} · {p.get("note","photos génériques à remplacer")}</div>

{header(p["active"], "#devis" if p.get("contact",True) else "index.html#devis")}
<main>
{p["main"]}{P("contact.html") if p.get("contact",True) else ""}</main>

{footer if p.get("contact",True) else footer.replace('href="#devis"','href="index.html#devis"')}
<a class="whatsapp" href="https://wa.me/41782302841" target="_blank" rel="noopener" aria-label="Nous écrire sur WhatsApp"><svg><use href="#i-wa"/></svg></a>

<script>
{P("script.js").replace("/*FORM*/\n",P("form-maquette.js"))}</script>
'''
    return top,body
full=lambda t,b:'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'+t+'</head>\n<body>'+b+'</body>\n</html>\n'
ART="../art"; OUT="/mnt/user-data/outputs/site-web/maquette-accueil"
os.makedirs(OUT+"/img",exist_ok=True)
for k in PAGES:
    t,b=page(k)
    open(f"{OUT}/{k}.html","w").write(full(t,b))
    if k=="index": open(f"{ART}/ngfacades-accueil.html","w").write(t+b)
    else:
        open(f"{ART}/{k}.html","w").write(full(t,b))
        if k=="services": open(f"{ART}/ngfacades-services-b.html","w").write(t+b)
used=set(re.findall(r'img/[\w\-.]+', "".join(open(f"{OUT}/{k}.html").read() for k in PAGES)))
for f in os.listdir(OUT+"/img"): os.remove(OUT+"/img/"+f)
for u in sorted(used): shutil.copy(f"{ART}/{u}", f"{OUT}/{u}")
print(sorted(used))

# ---- Version en ligne (dépôt GitHub, publiée sur ngfacades.ch depuis le 30.12.2026)
SITE="/home/claude/site"   # dossier du dépôt, à adapter
if os.path.isdir(SITE):
    if os.path.isdir(SITE+"/img"): shutil.rmtree(SITE+"/img")
    os.makedirs(SITE+"/img",exist_ok=True)
    for k in PAGES:
        t,b=page(k)
        b=re.sub(r'<div class="maquette">.*?</div>\n\n','',b)
        b=b.replace(P("form-maquette.js"),P("form-site.js"))
        b=b.replace("Maquette : l'envoi du formulaire sera branché lors de la mise en ligne.","")
        open(f"{SITE}/{k}.html","w").write(full(t,b))
    for u in sorted(used): shutil.copy(f"{ART}/{u}", f"{SITE}/{u}")
    open(SITE+"/.nojekyll","w").write("")
    open(SITE+"/CNAME","w").write("ngfacades.ch\n")
