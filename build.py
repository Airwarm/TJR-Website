from pathlib import Path
import json
from runpy import run_path
from html import escape
from hashlib import sha256

dist = Path('dist')
origin = 'https://tjrplumbingandtiling.co.uk'
phone = '07971 599511'
email = 'tjr@plumbershipley.co.uk'
which = 'https://trustedtraders.which.co.uk/businesses/t-j-r-plumbing-tiling'
facebook = 'https://www.facebook.com/tjrplumbingandtiling'

def picture(name, alt, eager=False):
    width = 844 if name in ('marble', 'tiling', 'wetroom') else 1125
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="/assets/{name}.webp" width="{width}" height="1500" alt="{alt}" {load}>'

project_photos = json.loads(Path('content/project-photos.json').read_text())

def project_photo(photo, eager=False):
    filename = photo['file']
    small = f'/assets/small/{Path(filename).name}.webp'
    filename_only = Path(filename).name
    if eager:
        sizes = '(max-width: 760px) 90vw, (max-width: 1333px) 47vw, 630px'
    else:
        sizes = '(max-width: 425px) 90vw, (max-width: 760px) 44vw, 395px'
    sources = [(small, 480), (f'/assets/medium/{filename_only}.webp', 768),
               (f'/assets/large/{filename_only}.webp', 960), (f'/assets/{filename}.webp', photo['width'])]
    variants = ', '.join(f'{url} {width}w' for url,width in sources if (dist / url.lstrip('/')).is_file())
    responsive = f' srcset="{variants}" sizes="{sizes}"' if len(variants.split(', ')) > 1 else ''
    caption = escape(photo['caption'], quote=True)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/assets/{photo["file"]}.webp" width="{photo["width"]}" '
            f'height="{photo["height"]}" alt="{caption}"{responsive} {load}>')

def project_gallery(photos, *, project_anchor=False):
    figures = []
    for photo in photos:
        caption = escape(photo['caption'], quote=True)
        leeds = photo == leeds_photo
        anchor = ' id="leeds-shower-room"' if leeds and project_anchor else ''
        figures.append(
            f'<figure{anchor}><a data-project-photo href="/assets/{photo["file"]}.webp" aria-label="View full photo of {caption.lower()}">'
            f'{project_photo(photo)}</a><figcaption>{caption}</figcaption></figure>'
        )
    return '<div class="gallery project-gallery">' + ''.join(figures) + '</div>'

refits = json.loads(Path('content/refits.json').read_text())
hallway_photo = {'file': 'projects/chequered-hallway-floor', 'caption': 'Chequered hallway floor with a terracotta border', 'width': 1536, 'height': 2048}

def refit_comparisons():
    cards = []
    for refit in refits:
        title = escape(refit['title'])
        details = escape(refit['details'])
        cards.append(f'''<article class="refit-card" data-refit>
<h3>{title}</h3>
<div class="refit-images">
  <figure class="refit-during">{project_photo(refit['during'])}<figcaption>During the refit</figcaption></figure>
  <figure class="refit-finished">{project_photo(refit['finished'])}<figcaption>Finished</figcaption></figure>
  <span class="refit-divider" aria-hidden="true"></span>
</div>
<label class="refit-control" hidden><span>Slide to compare <span class="sr-only">{title.lower()}</span></span>
<input type="range" min="0" max="100" value="28" aria-valuetext="28% during the refit, 72% finished"></label>
<p>{details}</p>
</article>''')
    return '<div class="refit-grid">' + ''.join(cards) + '</div>'

featured_photo = project_photos[1]
hero_photo = next(photo for photo in project_photos if photo['file'] == 'projects/freestanding-bath-timber-vanity')
bradford_photo = project_photos[4]
leeds_photo = project_photos[0]
menston_photo = next(photo for photo in project_photos if photo['file'].endswith('menston-marble-effect-shower'))
featured_projects = [
    leeds_photo,
    next(photo for photo in project_photos if photo['file'] == 'projects/04-warm-tiles-and-marble-effect-basin'),
    next(photo for photo in project_photos if photo['file'] == 'projects/illuminated-shower-niche-detail'),
]
featured_photo_url = origin + '/assets/' + featured_photo['file'] + '.webp'
hero_photo_url = origin + '/assets/' + hero_photo['file'] + '.webp'

