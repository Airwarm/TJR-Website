from pathlib import Path

customer_pages = [
    ('/terms-and-conditions', 'Terms and conditions', 'Read TJR’s existing trading terms, including payments, changes to the work and cancellation.', 'Trading terms'),
    ('/customer-contract', 'Customer contract', 'What to check in your written quote and how to ask for the current contract pack.', 'The agreement'),
    ('/workmanship-guarantee', 'Workmanship guarantee', 'Read the 12-month workmanship guarantee and find out who to contact if you spot a fault.', 'Aftercare'),
    ('/complaints', 'Complaints procedure', 'How to raise an issue with TJR and where to go if it remains unresolved.', 'Customer support'),
    ('/privacy-policy', 'Privacy policy', 'How TJR handles the personal information you share when contacting us.', 'Your information'),
]

def copy_from_live(slug):
    return Path(f'content/{slug}.html').read_text(encoding='utf-8')

def article(body):
    return f'<section class="wrap section article">{body}</section>'

page('/customer-information','Customer Information | TJR Plumbing & Tiling',
     'Find TJR’s trading terms, contract information, workmanship guarantee, complaints procedure and privacy policy.',
     intro('Customer information','Before and after your installation','Find the paperwork for your project and the right contact if you need help.')+
     '<section class="wrap section"><h2>Customer documents</h2><div class="cards document-cards">'+
     ''.join(f'<article><h3><a href="{path}">{title}</a></h3><p>{description}</p></article>' for path,title,description,_ in customer_pages)+
     '</div></section>')

customer_docs = {
    '/terms-and-conditions': copy_from_live('terms')+'<p>For help with a problem, see our <a href="/complaints">complaints procedure</a>.</p>',
    '/customer-contract': f'''<h2>Request the contract pack</h2>
<p>Email <a href="mailto:{email}?subject=TJR%20customer%20contract%20pack">{email}</a> for the current quote and contract paperwork for your job. Include your postcode and quote reference if you have one.</p>
<h2>What to check before agreeing</h2><ul><li>The work included in the price and who supplies the suite, tiles and fittings.</li><li>When payments are due and how changes to the job will be agreed.</li><li>The cancellation information and forms that apply to your agreement.</li><li>The workmanship guarantee and who to contact after handover.</li></ul>
<p>See our <a href="/terms-and-conditions">trading terms</a> and <a href="https://www.gov.uk/online-and-distance-selling-for-businesses">GOV.UK guidance on online and distance selling</a>.</p>''',
    '/workmanship-guarantee': copy_from_live('guarantee')+f'<p>To raise an issue, <a href="mailto:{email}">email TJR</a> with your project details and a description of the fault. Photos can help us understand what you’re seeing.</p>',
    '/complaints': f'''<h2>Contact TJR first</h2>
<p>Call <a href="tel:+447971599511">{phone}</a> or email <a href="mailto:{email}">{email}</a>. Tell us which job it relates to, what has happened and what you’d like us to do. Include photos if they help show the issue.</p>
<p>Our published procedure says we aim to respond within one day of receiving a complaint and will provide a date to remedy the issue where possible.</p>
<h2>If we can’t resolve it</h2><p>Which? Trusted Traders explains how to escalate a complaint and how to access its dispute resolution service. <a href="https://trustedtraders.which.co.uk/articles/how-to-make-a-complaint/">Read the Which? complaints guidance</a>.</p>''',
    '/privacy-policy': copy_from_live('privacy'),
}
for path,title,description,label in customer_pages:
    page(path,title+' | TJR Plumbing & Tiling',description,intro(label,title,description)+article(customer_docs[path]))

page('/about','About TJR | Bathroom Fitters in Shipley, Bradford & Leeds',
     'Learn how TJR Plumbing & Tiling fits bathrooms and wetrooms across Shipley, Bradford and Leeds.',
     intro('About TJR','TJR Plumbing &amp; Tiling','We’re based in Baildon and fit bathrooms and wetrooms across Shipley, Bradford, Leeds and the surrounding area.')+
     article(f'''<h2>Plumbing, fitting and tiling in one project</h2><p>We look at the layout, pipework and tile finish together. That way we can talk you through details such as where the shower drain can go and how tile cuts will sit around a niche before the work starts.</p>
<h2>See what customers say</h2><p>See our <a href="/projects">completed bathrooms and wetrooms</a>. Our work comes with a <a href="/workmanship-guarantee">12-month workmanship guarantee</a>. You can read verified customer feedback on our <a href="{which}">Which? Trusted Traders profile</a>.</p>''')+cta)

