import sys,os,re,base64,shutil,json
from html import escape as X
# python3 _build/build.py                rebuild the pages of the real site, in place
# python3 _build/build.py preview DIR    build a copy for the private preview into DIR
# Styles live in style.css and the menu and contact form code in site.js, both at the top level.
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW=sys.argv[1:2]==['preview']
OUT=os.path.abspath(sys.argv[2]) if PREVIEW else ROOT
if PREVIEW: shutil.copytree(ROOT+'/img',OUT+'/img',dirs_exist_ok=True)
SITE='https://www.dgeosci.com'
LI='https://www.linkedin.com/in/bdombroski/'
ICON='<svg viewBox="0 0 41 41" aria-hidden="true" fill="#fff"><circle cx="15" cy="14.2" r="1.75"/><path d="M13.5 17.4h3v9.3h-3zM18.4 17.4h2.9v1.3c.5-.9 1.5-1.6 2.9-1.6 2.9 0 3.5 1.9 3.5 4.4v5.2h-3v-4.6c0-1.100 0-2.500-1.550-2.500s-1.750 1.200-1.750 2.400v4.700h-3z"/></svg>'
NAV=[('Home',''),('About','about'),('Background','background'),('Basins','basins'),('Contact','contact')]
from PIL import Image
def page(path,title,active,body,desc=None,root=None,search='',extra='',index=True):
    depth=path.count('/')+1 if path else 0
    r=root if root is not None else '../'*depth
    def L(p):
        if PREVIEW: return r+(p+'/' if p else '')+'index.html'
        return r+(p+'/' if p else '') or './'
    body=re.sub(r'\{L:([^}]*)\}',lambda m:L(m[1]),body)
    def im(m):
        w,h=Image.open(f'{OUT}/img/{m[1]}').size
        return f'src="{r}img/{m[1]}" width="{w}" height="{h}"'
    body=re.sub(r'\{I:([^}]*)\}',im,body)
    li=f'<a class="in" href="{LI}" aria-label="LinkedIn">{ICON}</a>'
    nav=''.join(f'<a href="{L(p)}"'+(' aria-current="page"' if n==active else '')+f'>{n}</a>\n' for n,p in NAV)
    canon=SITE+'/'+(path+'/' if path else '')
    full=(title+' — ' if title else '')+'Dombroski Geoscience'
    h=f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<title>{X(full)}</title>