def button(url, label):
    return f'<a class="button" href="{url}">{label}</a>'

def intro(label, heading, copy):
    return f'<section class="intro wrap"><p class="eyebrow">{label}</p><h1>{heading}</h1><p class="lead">{copy}</p></section>'

def gallery(entries):
    return '<div class="gallery">' + ''.join(
        f'<figure><a href="/assets/{name}.webp" aria-label="View full photo of {alt.lower()}">{picture(name, alt)}</a><figcaption>{label}</figcaption></figure>'
        for name, alt, label in entries
    ) + '</div>'

projects = [
    ('bathroom', 'Freestanding white bath and vanity in a marble-effect tiled bathroom', 'Freestanding bath and fitted vanity'),
    ('wetroom', 'Tiled walk-in wetroom with a recessed mosaic bench', 'Walk-in wetroom with a tiled bench'),
    ('tiles', 'Bathroom with patterned floor tiles and a glass shower screen', 'Patterned floor and walk-in shower'),
    ('marble', 'Walk-in shower with warm marble-effect walls', 'Marble-effect shower enclosure'),
    ('vanity', 'Grey tiled bathroom with a black-edged shower screen', 'Grey wall tiles and black shower trim'),
    ('tiling', 'Glass shower enclosure and large-format grey tiles', 'Large-format wall tiling'),
]
services = [
    ('/bathroom-renovations','Full bathroom renovations','Full refits, including layout changes, bathroom plumbing, tiling and fitting.'),
    ('/wetrooms','Wetrooms','Walk-in showers with waterproofing, drainage and tile finishes planned together.'),
    ('/tiling','Bathroom tiling','Wall and floor tiling with careful planning around niches, trims and fittings.'),
]
service_cards = '<div class="cards">' + ''.join(f'<article><h3><a href="{url}">{title}</a></h3><p>{copy}</p></article>' for url,title,copy in services) + '</div>'
cta = f'<section class="callout"><div class="wrap"><p class="eyebrow">Start your project</p><h2>What have you got in mind?</h2><p>Tell us what you’d like to change and where you’re based.</p>{button("/contact","Request a bathroom quote")}</div></section>'

reviews = [
    ('Bradford · Full bathroom renovation', 'The installation and finish is second to none',
     'The customer was away during the refit. TJR dealt with supplier problems while they were away.', 'July 2024'),
    ('Shipley · Bathroom refit and cloakroom', 'High standard, on time and to budget',
     'This customer returned to TJR for a second job and liked how the team explained solutions and kept the house tidy.', 'June 2025'),
]

def review_cards(items):
    return '<div class="review-cards">' + ''.join(
        f'<figure class="review-card"><blockquote><p>“{quote}”</p></blockquote>'
        f'<p>{description}</p><figcaption>{label} · {date}</figcaption></figure>'
        for label, quote, description, date in items
    ) + '</div>'

toilet_faq = '''<details><summary>What if this is our only toilet?</summary><p>Tell us before we quote. We’ll agree how you’ll have access to a working toilet during the refit and explain any periods when it needs to be disconnected.</p></details>'''

schema = {
    '@context':'https://schema.org','@type':'HomeAndConstructionBusiness','@id':origin+'/#business',
    'name':'TJR Plumbing & Tiling','alternateName':'TJR Plumbing and Tiling Solutions','url':origin+'/', 'telephone':'+447971599511','email':email,
    'image':hero_photo_url,'logo':origin+'/assets/favicon.svg',
    'areaServed':[{'@type':'Place','name':area} for area in ('Baildon','Shipley','Bradford','Leeds','West Yorkshire')],
    'sameAs':[which,facebook],
}
pages = {}
def page(path,title,description,body):
    pages[path]=(title,description,body)