page('/reviews','Bathroom Fitting Reviews | TJR Plumbing & Tiling',
     'Read verified reviews of TJR bathroom renovations, wetrooms and tiling on our Which? Trusted Traders profile.',
     intro('Customer reviews','What customers say about TJR','Read feedback from people who’ve had us in their homes to fit bathrooms, showers and tiling.')+
     f'<section class="wrap section review-page"><h2>5.0 from 55 reviews on Which?</h2>{review_cards(reviews)}'
     f'<p>{button(which,"Read verified reviews on Which?")}</p></section>'+cta)

guides = [
    ('/guides/bathroom-renovation-costs','What affects the cost of a bathroom refit?',
     'See how layout, tile choice and who supplies the fittings affect a bathroom renovation quote.',
     '''<h2>Start with the layout</h2><p>Keeping the toilet and shower near their existing waste runs can make a refit simpler. Moving them may mean opening the floor or finding a new route for the waste.</p>
<h2>Agree who supplies what</h2><p>Separate the fitting quote from the cost of the suite, tiles and extras such as a shower screen, mirror or towel radiator. Check what is included for strip-out, waste removal and surface preparation.</p>
<h2>Talk through your plans</h2><p>Send your postcode and a short note about what you’d like to change. We’ll talk through the job with you and can check the room in person before quoting. <a href="/bathroom-renovations">See what a TJR bathroom refit can include</a>.</p>'''),
    ('/guides/wetroom-or-shower-tray','Wetroom or shower tray?',
     'What to consider when deciding between a tiled wetroom floor and a shower tray.',
     '''<h2>Check what’s under the floor</h2><p>The floor construction, drain position and space for the waste pipe help determine whether a level-access wetroom is practical. A low-profile tray can be a good option if the floor gives us less room to work with.</p>
<h2>Think about everyday use</h2><p>Consider where the shower spray will land, how much glass you want and whether you need space for a seat or grab rail. If you’re choosing a tiled wetroom floor, ask how the tile size and finish will work with the fall to the drain.</p>
<p><a href="/wetrooms">Explore our wetroom fitting service</a>.</p>'''),
    ('/guides/bathroom-renovation-checklist','Bathroom renovation checklist',
     'What to decide before ordering your bathroom suite, tiles and fittings.',
     '''<h2>Before the survey</h2><ul><li>Write down what frustrates you about the current layout.</li><li>Photograph the whole room, including the door and window.</li><li>Decide which fittings you want to keep and which you plan to replace.</li></ul>
<h2>Before ordering</h2><p>Check measurements and product specifications with the fitter. Confirm which items need to arrive before work starts, especially concealed shower valves, frames and other fittings that go behind the finished wall.</p>
<h2>Before work starts</h2><p>Agree access, material storage, how you’ll handle the only toilet if there is one, and where removed fittings and tiles will go. <a href="/bathroom-renovations">Find out what TJR handles during a full refit</a>.</p>'''),
    ('/guides/choosing-bathroom-tiles','Choosing tiles for your bathroom',
     'How tile sizes, patterns, grout and trims affect the finished bathroom.',
     '''<h2>Consider what the tile has to do</h2><p>Check that tiles are suitable for the surface and conditions they’ll be used in, especially a wet shower floor. Ask how the tile size will work with niches, window reveals and the fall to the drain.</p>
<h2>Plan the edges</h2><p>Pick the grout and trim alongside the tile. Look at a sample in the room’s lighting and decide how you want corners, niches and exposed edges finished.</p>
<p><a href="/tiling">Explore our tiling service</a>.</p>'''),
]
page('/guides','Bathroom Renovation Guides | TJR Plumbing & Tiling',
     'Practical advice on bathroom renovation costs, wetrooms, tiles and planning a bathroom refit.',
     intro('Bathroom advice','Plan your bathroom refit','What to consider before booking a survey or ordering your suite and tiles.')+
     '<section class="wrap section"><h2>Bathroom planning guides</h2><div class="cards">'+
     ''.join(f'<article><h3><a href="{path}">{title}</a></h3><p>{description}</p></article>' for path,title,description,_ in guides)+
     '</div></section>'+cta)
for path,title,description,body in guides:
    page(path,title+' | TJR Plumbing & Tiling',description,
         intro('Bathroom advice',title,description)+article(body+'<p><a href="/guides">Browse all bathroom guides</a></p>')+cta)
