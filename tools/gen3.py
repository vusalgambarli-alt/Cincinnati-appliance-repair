exec(open('tools/gen2.py').read())

POST = dict(
 slug='samsung-rs265tdrs-freezer-not-cold-norwood',
 title='Samsung Freezer Not Cold Enough: Water Freezes, Ice Cream Melts (RS265TDRS, Norwood OH)',
 short='Samsung RS265TDRS freezer not cold enough',
 date='2026-11-28',
 desc='A Norwood homeowner\'s Samsung side-by-side (RS265TDRS) froze water but melted ice cream. The cause was a failed freezer evaporator fan. Here is what we found and how we fixed it.',
)
img1='/blog/img/samsung-rs265tdrs-side-by-side-norwood.webp'
img2='/blog/img/samsung-rs265tdrs-model-label.webp'
body=f'''<section><div class="container" style="max-width:820px">
<p style="color:var(--gray-700);font-size:14px">Repair date: November 28, 2026 · Norwood, OH (45212) · Refrigerator repair</p>

<h2>The problem</h2>
<p>A homeowner in Norwood called us about their Samsung side-by-side refrigerator. The freezer was still freezing water, but ice cream kept turning soft. The fresh-food side seemed fine, so it was not obvious that anything was seriously wrong.</p>
<figure style="margin:18px 0"><img src="{img1}" alt="Samsung RS265TDRS stainless side-by-side refrigerator in a Norwood, Ohio kitchen" width="960" height="1280" loading="lazy" style="width:100%;max-width:420px;height:auto;border-radius:10px;display:block"><figcaption style="font-size:13px;color:var(--gray-700);margin-top:6px">The customer's Samsung side-by-side, photographed by our technician on site.</figcaption></figure>

<h2>Why water freezes but ice cream melts</h2>
<p>This symptom confuses a lot of people. Water freezes at 32°F, but ice cream needs a freezer close to 0°F to stay firm. A freezer that has drifted up into the 20s will still turn water into ice, while ice cream softens and frozen food slowly loses quality. So "it still makes ice" does not mean the freezer is working properly.</p>

<h2>The model</h2>
<p>The unit was a Samsung <strong>RS265TDRS</strong> side-by-side, manufactured in July 2011 according to its rating label. That made it about 15 years old.</p>
<figure style="margin:18px 0"><img src="{img2}" alt="Samsung RS265TDRS refrigerator model and rating label" width="960" height="1280" loading="lazy" style="width:100%;max-width:420px;height:auto;border-radius:10px;display:block"><figcaption style="font-size:13px;color:var(--gray-700);margin-top:6px">Rating label showing the model (RS265TDRS) and the July 2011 manufacture date. Serial number blurred.</figcaption></figure>

<h2>What our technician found</h2>
<p>Our technician traced the problem to a failed <strong>freezer evaporator fan</strong>. That fan pulls air across the cold evaporator coil behind the freezer back panel and pushes it through the freezer. When it stops, the coil still gets cold, but the cold air no longer circulates, so the freezer slowly warms up even though the compressor is running.</p>

<h2>The fix</h2>
<p>We replaced the freezer evaporator fan motor and confirmed airflow through the freezer vents. The compressor and sealed system were working, so there was no need for an expensive sealed-system repair or a new refrigerator.</p>

<h2>Signs your evaporator fan may be failing</h2>
<ul class="list">
<li>Ice cream or frozen food softer than usual, even though ice still forms</li>
<li>No air coming from the freezer vents when you press the door switch</li>
<li>A squealing, chirping or growling noise from the back of the freezer</li>
<li>On side-by-side models, the fresh-food section slowly warming as well</li>
</ul>

<h2>Is it worth repairing a 15-year-old refrigerator?</h2>
<p>Often, yes. A fan, relay or defrost repair costs a fraction of a new side-by-side, and if the compressor is healthy the refrigerator can keep running for years. Sealed-system failures are different, and that is where our technician will tell you honestly if replacement makes more sense.</p>

<h2>What you can check first</h2>
<ol class="list">
<li>Make sure the freezer temperature setting was not changed (0°F is the usual target).</li>
<li>Check that the vents inside the freezer are not blocked by food.</li>
<li>Open the freezer door, press the door switch, and listen and feel for air from the vents.</li>
<li>Vacuum the condenser coils if they are dusty.</li>
</ol>
<p>If ice cream is still soft after these checks, call us at <a href="tel:{TEL}">{PHONE}</a> or <a href="/#book">book online</a>. We serve <a href="/areas/norwood-oh/">Norwood</a> and all of Greater Cincinnati. More on <a href="/refrigerator-repair/">refrigerator repair</a> and <a href="/brands/samsung-appliance-repair/">Samsung appliance repair</a>.</p>
</div></section>
<section class="alt"><div class="container">
{links_block("Related guides", [("Refrigerator not cooling","/guides/refrigerator-not-cooling/"),("All repair guides","/guides/"),("More recent repairs","/blog/")])}
</div></section>'''
p=f'/blog/{POST["slug"]}/'
art={"@context":"https://schema.org","@type":"Article","headline":POST['title'],"description":POST['desc'],"image":[SITE+img1,SITE+img2],"datePublished":"2026-12-03","dateModified":"2026-12-03","author":{"@type":"Organization","name":"Cincinnati Appliance Repair"},"publisher":{"@id":BUSINESS_ID},"mainEntityOfPage":SITE+p,"about":{"@type":"Product","name":"Samsung RS265TDRS side-by-side refrigerator","brand":{"@type":"Brand","name":"Samsung"}}}
paths.append(page(p, 'Samsung Freezer Not Cold, Ice Cream Melting (RS265TDRS) | Norwood, OH', POST['desc'], e(POST['title']), 'A real repair from our technicians in Norwood, Ohio.', body, [H,('Recent Repairs','/blog/'),(POST['short'],p)], [art], appliance='Refrigerator'))

hub=f'''<section><div class="container">
<p style="max-width:720px">Real jobs from our technicians across Greater Cincinnati: what broke, why, and how we fixed it. Customer details are kept private.</p>
<div class="post-grid">
<a class="post-card" href="{p}"><div class="post-thumb"><img src="{img1}" alt="Samsung side-by-side refrigerator repaired in Norwood, OH" loading="lazy"></div><div class="post-body"><div class="post-meta">Nov 28, 2026 · Norwood, OH · Refrigerator</div><h3>Samsung Freezer Not Cold Enough: Water Freezes, Ice Cream Melts</h3><p>The freezer still made ice, but ice cream turned soft. The cause was a failed freezer evaporator fan.</p><span class="post-more">Read the repair →</span></div></a>
</div>
</div></section>'''
paths.append(page('/blog/','Recent Appliance Repairs in Cincinnati | Cincinnati Appliance Repair','Real appliance repairs from our technicians across Greater Cincinnati: the problem, the cause and the fix.',
  'Recent <span class="accent">Repairs</span>','Real jobs from our technicians across Greater Cincinnati.', hub, [H,('Recent Repairs','/blog/')]))
open('tools/paths.json','w').write(json.dumps(paths))
print(len(paths))

# sitemap
SITE='https://cincinnati-appliancerepair.com'
import datetime
_all=['/']+paths
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}{x}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n' for x in _all)+'</urlset>\n')