page('/', 'Bathroom Fitters in West Yorkshire | TJR Plumbing & Tiling',
'Bathroom fitters based in Baildon, serving Shipley, Bradford and Leeds. See TJR’s bathroom renovations, wetrooms and tiling, then request a quote.',
f'''<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">Based in Baildon · Serving Bradford, Shipley &amp; Leeds</p>
<h1>Bathroom fitters in West Yorkshire</h1><p class="lead">We fit complete bathrooms and wetrooms, from stripping out the old suite to laying the last tile. Tell us what you’d like to change.</p>
<div class="actions">{button('/contact','Request a bathroom quote')}<a class="textlink" href="tel:+447971599511">Call us on {phone}</a></div>
<a class="rating" href="{which}"><span aria-hidden="true">★★★★★</span><strong>5.0 from 55 reviews</strong><small>Which? Trusted Traders</small></a></div>
<figure class="hero-photo">{project_photo(hero_photo, eager=True)}<figcaption>{escape(hero_photo['caption'])}</figcaption></figure></div></section>
<section class="work"><div class="wrap section"><div class="section-head"><h2>Inside our bathrooms</h2><a class="textlink" href="/projects">View the full gallery</a></div>{project_gallery(featured_projects)}</div></section>
<section class="wrap section home-services"><h2>Bathroom fitting, from strip-out to tiling</h2>{service_cards}</section>
<section class="process"><div class="wrap section"><h2>How your refit works</h2><div class="cards">
<article><h3>Tell us what you’re planning</h3><p>Send your postcode and a few details about the bathroom. We’ll talk through the work with you and arrange a visit if needed.</p></article>
<article><h3>Agree the details</h3><p>We’ll look at the existing bathroom, discuss the layout and agree who supplies the suite and tiles. Your quote will set out what’s included.</p></article>
<article><h3>Have it fitted</h3><p>We handle the plumbing, preparation, tiling and fitting included in your quote. Our work comes with a 12-month workmanship guarantee.</p></article>
</div></div></section>
<section class="wrap section"><div class="section-head"><h2>What customers say</h2><a class="textlink" href="/reviews">Read more reviews</a></div>{review_cards(reviews)}</section>
<section class="wrap section split coverage"><div><h2>Areas we cover</h2><p>We’re based in Baildon and fit bathrooms in <a href="/bathroom-fitters-shipley">Shipley, Saltaire and Bingley</a>, <a href="/bathroom-fitters-bradford">Bradford, Idle and Thornton</a>, and <a href="/bathroom-fitters-leeds">Leeds</a>.</p></div><div class="faqs">{toilet_faq}</div></section>{cta}''')

page('/services','Bathroom Renovation, Wetrooms & Tiling | TJR Shipley',
'Explore full bathroom fitting, walk-in wetrooms and wall and floor tiling from TJR Plumbing & Tiling in Shipley and Bradford.',
intro('Our services','Bathroom services in Shipley and Bradford','From a new layout to the final silicone and grout, we help you plan the work and fit your bathroom.')+
f'<section class="wrap section"><h2>Choose a service</h2>{service_cards}</section>'+cta)