'''+(f'<meta name="claude:search" content="{X(search)}">\n' if PREVIEW else '')+f'''<meta name="viewport" content="width=device-width,initial-scale=1">
'''+(f'<meta name="description" content="{X(desc)}">\n' if desc else '')+(f'''<link rel="canonical" href="{canon}">
<meta property="og:site_name" content="Dombroski Geoscience">
<meta property="og:title" content="{X(full)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/basins-map.jpg">
''' if index and not PREVIEW else '')+('' if index else '<meta name="robots" content="noindex">\n')+f'''<link rel="icon" href="{r}img/icon-64.png" type="image/png">
<link rel="apple-touch-icon" href="{r}img/icon-180.png">
<link rel="stylesheet" href="{r}style.css">
<script>document.documentElement.className='js'</script>
</head>
<body>
<a class="skip" href="#page">Skip to Content</a>
<header class="head">
<a class="logo" href="{L('')}"><img src="{r}img/logo.png" width="380" height="153" alt="">Dombroski Geoscience</a>
<nav class="nav" aria-label="Main">
{nav}</nav>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button>
</header>
<main id="page">
{body}
</main>
<footer class="foot"><div class="wrap">
<p class="logo"><img src="{r}img/logo.png" width="380" height="153" alt="">Dombroski Geoscience</p>
<p>Oklahoma City, OK</p>
<nav aria-label="Footer">{nav}<a href="{LI}">LinkedIn</a></nav>
</div></footer>
<script src="{r}site.js"></script>
{extra}</body>
</html>
'''
    d=os.path.join(OUT,path) if path!='404.html' else OUT
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'404.html' if path=='404.html' else 'index.html'),'w').write(h)


ARR='<svg class="ar" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
def cta(p='Every project is unique and deserves its own consideration. Let’s make contact today to see how we can be of service.'):
    return f"""<section class="cta"><div class="wrap">
<h2>Let’s work together</h2>
<div><p>{p}</p><a class="btn lite" href="{{L:contact}}">Contact us {ARR}</a></div>
</div></section>"""
lv=[('Expert','Permian|Gulf Coast|Haynesville|Black Warrior'),('Substantial','Appalachian|Anadarko|Fort Worth|Palo Duro'),('Detailed','Williston|Rockies|Ardmore/Cherokee Platform|San Juan'),('Cursory','Michigan|Illinois|Forest City')]
det=[('exploration','Exploration and Regional Mapping','Exploration/Regional Mapping','exploration.jpg','Structure and well map of an oil and gas basin','With over a decade of regional and exploration related experience, we can guide your company towards a new successful project or evaluate projects you may have already identified. We utilize a holistic system approach to assess every aspect of the play in order to identify the key risks that control results. These evaluations can then be compiled into visually appealing custom maps and grids that effectively illustrate and communicate the opportunities to your shareholders.','outcrop-card.jpg','Custom maps and grids that show the key risks in a play.'),
('operations','Operations','Operations','operations.jpg','Drilling rigs at sunset','The modern operations geologist position can be as simple as monitoring wells or it could be a whole lot more. Fully integrating into every department can lead to true performance results. Whether that is target drilling speed analysis, MSE statistics for effective completion, well planning optimization for efficient reservoir drainage, or something customized for your specific needs - ask more from your operations geologist.','operations.jpg','Well monitoring, drilling speed analysis and well planning.'),
('big-data','Big Data/Statistics','Big Data/Statistics','big-data.jpg','Statistical analysis of well logs',"The future of almost any industry involves some sort of big data. We have developed an in-house method of statistically analyzing vast quantities of geologic data while preserving the geologists' interpretations. This process is transparent, customizable, and does not involve any black boxes. Furthermore, the best part is that it significantly reduces the time required compared to outdated modeling techniques.",'big-data-card.jpg','Transparent statistics on well logs, with no black boxes.'),
('innovation','Innovation','Innovation','innovation.jpg','A handful of ooids','Every problem is unique, and sometimes that requires a unique, innovative solution. Our approach is to fully understand each aspect of a given issue, integrate contributing members, and generate an exploratory, flexible path forward to overcoming the obstacle. Finally, we scrutinize our work to ensure that the generated answer is the most efficient one and make any adjustments as necessary.','innovation-card.jpg','A flexible path forward for problems without a standard answer.')]
levels='<div class="levels">'+''.join(f'<div class="lv{n+1}"><h3>{t}</h3><ul>'+''.join(f'<li>{b}</li>' for b in l.split('|'))+'</ul></div>' for n,(t,l) in enumerate(lv))+'</div>'
MAP='<img {I:basins-map.jpg} alt="Map of North American basins colored by level of experience: green for expert, blue for substantial, orange for detailed and yellow for cursory">'

page('','','Home',f"""<section class="hero">
<div class="panel"><div>
<h1>Custom geoscience solutions for modern exploration and development</h1>
<p>Independent consulting geologist specializing in well log statistics, exploration, development, and innovation.</p>
<p class="acts"><a class="btn" href="{{L:contact}}">Contact us {ARR}</a><a class="txtlink" href="{{L:background}}">See our background</a></p>
</div></div>
<img {{I:exploration.jpg}} alt="Subsurface structure map with contour lines, from high ground in brown to deep basin in blue">
</section>
<section class="wrap record">
<div class="fig"><b>$1.5B+</b><p>Sale of Novo’s northern Delaware asset to Earthstone Energy (now part of Permian Resources), from an initial &lt;$350M private equity commitment</p></div>
<div class="fig"><b>$100M+</b><p>Sale to Exxon of Galvanic Energy’s lithium-brine resource, North America’s richest</p></div>
<div class="fig"><b>15</b><p>North American basins and regions in our experience, four of them at expert level</p></div>
</section>
<section class="spec"><div class="wrap">
<div class="intro"><h2>Specialization</h2>
<div><p>With a diverse background in exploration and development at multiple companies across the oil and mining sectors, there are multiple ways we can fit in to address your geological concerns. We are focused on economics and will efficiently pursue what drives material returns. Below are some aspects on which we can assist today:</p></div></div>
<div class="cards">
"""+'\n'.join(f'<a class="card" href="{{L:home/{d[0]}}}"><img {{I:{d[6]}}} loading="lazy" alt="{"Geologists at the foot of a layered rock outcrop" if d[0]=="exploration" else d[4]}"><h3>{d[2]} {ARR}</h3><p>{d[7]}</p></a>' for d in det)+f"""
</div></div></section>
<section class="basin"><div class="wrap">
<div class="mapbox">{MAP}</div>
<div class="side"><h2>Basin experience</h2>
<ul class="key"><li class="lv1"><b>Expert</b> Permian, Gulf Coast, Haynesville, Black Warrior</li><li class="lv2"><b>Substantial</b> Appalachian, Anadarko, Fort Worth, Palo Duro</li><li class="lv3"><b>Detailed</b> Williston, Rockies, Ardmore/Cherokee Platform, San Juan</li><li class="lv4"><b>Cursory</b> Michigan, Illinois, Forest City</li></ul>
<a class="txtlink" href="{{L:basins}}">Open the basin map</a></div>
</div></section>
"""+cta('We are always interested in hearing about another great project in need of work. Contact us to see how we would be able to help you today!'),
desc='Independent consulting geologist specializing in well log statistics, exploration, development, and innovation. Experience in the oil and gas and mining sectors. Part of successful sales from Novo Oil and Gas and Galvanic Energy. Based in Oklahoma City, OK.',
search='Preview of the redesigned Dombroski Geoscience website, dgeosci.com. Home page with the track record, the main services, the basin map and links to every other page.')

page('about','About','About',"""<div class="strip top"><img {I:outcrop.jpg} alt="Geologists in safety vests at the foot of a layered rock outcrop"></div>
<section class="wrap about">
<h1>About</h1>
<div>
<p class="big">We consider geology to be more than just a service. It is a fundamental component of resource evaluation and production. Additionally, it acts as a central hub for integration across all other disciplines within any given company.</p>
<p>We are committed to acting as shareholding partners to your company, treating it as if it were our own. Honesty and transparency are deeply valued by us, even if it means compromising our own bottom line. We will never fabricate a problem in order to provide a solution.</p>
<p>Throughout the years, we have had the privilege of working with top-level companies and participating in highly successful transactions. While these high-profile projects have garnered attention, we acknowledge that smaller-scale projects often go unnoticed. However, it is in these projects where the intricacies lie.</p>
<p><a class="txtlink" href="{L:background}">See our background</a></p>
</div>
</section>
"""+cta(),search='About page of the redesigned Dombroski Geoscience website preview.')

jobs=[('novo.png','Novo Oil &amp; Gas II','nov','','<p>Consulted on acquisition, consolidation, and development in the Anadarko Basin, for the new company formed after the sale of Novo.</p>'),
('civitas.png','Civitas Resources (now part of SM Energy)','civ','','<p>Began as a consultant for Blue Ox Resources, which was later bought by Civitas. Specialized in the Permian, evaluating deals and managing a drilling program.</p>'),
('novo.png','Novo','nov','$1.5B+','<p>Directed acquisition, consolidation, and development of northern Delaware asset resulting in $1.5B+ sale to Earthstone Energy (now part of Permian Resources) from an initial &lt;$350M private equity commitment</p>'),
('galvanic.jpg','Galvanic Energy','sq','$100M+','<p>Founding member and provided prospect for North America’s richest lithium-brine resource which resulted in $100M+ sale to Exxon</p>'),
('chesapeake.png','Chesapeake Energy (now Expand Energy)','mid','','<ul><li>Planned, developed, and drilled the Barnett asset.</li><li>Explored and mapped nearly every basin in North America.</li><li>Tested the oil-rich Edwards lagoon prospect in East Texas.</li><li>Mentored budding geologists in a broad variety of topics.</li><li>Innovated methodologies to unlock potential and maximize efficiency.</li></ul>'),
('north-arrow.png','North Arrow Minerals Inc.','nar','','<p>Operated coring rig in concert with field mapping to delineate Kings Mountain lithium prospect</p>')]
page('background','Background','Background','<section class="title"><div class="wrap"><h1>Background</h1><p>Oil, gas and lithium projects, from field mapping and coring to sale.</p></div></section>\n<div class="wrap jobs">'+'\n'.join(f'<section class="job"><div class="lg"><img {{I:{i}}} class="{c}" alt=""></div><div class="what"><h2>{a}</h2>{t}</div>'+(f'<b class="sum">{f}</b>' if f else '')+'</section>' for i,a,c,f,t in jobs)+'</div>\n'+cta(),search='Background page of the redesigned Dombroski Geoscience website preview: Novo Oil and Gas II, Civitas Resources, Novo, Galvanic Energy, Chesapeake Energy (now Expand Energy) and North Arrow Minerals.')

page('basins','Basins','Basins',f"""<section class="title"><div class="wrap"><h1>Basin experience</h1><p>Colors on the map match the four levels below.</p></div></section>
<section class="wrap bmap">{MAP}{levels}</section>
"""+cta(),search='Basin experience page of the redesigned Dombroski Geoscience website preview, with the basin map and lists by level.')

req=' <span>(required)</span>'
page('contact','Contact','Contact',f"""<section class="contact">
<div class="panel"><div>
<h1>Let’s work together</h1>
<p>Every project is unique and deserves its own consideration. Let’s make contact today to see how we can be of service.</p>
<p>Oklahoma City, OK</p>
<p><a class="txtlink" href="{LI}">LinkedIn</a></p>
</div></div>
<form id="contact-form">
<div class="two">
<label class="f">First name{req}<input id="c-first" name="first" autocomplete="given-name" required></label>
<label class="f">Last name{req}<input id="c-last" name="last" autocomplete="family-name" required></label>
</div>
<label class="f">Email{req}<input id="c-email" name="email" type="email" autocomplete="email" required></label>
<label class="f">Subject{req}<input id="c-subject" name="topic" required></label>
<label class="f">Message{req}<textarea id="c-message" name="message" required></textarea></label>
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="_subject" value="Dombroski Geoscience inquiry">
<button class="btn" type="submit">Submit</button>
<p class="note" id="contact-note" role="status" hidden></p>
</form>
</section>""",search='Contact page of the redesigned Dombroski Geoscience website preview, with the contact form.')

for n,(s,h,short,i,a,t,_,_) in enumerate(det):
    first,rest=t.split('. ',1)
    oth=''.join(f'<a href="{{L:home/{d[0]}}}">{d[2]} {ARR}</a>' for d in det if d[0]!=s)
    page('home/'+s,short,'Home',f"""<section class="wrap detail"><h1>{h}</h1><div><p class="big">{first}.</p><p>{rest}</p></div></section>
<div class="full {s}"><img {{I:{i}}} alt="{a}"></div>
<nav class="wrap more" aria-label="More services"><h2>More services</h2><div>{oth}</div></nav>
"""+cta(),search=f'{h} page of the redesigned Dombroski Geoscience website preview.')

PBI='https://app.powerbi.com/view?r=eyJrIjoiYTIxZDQ1ZTgtYTQ3Ny00YTk0LTg2NTEtZmNmOGRiZDAxNmQ5IiwidCI6Ijg0NmVmYTJlLWFlMzItNDJiZS04MTljLTkxNWE0NzYwYzdjMyJ9'
page('racing','Racing','', '<section class="title"><div class="wrap"><h1>Racing</h1></div></section><div class="wrap dash">'+('<p>The racing calendar shows here on the real site. This preview can’t load it.</p>' if PREVIEW else f'<iframe title="Racing calendar" src="{PBI}" allowfullscreen></iframe>')+'</div>',search='Racing calendar page of the redesigned Dombroski Geoscience website preview.')

if PREVIEW:
    # the preview can't load font files, so they go inside the stylesheet
    css=re.sub(r'url\((fonts/[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(f'{ROOT}/{m[1]}','rb').read()).decode()+')',open(ROOT+'/style.css').read())
    open(OUT+'/style.css','w').write(css)
    # the preview can't reach Formspree or an email app, so its form says so
    js=open(ROOT+'/site.js').read(); k="if(!FORM_ADDRESS){byEmailApp();return;}"
    assert js.count(k)==1
    open(OUT+'/site.js','w').write(js.replace(k,"say('This private preview can’t send messages. The form sends once the site is on GitHub’s own address.');return;"))
if not PREVIEW:
    page('404.html','Page not found','','<section class="title"><div class="wrap"><h1>Page not found</h1><p>Try the <a href="./">home page</a> or the menu above.</p></div></section>',root='',index=False)
    # GitHub shows this page at any missing address, so its links need a base that works
    # both on the real domain and under github.io/dgeosci-site/
    h=open(OUT+'/404.html').read()
    for a,b in (('<meta charset="utf-8">\n','<meta charset="utf-8">\n<script>document.write(\'<base href="\'+(/\\.github\\.io$/.test(location.hostname)?\'/dgeosci-site/\':\'/\')+\'">\')</script>\n<noscript><base href="/"></noscript>\n'),
                ('<a class="skip" href="#page">','<a class="skip" href="#page" onclick="location.hash=\'page\';return false">')):
        assert h.count(a)==1; h=h.replace(a,b)
    open(OUT+'/404.html','w').write(h)
    os.makedirs(OUT+'/home',exist_ok=True)
    open(OUT+'/home/index.html','w').write(f'<!DOCTYPE html>\n<html lang="en-US"><head><meta charset="utf-8"><title>Dombroski Geoscience</title>\n<meta http-equiv="refresh" content="0; url=../">\n<link rel="canonical" href="{SITE}/">\n</head><body><a href="../">Dombroski Geoscience</a></body></html>\n')
    open(OUT+'/.nojekyll','w').write('')
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    ps=['','about','background','basins','contact']+['home/'+d[0] for d in det]+['racing']
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}/{p+"/" if p else ""}</loc></url>\n' for p in ps)+'</urlset>\n')