for index,(path,title,copy) in enumerate(services):
    details = [
        ('Full bathroom renovations','We can remove the old suite, alter pipework to suit the new layout, prepare surfaces, tile and fit the new fixtures. If you’re supplying the suite and tiles, we’ll discuss what needs to be ordered before work starts.'),
        ('Wetroom installation in Shipley and Bradford','We look at the floor construction, drain position and available space before recommending a layout. We’ll discuss whether a level-access shower is practical and how the shower area will be waterproofed.'),
        ('Bathroom tiling in Shipley and Bradford','We plan tile layouts around visible edges, shower niches and fixtures. We’ll discuss tile format, grout, trims and surface preparation before work starts.'),
    ][index]
    photo_gallery = project_gallery([bradford_photo]) if index == 0 else (
        project_gallery([menston_photo]) if index == 1 else project_gallery([hallway_photo]))
    related = [
        '<h2>Before the refit</h2><p>Most bespoke refits take around seven to ten working days. For what to order and when, see our <a href="/guides/bathroom-renovation-checklist">bathroom renovation checklist</a>.</p>'+toilet_faq,
        '<h2>Wetroom or shower tray?</h2><p>A low-profile tray can be an alternative if the floor won’t allow a level-access drain. Our <a href="/guides/wetroom-or-shower-tray">wetroom and shower tray guide</a> explains what to consider before buying fittings.</p>',
        '<h2>Choose tiles with the finish in mind</h2><p>Tile size affects where the cuts and joints land, especially on a wetroom floor. Our <a href="/guides/choosing-bathroom-tiles">bathroom tile guide</a> explains how to plan the layout, grout and trims.</p>',
    ][index]
    titles = ('Full Bathroom Renovations | TJR Plumbing & Tiling',
              'Wetroom Installation in West Yorkshire | TJR',
              'Bathroom & Floor Tiling in West Yorkshire | TJR')
    descriptions = (
        'Complete bathroom refits across West Yorkshire: strip-out, plumbing, preparation, tiling and fitting. Discuss your project with TJR before ordering.',
        'Planning a walk-in wetroom around Shipley, Bradford or Leeds? TJR can assess the floor and drainage and quote for waterproofing, tiling and fitting.',
        'TJR fits wall and floor tiles in bathrooms, showers and hallways around Shipley, Bradford and Leeds. See our work and discuss your tile layout.',
    )
    page(path,titles[index],descriptions[index],intro('Bathroom services',details[0],copy)+
         f'<section class="wrap section split"><div><h2>Planning your project</h2><p>{details[1]}</p><a class="textlink" href="/projects">See examples of our work</a></div>{photo_gallery}</section>'+
         f'<section class="wrap section faqs">{related}</section>'+cta)

page('/bathroom-fitters-bradford','Bathroom Fitters in Bradford | TJR Plumbing & Tiling',
     'See a grey tiled bathroom fitted by TJR in Bradford. We fit bathrooms and wetrooms in Bradford, Idle, Thornton and surrounding areas.',
     intro('Bradford bathroom fitting','Bathroom fitters in Bradford','We fit complete bathrooms, wetrooms and walk-in shower rooms across Bradford, including Idle and Thornton.')+
     f'''<section class="wrap section split"><div><h2>A grey tiled bathroom in Bradford</h2>
<p>This Bradford project shows a compact bathroom finished in large grey tiles. If you’re planning a refit in a similar space, we’ll talk through what to keep, where a new layout could give you more room and how it would affect the plumbing.</p>
<p>Before ordering, we can check where the waste pipes run and whether you have room for recessed fittings or extra storage. <a href="/bathroom-renovations">See what’s included in a full bathroom renovation</a>.</p></div>{project_gallery([bradford_photo])}</section>
<section class="work"><div class="wrap section"><h2>Bathroom services in Bradford</h2>{service_cards}</div></section>'''+cta)


page('/projects','Bathroom Renovation Gallery | TJR Shipley & Bradford',
'See real bathroom, wetroom and tiling projects completed by TJR Plumbing & Tiling in the Shipley and Bradford area.',
intro('Project gallery','Bathrooms and wetrooms fitted by TJR','See how different layouts, tile finishes and shower designs look in completed bathrooms.')+
'''<nav class="wrap gallery-nav" aria-label="On this page">
<a href="#refits">Refit transformations</a>
<a href="#selected">Selected bathrooms</a>
<a href="#more-work">More finished work</a>
</nav>'''+
f'<section class="wrap section refit-section" id="refits"><h2>From strip-out to finished bathroom</h2>{refit_comparisons()}</section>'
f'<section class="wrap section project-selection" id="selected"><h2>Selected bathrooms</h2>{project_gallery([featured_photo, *featured_projects], project_anchor=True)}</section>'
f'<section class="work" id="more-work"><div class="wrap section"><h2>More finished work</h2>{project_gallery([photo for photo in project_photos if photo not in [featured_photo, *featured_projects]])}</div></section>'+cta)

page('/faqsandterms','Bathroom Fitting FAQs & Guarantee | TJR Plumbing & Tiling',
'Find out how long a typical bathroom refit takes, what goes into a quote and what workmanship guarantee TJR offers.',
intro('Frequently asked questions','Planning a bathroom refit','Common questions about quotes, timings and the workmanship guarantee.')+
f'''<section class="wrap section faqs">
<details><summary>How long does a bathroom refit take?</summary><p>Allow around seven to ten working days for a bespoke refit with tiling. We’ll discuss the schedule once we know what your project involves.</p></details>
<details><summary>How much will it cost?</summary><p>It depends on the layout, scope of work and finishes. Tell us a little about the job and we’ll talk it through with you before putting together a quote. See <a href="/guides/bathroom-renovation-costs">what affects a bathroom quote</a>.</p></details>
{toilet_faq}
<details><summary>Is there a workmanship guarantee?</summary><p>TJR offers a 12-month workmanship guarantee. Ask us for the current terms when you receive your quote.</p></details></section>'''+cta)

page('/contact','Request a Bathroom Quote | TJR Shipley & Bradford',
'Contact TJR Plumbing & Tiling for a bathroom renovation, wetroom or tiling quote in Shipley, Baildon, Bradford or Leeds.',
intro('Contact TJR','Request a bathroom quote','Send your postcode and a few words about the bathroom you’re planning.')+
f'''<section class="wrap section split enquiry-layout">
<div>
<form id="enquiry" action="/api/enquiry" method="post">
<div class="form-fields">
<label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
<label>Email address<input name="email" type="email" autocomplete="email" required maxlength="254"></label>
<label>Phone number (optional)<input name="phone" type="tel" autocomplete="tel" maxlength="30"></label>
<label>Project postcode<input name="postcode" autocomplete="postal-code" autocapitalize="characters" spellcheck="false" required maxlength="12"></label>
<label>What are you planning?<select name="service" required><option value="">Select a service</option><option>Full bathroom renovation</option><option>Wetroom</option><option>Bathroom tiling</option><option>Other bathroom project</option></select></label>
<label class="form-wide">Tell us about the project<textarea name="details" rows="5" required maxlength="1500"></textarea></label>
</div>
<div hidden><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="form-note">We’ll use your details to respond to your enquiry. <a href="/privacy-policy">Privacy policy</a></p>
<div class="enquiry-actions"><button class="button" type="submit">Send enquiry</button>
<p id="enquiry-status" role="status" class="form-note"></p></div>
</form>
</div>
<aside class="direct"><h2>What happens next?</h2><p>We’ll get back to you to talk through the job and arrange a visit if needed before quoting.</p><p>Prefer to call? <a href="tel:+447971599511">{phone}</a></p><p>Prefer email? <a href="mailto:{email}">{email}</a></p><a class="contact-reviews" href="{which}">5.0 from 55 Which? reviews</a></aside>
</section><script src="/assets/enquiry.js" defer></script>''')

page('/bathroom-fitters-leeds','Bathroom Fitters Leeds | Renovations & Wetrooms | TJR',
'Planning a bathroom renovation in Leeds? TJR fits complete bathrooms, walk-in wetrooms and bathroom tiling. Send your Leeds postcode for a quote.',
intro('Leeds bathroom fitting','Bathroom fitters covering Leeds','Planning a full refit or turning an existing bathroom into a walk-in shower room? We fit bathrooms across Leeds from our base in Baildon.')+
f'''<section class="wrap section split"><div><h2>A patterned-floor shower room in Leeds</h2><p>In this Leeds refit, the patterned tiles run across the bathroom floor to the shower edge. If you’re using a bold pattern in a small room, we can plan where it starts and where the cuts will land before laying the tiles.</p><p><a href="/projects#leeds-shower-room">See the Leeds shower room in our gallery</a></p><h3>What we look at during a survey</h3><p>We’ll look at where the waste runs, what’s under the floor and how much room you have to work with. Those details help us tell you whether a new layout or level-access shower is practical before you order your suite and tiles.</p><h3>Tell us about your bathroom</h3><p>Send your postcode and tell us which features you want to keep or change. We’ll talk through the job with you and confirm availability in your area.</p>{button("/contact","Request a bathroom quote")}</div>{project_gallery([leeds_photo])}</section>
<section class="work"><div class="wrap section"><h2>What we can fit</h2>{service_cards}</div></section>'''+cta)

run_path('content/extra_pages.py', init_globals=globals())
title, description, body = pages['/faqsandterms']
body = body.replace('</details></section>', '</details><p><a href="/customer-information">Contracts, terms and customer information</a></p></section>')
pages['/faqsandterms'] = title, description, body

page('/bathroom-fitters-shipley', 'Bathroom Fitters in Shipley & Baildon | TJR',
     'Based in Baildon, TJR fits bathrooms and wetrooms in Shipley, Saltaire and Bingley. See a local refit and request a quote.',
     intro('Shipley and Baildon','Bathroom fitters in Shipley','Based in Baildon, TJR fits complete bathrooms and wetrooms across Shipley, Saltaire, Bingley and nearby areas.')+
     f'''<section class="wrap section split"><div><h2>Planning a full bathroom refit</h2>
     <p>Tell us what you want to change, from replacing a bath with a walk-in shower to moving the toilet or adding storage. During the survey we’ll look at the existing pipework, where drainage can run and how the new layout will work day to day.</p>
     <p>The Baildon bathroom pictured here uses a wall-hung toilet to keep the floor clear. If you’re considering one, we can check there’s room for the concealed frame and cistern before you order it. Our <a href="/guides/bathroom-renovation-checklist">refit checklist</a> covers other fittings to discuss before ordering.</p>
     <a class="textlink" href="/reviews">Read TJR customer reviews</a></div>
     <div class="gallery"><figure><a href="/assets/baildon-bathroom.webp"><img src="/assets/baildon-bathroom.webp" width="759" height="1350" loading="lazy" alt="Tiled TJR bathroom in Baildon with a wall-hung toilet"></a><figcaption>Bathroom fitted by TJR in Baildon</figcaption></figure></div></section>
     <section class="work"><div class="wrap section"><h2>Explore bathroom services</h2>{service_cards}</div></section>'''+cta)

nav = [('/services','Services'),('/projects','Our work'),('/reviews','Reviews'),('/guides','Advice')]
section_parents = {
    **{p: ('/services','Services') for p in ('/bathroom-renovations','/wetrooms','/tiling')},
    **{p: ('/customer-information','Customer information') for p in (
        '/terms-and-conditions','/customer-contract','/workmanship-guarantee','/complaints','/privacy-policy')},
    **{p: ('/guides','Advice') for p in pages if p.startswith('/guides/')},
}
breadcrumb_labels = {
    '/services':'Services','/projects':'Our work','/reviews':'Reviews','/about':'About TJR',
    '/guides':'Advice','/guides/bathroom-renovation-costs':'Bathroom renovation costs','/contact':'Request a quote','/faqsandterms':'FAQs',
    '/customer-information':'Customer information','/bathroom-renovations':'Bathroom renovations',
    '/bathroom-fitters-shipley':'Shipley and Baildon','/bathroom-fitters-bradford':'Bradford',
    '/bathroom-fitters-leeds':'Leeds','/wetrooms':'Wetrooms','/tiling':'Tiling',
}
css = (dist/'assets/style.css').read_bytes()
css_version = sha256(css).hexdigest()[:12]

def structured_data(path, title, canonical):
    graph = []
    if path == '/':
        graph += [
            {k:v for k,v in schema.items() if k != '@context'},
            {'@type':'WebSite','@id':origin+'/#website','url':origin+'/',
             'name':'TJR Plumbing & Tiling','inLanguage':'en-GB','publisher':{'@id':schema['@id']}},
        ]
        return '', graph
    trail = [('/', 'Home')]
    if path in section_parents:
        trail.append(section_parents[path])
    label = breadcrumb_labels.get(path, title.split(' | ')[0])
    trail.append((path, label))
    bread_id = canonical+'#breadcrumb'
    graph.append({'@type':'BreadcrumbList','@id':bread_id,'itemListElement':[
        {'@type':'ListItem','position':i,'name':name,'item':origin+url}
        for i,(url,name) in enumerate(trail,1)]})
    if path in ('/bathroom-renovations','/wetrooms','/tiling'):
        graph.append({'@type':'Service','@id':canonical+'#service','name':label,'url':canonical,
                      'provider':{'@id':schema['@id']},'areaServed':schema['areaServed']})
    items = ''.join(f'<li><a href="{url}">{escape(name)}</a></li>' for url,name in trail[:-1])
    return f'<nav class="wrap breadcrumbs" aria-label="Breadcrumb"><ol>{items}<li aria-current="page">{escape(label)}</li></ol></nav>', graph

search_titles = {'/guides/bathroom-renovation-costs': 'Bathroom Renovation Costs: What Affects Your Quote? | TJR'}
for path,(title,description,body) in pages.items():
    title = search_titles.get(path,title)
    navigation=''.join(f'<a href="{url}"'+(' aria-current="page"' if path==url else '')+f'>{label}</a>' for url,label in nav)
    canonical = origin+path
    social_photo = {
        '/': hero_photo, '/projects': featured_photo, '/bathroom-fitters-leeds': leeds_photo,
        '/bathroom-fitters-bradford': bradford_photo, '/wetrooms': menston_photo, '/tiling': hallway_photo,
    }.get(path, hero_photo)
    refit_script = '<script src="/assets/refits.js" defer></script>' if path == '/projects' else ''
    gallery_script = '<script src="/assets/gallery.js" defer></script>' if 'data-project-photo' in body else ''
    stylesheet = f'<link rel="stylesheet" href="/assets/style.css?v={css_version}">'
    breadcrumb, graph = structured_data(path,title,canonical)
    jsonld = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    html=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}"><link rel="canonical" href="{canonical}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><meta property="og:site_name" content="TJR Plumbing &amp; Tiling"><meta property="og:locale" content="en_GB">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{origin}/assets/{social_photo['file']}.webp">
<meta property="og:image:width" content="{social_photo['width']}"><meta property="og:image:height" content="{social_photo['height']}"><meta property="og:image:alt" content="{escape(social_photo['caption'],quote=True)}"><meta name="twitter:card" content="summary_large_image">{stylesheet}{gallery_script}{refit_script}<script type="application/ld+json">{jsonld}</script></head>
<body><a class="skip" href="#main">Skip to content</a><header class="sitehead"><div class="wrap top"><a class="brand" href="/" aria-label="TJR Plumbing and Tiling home"><strong>TJR<span>.</span></strong><span>Plumbing<br>&amp; Tiling</span></a><nav aria-label="Main navigation">{navigation}</nav>{button('/contact','Request a bathroom quote')}</div></header>
<main id="main">{breadcrumb}{body}</main><footer><div class="wrap footer"><div><strong>TJR Plumbing &amp; Tiling</strong><p>Bathroom fitters in <a href="/bathroom-fitters-shipley">Shipley</a>, <a href="/bathroom-fitters-bradford">Bradford</a> and <a href="/bathroom-fitters-leeds">Leeds</a></p></div><div><a href="tel:+447971599511">{phone}</a><a href="mailto:{email}">{email}</a></div><div><strong>Explore TJR</strong><a href="/about">About TJR</a><a href="/reviews">Reviews</a><a href="/faqsandterms">FAQs</a><a href="https://airwarm.co.uk/">Heat pumps with Airwarm</a></div><div><strong>Customer information</strong><a href="/terms-and-conditions">Terms and conditions</a><a href="/customer-contract">Customer contract</a><a href="/workmanship-guarantee">Guarantee</a><a href="/complaints">Complaints</a><a href="/privacy-policy">Privacy policy</a></div></div></footer></body></html>'''
    output=dist / ('index.html' if path=='/' else path[1:]+'.html')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html,encoding='utf-8')

(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{origin}{path}</loc></url>\n' for path in pages)+'</urlset>\n')
(dist/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n')
