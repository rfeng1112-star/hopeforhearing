#!/usr/bin/env python3
"""Builds the Hope For Hearing static site (Actual-style design) into this folder."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

# All images live locally in assets/images/ — see download_assets.py for how
# they got there. To swap or add a photo: drop a file in assets/images/ with
# a descriptive name and reference it below (or point an IMGS entry at it).
ASSETS = "assets/images"
def img(filename, w=None, h=None, mode=None):
    # w/h/mode kept as no-op params so call sites didn't need to change
    return f"{ASSETS}/{filename}"

LOGO_BLACK = f"{ASSETS}/logo-black.png"
ICON = f"{ASSETS}/icon.png"
SB_LOGO = f"{ASSETS}/sunnybrook-logo.png"

IMGS = {
    # team
    "team_hero":   "team-hero.jpg",
    "daniel":      "team-daniel.jpg",
    "madeleine":   "team-madeleine.jpg",
    "judy":        "team-judy.jpg",
    "roy":         "team-roy-fallback.jpg",
    # chapters
    "queens":      "chapter-queens.jpg",
    "kw":          "chapter-kw.jpg",
    "yorkschool":  "chapter-yorkschool.jpg",
    "yorkmills":   "chapter-yorkmills.jpg",
    "earlhaig":    "chapter-earlhaig.jpg",
    "ucc":         "chapter-ucc.jpg",
    "stjohn":      "chapter-stjohn.jpg",
    "standrews":   "chapter-standrews.jpg",
    "branksome":   "chapter-branksome.jpg",
    "abbeypark":   "chapter-abbeypark.jpg",
    "wlmac":       "chapter-wlmac.jpg",
    # home / about
    "bakesale":    "home-bakesale.jpg",
    "threeboys":   "home-threeboys.jpg",
    "conference":  "home-conference.jpg",
    "podium":      "home-podium.jpg",
    "cycs_hero":   "about-cycs-hero.jpg",
    # highlights — St. John Spring Coffeehouse
    "coffee1":     "hl-coffeehouse-1.jpg",
    "coffee2":     "hl-coffeehouse-2.jpg",
    "coffee3":     "hl-coffeehouse-3.jpg",
    # highlights — Nuite Bleue 2024
    "nb24_1":      "hl-nuitebleue2024-1.jpg",
    "nb24_2":      "hl-nuitebleue2024-2.jpg",
    "nb24_3":      "hl-nuitebleue2024-3.jpg",
    # highlights — CYCS
    "cycs1":       "hl-cycs-1.jpg",
    "cycs2":       "hl-cycs-2.jpg",
    "cycs3":       "hl-cycs-3.jpg",
    # highlights — KW concert
    "kwc1":        "hl-kwconcert-1.jpg",
    "kwc2":        "hl-kwconcert-2.jpg",
    "kwc3":        "hl-kwconcert-3.jpg",
    # highlights — Delmanor
    "del1":        "hl-delmanor-1.jpg",
    "del2":        "hl-delmanor-2.jpg",
    "del3":        "hl-delmanor-3.jpg",
    # highlights — Nuite Bleue 2023
    "nb23_1":      "hl-nuitebleue2023-1.jpg",
    "nb23_2":      "hl-nuitebleue2023-2.jpg",
    "nb23_3":      "hl-nuitebleue2023-3.jpg",
}

DONATE = "https://secure.sunnybrook.ca/registrant/TeamFundraisingPage.aspx?teamID=1008277"
INSTA = "https://www.instagram.com/hopeforhearing/"
LINKEDIN = "https://www.linkedin.com/company/hopeforhearing"
CHHA = "https://newsite.chha.ca/hope-for-hearing/"
SB3000 = "https://sunnybrook.ca/2023/08/sunnybrooks-cochlear-implant-program-marked-the-incredible-milestone-of-implanting-their-3000th-recipient/"
YIC_DRIVE = "https://drive.google.com/file/d/1daXcJhNWoR2ZWBzFr7s3wHe6WARbT2TV/view?usp=sharing"
MICROWEI = "https://microwei.net/appshare/1076892/3230688/7615/shareweb"
CGCTV = "https://news.cgctv.com/2024/03/13/%e4%b8%87%e4%b8%87%e6%b2%a1%e6%83%b3%e5%88%b0%ef%bc%8c%e8%bf%99%e5%b1%8a%e5%8a%a0%e6%8b%bf%e5%a4%a7%e9%ab%98%e4%b8%ad%e7%94%9f%e6%af%94-ai-%e6%9b%b4%e5%8f%af%e6%80%95-cycs-%e7%b2%be%e5%bd%a9/"
LAURA_FALLBACK = f"{ASSETS}/team-laura-placeholder.jpg"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="icon" href="{icon}">
<script src="https://cdn.tailwindcss.com"></script>
<script>
tailwind.config = {{
  theme: {{
    extend: {{
      colors: {{
        ink: 'rgba(0,0,0,0.9)',
        muted: '#666666',
        page: '#f7fafc',
        teal: '#1fb5ba',
        tealdark: '#178f93',
        tealtint: 'rgba(31,181,186,0.14)',
      }},
      fontFamily: {{
        sans: ['Arial','Helvetica','Segoe UI','sans-serif'],
      }},
      fontSize: {{
        xs: ['14px', {{ lineHeight: '20px' }}],
        sm: ['16px', {{ lineHeight: '26px' }}],
      }}
    }}
  }}
}}
</script>
<style>
  body {{
    -webkit-font-smoothing: antialiased;
    background-color: #f7fafc;
  }}
  /* soft decorative washes for white sections, calm not a tech grid */
  .tex-white {{
    background-color: #ffffff;
    background-image:
      radial-gradient(640px 320px at 12% 0%, rgba(31,181,186,0.06), transparent 70%),
      radial-gradient(520px 280px at 88% 20%, rgba(0,0,0,0.03), transparent 70%);
  }}
  /* discrete spinning ring of light on the Donate button border only */
  @property --ga {{ syntax: '<angle>'; initial-value: 0deg; inherits: false; }}
  @keyframes glowspin {{ to {{ --ga: 360deg; }} }}
  .glow {{ position: relative; box-shadow: 0 0 12px rgba(31,181,186,0.22); }}
  .glow::after {{
    content: "";
    position: absolute;
    inset: -3px;
    border-radius: 9999px;
    padding: 3px;
    background: conic-gradient(from var(--ga),
      rgba(31,181,186,0) 0deg,
      rgba(127,240,244,0.9) 70deg,
      rgba(255,255,255,0.95) 100deg,
      rgba(127,240,244,0.9) 130deg,
      rgba(31,181,186,0) 200deg,
      rgba(31,181,186,0) 360deg);
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor;
    mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    mask-composite: exclude;
    animation: glowspin 3s linear infinite;
    pointer-events: none;
  }}
</style>
</head>
<body class="font-sans text-ink">
"""

def nav(active):
    links = [("Home","index.html"),("About","about.html"),("Team","team.html"),
             ("Hearing Loss","hearing-loss.html"),("Chapters","chapters.html"),
             ("Highlights","highlights.html"),("Contact","contact.html")]
    items = "".join(
        f'<a href="{href}" class="{"text-ink font-semibold" if name==active else "text-ink/70 hover:text-ink"}">{name}</a>'
        for name, href in links)
    return f"""
<header class="bg-white sticky top-0 z-50 shadow-sm">
  <div class="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
    <a href="index.html" class="shrink-0">
      <img src="{LOGO_BLACK}" alt="Hope For Hearing" class="h-10 w-auto">
    </a>
    <nav class="hidden lg:flex items-center gap-6 text-sm">{items}</nav>
    <div class="flex items-center gap-4">
      <a href="contact.html" class="hidden md:inline text-sm text-ink/70 hover:text-ink">Get Involved</a>
      <a href="{DONATE}" target="_blank" rel="noopener" class="glow text-sm font-semibold bg-teal text-white rounded-full px-6 py-2.5 hover:bg-tealdark">Donate</a>
    </div>
  </div>
</header>
"""

FOOTER = f"""
<footer class="pt-24">
  <div class="max-w-6xl mx-auto px-6">
    <div class="md:flex md:justify-between mb-16 gap-10">
      <div class="mb-10 md:mb-0 max-w-xs">
        <a href="index.html" class="inline-block mb-4"><img src="{LOGO_BLACK}" alt="Hope For Hearing" class="h-10 w-auto"></a>
        <p class="text-sm text-muted mb-5">A student-led nonprofit raising funds and awareness for hearing loss across Canada, in support of Sunnybrook's Cochlear Implant Program.</p>
        <a href="{DONATE}" target="_blank" rel="noopener" class="inline-block bg-ink text-white text-sm font-medium rounded-full px-5 py-2.5 hover:bg-black">Donate</a>
      </div>
      <div class="grid grid-cols-2 sm:grid-cols-3 gap-10 text-sm">
        <div>
          <p class="font-semibold mb-3">Quick Links</p>
          <ul class="space-y-2 text-muted">
            <li><a href="about.html" class="hover:text-ink">Our Mission</a></li>
            <li><a href="team.html" class="hover:text-ink">Executive Team</a></li>
            <li><a href="chapters.html" class="hover:text-ink">Chapters</a></li>
            <li><a href="highlights.html" class="hover:text-ink">Highlights</a></li>
            <li><a href="contact.html" class="hover:text-ink">Get Involved</a></li>
          </ul>
        </div>
        <div>
          <p class="font-semibold mb-3">Get in Touch</p>
          <ul class="space-y-2 text-muted">
            <li><a href="tel:2679518429" class="hover:text-ink">267-951-8429</a></li>
            <li><a href="mailto:info@hopeforhearing.ca" class="hover:text-ink">info@hopeforhearing.ca</a></li>
          </ul>
        </div>
        <div>
          <p class="font-semibold mb-3">Socials</p>
          <ul class="space-y-2 text-muted">
            <li><a href="{INSTA}" target="_blank" rel="noopener" class="hover:text-ink">Instagram</a></li>
            <li><a href="{LINKEDIN}" target="_blank" rel="noopener" class="hover:text-ink">LinkedIn</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="border-t border-black/10 py-6 text-xs text-muted flex flex-wrap gap-2 justify-between">
      <span>&copy; 2026 Hope For Hearing. All rights reserved.</span>
      <span>Partnered with the Sunnybrook Foundation</span>
    </div>
  </div>
</footer>
"""

CAROUSEL_JS = """
<script>
document.querySelectorAll('[data-carousel]').forEach(function (c) {
  var slides = c.querySelectorAll('[data-slide]');
  var dots = c.querySelectorAll('[data-dot]');
  var i = 0;
  function show(n) {
    i = (n + slides.length) % slides.length;
    slides.forEach(function (s, j) { s.classList.toggle('hidden', j !== i); });
    dots.forEach(function (d, j) {
      d.classList.toggle('bg-white', j === i);
      d.classList.toggle('bg-white/40', j !== i);
    });
  }
  c.querySelector('[data-prev]').addEventListener('click', function () { show(i - 1); });
  c.querySelector('[data-next]').addEventListener('click', function () { show(i + 1); });
  show(0);
});
</script>
</body>
</html>
"""

END = "</body>\n</html>\n"

def page_hero(kicker, title, sub=None):
    sub_html = f'<p class="text-muted text-lg max-w-2xl mx-auto">{sub}</p>' if sub else ""
    return f"""
<section class="tex-white">
  <div class="max-w-4xl mx-auto px-6 pt-20 pb-16 text-center">
    <p class="inline-block text-xs font-medium text-tealdark bg-tealtint rounded-full px-3 py-1 mb-5">{kicker}</p>
    <h1 class="text-4xl md:text-5xl font-bold tracking-tight mb-5">{title}</h1>
    {sub_html}
  </div>
</section>
"""

def carousel(key, mids, alt, pos=None):
    pos = pos or {}
    slides = "".join(
        f'<img data-slide src="{img(m,1400,800)}" alt="{alt}, photo {j+1}" loading="lazy" '
        f'style="object-position: {pos.get(j, "center 50%")}" '
        f'class="absolute inset-0 w-full h-full object-cover {"" if j==0 else "hidden"}">'
        for j, m in enumerate(mids))
    dots = "".join(
        f'<button data-dot aria-label="Go to photo {j+1}" class="w-2.5 h-2.5 rounded-full {"bg-white" if j==0 else "bg-white/40"}"></button>'
        for j in range(len(mids)))
    arrow_btn = "absolute top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-white/85 hover:bg-white text-ink text-xl font-semibold flex items-center justify-center shadow"
    return f"""
      <div data-carousel class="relative h-80 md:h-[440px] rounded-2xl overflow-hidden mt-8 select-none">
        {slides}
        <button data-prev aria-label="Previous photo" class="{arrow_btn} left-4">&#8249;</button>
        <button data-next aria-label="Next photo" class="{arrow_btn} right-4">&#8250;</button>
        <div class="absolute bottom-4 left-1/2 -translate-x-1/2 flex gap-2">{dots}</div>
      </div>"""

pages = {}

HERO_BG = f"{ASSETS}/home-hero-bg.jpg"

# ---------------- HOME ----------------
pages["index.html"] = HEAD.format(title="Hope For Hearing | Hearing is a gift that everyone deserves", icon=ICON) + nav("Home") + f"""
<!-- HERO -->
<section class="bg-cover bg-center" style="background-image: linear-gradient(rgba(8,20,22,0.46), rgba(8,20,22,0.58)), url('{HERO_BG}');">
  <div class="max-w-4xl mx-auto px-6 pt-28 pb-16 text-center">
    <h1 class="text-6xl md:text-7xl font-bold tracking-tight mb-6 text-white">Hope For Hearing</h1>
    <p class="text-white/85 text-lg md:text-xl max-w-2xl mx-auto mb-9">Hearing is a gift that everyone deserves. Help make a difference in someone's life by providing them the treatment to regain their hearing.</p>
    <div class="flex items-center justify-center gap-5 mb-10">
      <a href="{DONATE}" target="_blank" rel="noopener" class="glow inline-block bg-teal text-white text-base font-semibold rounded-full px-9 py-4 hover:bg-tealdark">Donate</a>
      <a href="contact.html" class="inline-block bg-white text-ink text-base font-semibold rounded-full px-9 py-4 hover:bg-gray-100">Get Involved</a>
    </div>
    <div class="flex flex-wrap items-center justify-center gap-x-8 gap-y-2 text-sm font-medium">
      <span class="flex items-center gap-2 text-white"><svg class="w-4 h-4 text-teal" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0a8 8 0 100 16A8 8 0 008 0zm3.7 6.2l-4.2 4.2a.75.75 0 01-1.06 0L4.3 8.3a.75.75 0 111.06-1.06l1.6 1.6 3.67-3.7a.75.75 0 111.06 1.06z"/></svg>$15,000+ raised since 2023</span>
      <span class="flex items-center gap-2 text-white"><svg class="w-4 h-4 text-teal" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0a8 8 0 100 16A8 8 0 008 0zm3.7 6.2l-4.2 4.2a.75.75 0 01-1.06 0L4.3 8.3a.75.75 0 111.06-1.06l1.6 1.6 3.67-3.7a.75.75 0 111.06 1.06z"/></svg>500+ student volunteers</span>
      <span class="flex items-center gap-2 text-white"><svg class="w-4 h-4 text-teal" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0a8 8 0 100 16A8 8 0 008 0zm3.7 6.2l-4.2 4.2a.75.75 0 01-1.06 0L4.3 8.3a.75.75 0 111.06-1.06l1.6 1.6 3.67-3.7a.75.75 0 111.06 1.06z"/></svg>12+ chapters across Canada</span>
    </div>
  </div>
</section>

<section class="tex-white">
  <div class="max-w-6xl mx-auto px-6 pt-16">
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <img src="{img(IMGS['conference'],800,900)}" alt="Hope For Hearing team presenting at a conference" class="w-full h-72 md:h-96 object-cover rounded-2xl shadow-sm">
      <img src="{img(IMGS['threeboys'],800,900)}" alt="Hope For Hearing volunteers" class="w-full h-72 md:h-96 object-cover rounded-2xl shadow-sm">
      <img src="{img(IMGS['bakesale'],800,900)}" alt="Chapter bake sale fundraiser" class="w-full h-72 md:h-96 object-cover rounded-2xl shadow-sm">
    </div>
  </div>
  <p class="text-center text-xs text-muted pt-4 pb-12">Chapters at 12+ schools and universities across Canada</p>
</section>

<!-- STAT TRIO -->
<section class="py-24">
  <div class="max-w-5xl mx-auto px-6">
    <h2 class="text-3xl md:text-4xl font-bold tracking-tight text-center max-w-xl mx-auto mb-12">Hearing loss is closer to home than you think</h2>
    <div class="grid md:grid-cols-3 gap-4">
      <div class="rounded-2xl p-8 bg-tealtint">
        <p class="text-4xl font-bold text-tealdark mb-2">60%</p>
        <p class="text-sm text-ink/70">of Canadians aged 19 to 79 have some form of hearing loss, most of it undiagnosed and untreated.</p>
      </div>
      <div class="rounded-2xl p-8 bg-tealtint">
        <p class="text-4xl font-bold text-tealdark mb-2">$15,000+</p>
        <p class="text-sm text-ink/70">raised since February 2023 by student chapters through concerts, bake sales, and community events.</p>
      </div>
      <div class="rounded-2xl p-8 bg-tealtint">
        <p class="text-4xl font-bold text-tealdark mb-2">500+</p>
        <p class="text-sm text-ink/70">student volunteers involved across Canada, from the Greater Toronto Area to New Brunswick.</p>
      </div>
    </div>
  </div>
</section>

<!-- SUNNYBROOK -->
<section class="py-24">
  <div class="max-w-5xl mx-auto px-6">
    <div class="md:flex md:items-start md:gap-16">
      <div class="md:w-1/2">
        <h2 class="text-3xl md:text-4xl font-bold tracking-tight mb-5">Partnered with Sunnybrook Hospital</h2>
        <img src="{SB_LOGO}" alt="Sunnybrook logo" class="h-12 w-auto">
      </div>
      <p class="text-sm text-muted md:w-1/2 mt-6 md:mt-2">We are incredibly grateful to work hand-in-hand with our partner, Sunnybrook Hospital. 100% of your donations will go directly to Sunnybrook Foundation's Cochlear Implant Program, where they'll be used for Research &amp; Development.</p>
    </div>
    <img src="{img(IMGS['podium'],1600,760)}" alt="Speaking in support of Sunnybrook" style="object-position: center 88%" class="w-full h-[420px] object-cover rounded-2xl shadow-sm mt-14">
  </div>
</section>

<!-- TEAM PREVIEW -->
<section class="pb-24">
  <div class="max-w-5xl mx-auto px-6">
    <div class="md:flex md:items-start md:gap-16 mb-10">
      <h2 class="text-3xl md:text-4xl font-bold tracking-tight md:w-1/2">Meet our team</h2>
      <div class="md:w-1/2 mt-4 md:mt-2">
        <p class="text-sm text-muted mb-4">Our team consists of high school students looking to make an impact. Hope For Hearing is comprised of various chapters led by our dedicated chapter heads across Canada, each leading a team of their own.</p>
        <a href="team.html" class="text-sm font-medium text-tealdark hover:text-teal">Meet the executive team &rarr;</a>
      </div>
    </div>
    <img src="{img(IMGS['team_hero'],1600,760)}" alt="Hope For Hearing chapter heads on stage" class="w-full h-[420px] object-cover rounded-2xl shadow-sm">
  </div>
</section>
""" + FOOTER + END

# ---------------- ABOUT ----------------
pages["about.html"] = HEAD.format(title="Our Mission | Hope For Hearing", icon=ICON) + nav("About") + page_hero(
    "Who we are", "Mission &amp; History",
    "Raising funds and promoting awareness for individuals affected by hearing loss.") + f"""
<section class="py-16">
  <div class="max-w-5xl mx-auto px-6">
    <img src="{img(IMGS['cycs_hero'],1600,700)}" alt="Hope For Hearing presenting at the Canada Youth Club Summit" class="w-full h-[400px] object-cover rounded-2xl shadow-sm">
  </div>
</section>
<section class="pb-8">
  <div class="max-w-3xl mx-auto px-6 space-y-6 text-[17px] leading-8 text-ink/80">
    <p>Our mission is straightforward: to raise funds and promote awareness for individuals affected by hearing loss. Through organizing a variety of initiatives aimed at both fundraising and increasing public understanding, we have made a meaningful impact, particularly in support of Sunnybrook Hospital's efforts in this field.</p>
    <p>Established at the beginning of 2023, Hope For Hearing was initially founded by Roy Feng and Daniel Xing as a modest school club. However, it has evolved far beyond its humble origins, growing into a prominent organization with over 12 chapters across Canada, including schools in New Brunswick, Aurora, Waterloo, and throughout the Greater Toronto Area. This expansion reflects the dedication and collaborative spirit of hundreds of student volunteers working toward a shared goal. Their combined efforts enabled us to reach our 2023 fundraising target of $10,000, a testament to the organization's commitment to creating lasting change in the lives of those affected by hearing loss.</p>
    <p>As we continue to grow, our focus remains on empowering students and communities alike, fostering a greater understanding of hearing loss while supporting vital healthcare initiatives.</p>
  </div>
</section>
<section class="py-24">
  <div class="max-w-5xl mx-auto px-6">
    <div class="grid md:grid-cols-3 gap-4">
      <div class="bg-white rounded-2xl p-6 shadow-sm">
        <p class="font-semibold mb-2 text-tealdark">Founded 2023</p>
        <p class="text-sm text-muted">Founded in 2023 and grown steadily since into a national network of student chapters.</p>
      </div>
      <div class="bg-white rounded-2xl p-6 shadow-sm">
        <p class="font-semibold mb-2 text-tealdark">12+ chapters</p>
        <p class="text-sm text-muted">From New Brunswick to Waterloo, Aurora, and across the Greater Toronto Area.</p>
      </div>
      <div class="bg-white rounded-2xl p-6 shadow-sm">
        <p class="font-semibold mb-2 text-tealdark">100% donated</p>
        <p class="text-sm text-muted">Every dollar raised goes to Sunnybrook Foundation's Cochlear Implant Program for R&amp;D.</p>
      </div>
    </div>
  </div>
</section>
""" + FOOTER + END

# ---------------- TEAM ----------------
def member(src, name, role, bio, pos="center 0%"):
    return f"""
      <div class="bg-white rounded-2xl overflow-hidden shadow-sm">
        <img src="{src}" alt="{name}" style="object-position: {pos}" class="w-full h-72 object-cover">
        <div class="p-6">
          <p class="font-semibold">{name}</p>
          <p class="text-xs font-medium text-tealdark mb-3">{role}</p>
          <p class="text-sm text-muted">{bio}</p>
        </div>
      </div>"""

# Laura and Roy's requested replacement photos couldn't be saved from chat —
# drop the two files below into assets/images/ (exact names) and they'll show
# automatically; until then the pages fall back to a placeholder / old photo.
LAURA_SRC = f'{ASSETS}/team-laura.jpg" onerror="this.onerror=null;this.src=&#39;' + LAURA_FALLBACK + '&#39;'
ROY_SRC = f'{ASSETS}/team-roy.jpg" onerror="this.onerror=null;this.src=&#39;' + img(IMGS['roy']) + '&#39;'

pages["team.html"] = HEAD.format(title="Executive Team | Hope For Hearing", icon=ICON) + nav("Team") + page_hero(
    "Meet the team", "The people behind Hope For Hearing",
    "High school and university students across Canada, each leading a team of their own.") + f"""
<section class="py-16">
  <div class="max-w-5xl mx-auto px-6">
    <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      {member(ROY_SRC, "Roy Feng", "Chairman", "Roy is a student at the Wharton School of Business. As a music producer who suffers from tinnitus, he founded Hope For Hearing with Daniel Xing in 2022. Roy has led the team to establishing major partnerships such as with CHHA and now serves as the Chairman of the Board.", pos="center 35%")}
      {member(img(IMGS['daniel'],700,760), "Daniel Xing", "President", "Daniel is a grade 12 IB student interested in pursuing a career in business. Co-founding Hope For Hearing with Roy Feng in 2023, Daniel has since led the organization's growth into multiple chapters throughout Canada, as well as winning $3k+ in funding grant awards.")}
      {member(img(IMGS['judy'],700,760), "Judy Li", "Design", "Judy is a grade 12 student at York Mills Collegiate Institute with a passion for fencing. As design head for Hope For Hearing, Judy has created many designs for promotional materials, graphics, merchandise, and Instagram posts, as well as assisting with other chapters.")}
      {member(LAURA_SRC, "Laura Liu", "Fundraising", "Laura is a grade 11 student at Bayview Secondary School who has played piano since the age of four and picked up guitar after moving to Canada. Hoping to study Life Sciences at university, she joined Hope For Hearing to support hearing-loss research, using her passion for music to help raise funding for hearing aid development and a more accessible, inclusive world for the deaf community.")}
      {member(img(IMGS['madeleine'],700,760), "Madeleine Cass", "Sunnybrook Rep.", "Ms. Cass has been our primary liaison with Sunnybrook Hospital since our organization's inception. From coordinating fundraising logistics to offering invaluable guidance, many of our successes would not have been possible without her. We extend our deepest appreciation for her help and support.")}
      <div class="rounded-2xl p-6 bg-tealtint flex flex-col justify-center">
        <p class="font-semibold mb-2">This could be you</p>
        <p class="text-sm text-ink/70 mb-4">Want to lead a chapter at your school? We'll help you get started.</p>
        <a href="contact.html" class="inline-block bg-ink text-white text-sm font-medium rounded-full px-5 py-2.5 self-start hover:bg-black">Get Involved</a>
      </div>
    </div>
  </div>
</section>
""" + FOOTER + END

# ---------------- HEARING LOSS ----------------
def fact(q, a):
    return f"""
      <div class="rounded-2xl p-8 bg-tealtint">
        <p class="font-semibold text-tealdark mb-3">{q}</p>
        <p class="text-sm text-ink/70 leading-6">{a}</p>
      </div>"""

pages["hearing-loss.html"] = HEAD.format(title="More on Hearing Loss | Hope For Hearing", icon=ICON) + nav("Hearing Loss") + page_hero(
    "Quick facts", "More on hearing loss",
    "Hearing loss is an incredibly overlooked issue in society, and many people do not have a full understanding of what it looks like. So, we compiled a brief list of facts for your understanding.") + f"""
<section class="py-16">
  <div class="max-w-5xl mx-auto px-6">
    <div class="grid md:grid-cols-2 gap-4">
      {fact("How many Canadians have hearing loss?",
        "According to Statistics Canada, <strong>6 in 10</strong> Canadians will experience some form of hearing loss at some point in their lives. Although this statistic is huge, keep in mind it includes both those diagnosed and undiagnosed with hearing loss. Hearing loss is also different from being deaf.")}
      {fact("Why aren't people properly diagnosed?",
        "There's a huge stigma surrounding hearing loss. Even if someone knows that they have hearing loss, they might not want to be officially diagnosed and receive the treatment they need. Many people are afraid that, with the diagnosis, they'll be perceived by family and friends as someone with a &ldquo;disability&rdquo;.")}
      {fact("What are the effects of hearing loss?",
        "Imagine you just came out of a swimming pool, and there was water stuck in your ear, causing a strong blurriness of all the sounds around you. Now imagine that feeling never went away. Communication would be far more difficult, straining relationships with friends and family. Parties, concerts, and social events would be less enjoyable. Hearing loss causes a strong sense of isolation and loneliness, often leading to declines in mental health.")}
      {fact("How do people get hearing loss? How can I prevent it?",
        "Hearing loss, unlike deafness, is often acquired: the accumulation of various factors over many years. The most common factor is constant exposure to loud sounds (75+ decibels), such as playing in an orchestra, listening to loud music, or regularly going to parties. Avoiding hearing loss is simple: identify the sources of loud sound in your life and protect your ears around them.")}
    </div>
    <div class="rounded-2xl p-10 bg-white mt-4 shadow-sm md:flex md:items-center md:gap-10">
      <div class="md:w-2/3">
        <p class="font-semibold text-lg mb-3">Is hearing loss curable?</p>
        <p class="text-sm text-ink/70 leading-6 mb-3">Absolutely! 90% of those affected by hearing loss can improve their quality of life through changing their environment, seeking professional treatment, or wearing hearing aids.</p>
        <p class="text-sm text-ink/70 leading-6">Sunnybrook Hospital's Cochlear Department is dedicated to helping those with hearing loss get the help they need, and it's exactly where your donations go.</p>
      </div>
      <div class="mt-6 md:mt-0 md:w-1/3 text-center">
        <a href="{DONATE}" target="_blank" rel="noopener" class="glow inline-block bg-teal text-white text-sm font-semibold rounded-full px-6 py-3 hover:bg-tealdark">Donate to the program</a>
      </div>
    </div>
  </div>
</section>
""" + FOOTER + END

# ---------------- CHAPTERS (unchanged design) ----------------
CHAPTERS = [
    ("Queen's University", "Kingston, ON", "queens"),
    ("Kitchener Waterloo", "Waterloo, ON", "kw"),
    ("The York School", "Toronto, ON", "yorkschool"),
    ("York Mills C.I.", "Toronto, ON", "yorkmills"),
    ("Earl Haig S.S.", "Toronto, ON", "earlhaig"),
    ("Upper Canada College", "Toronto, ON", "ucc"),
    ("St. John H.S.", "New Brunswick", "stjohn"),
    ("St. Andrew's", "Aurora, ON", "standrews"),
    ("Branksome Hall", "Toronto, ON", "branksome"),
    ("Abbey Park H.S.", "Oakville, ON", "abbeypark"),
    ("WLMAC", "Toronto, ON", "wlmac"),
]
chapter_cards = "".join(f"""
      <div class="bg-white rounded-2xl overflow-hidden shadow-sm">
        <img src="{img(IMGS[key],800,500)}" alt="{name}" class="w-full h-44 object-cover">
        <div class="p-5">
          <p class="font-semibold">{name}</p>
          <p class="text-xs text-muted">{loc}</p>
        </div>
      </div>""" for name, loc, key in CHAPTERS)

pages["chapters.html"] = HEAD.format(title="Chapters | Hope For Hearing", icon=ICON) + nav("Chapters") + page_hero(
    "Across Canada", "Our chapters",
    "A network of student-led chapters at schools and universities across Canada, each running its own fundraisers and awareness campaigns.") + f"""
<section class="pb-16">
  <div class="max-w-5xl mx-auto px-6">
    <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      {chapter_cards}
      <div class="rounded-2xl p-6 bg-tealtint flex flex-col justify-center">
        <p class="font-semibold mb-2">Start a chapter at your school</p>
        <p class="text-sm text-ink/70 mb-4">We provide the playbook, materials, and mentorship. You bring the energy.</p>
        <a href="contact.html" class="inline-block bg-ink text-white text-sm font-medium rounded-full px-5 py-2.5 self-start hover:bg-black">Get Involved</a>
      </div>
    </div>
  </div>
</section>
""" + FOOTER + END

# ---------------- HIGHLIGHTS ----------------
def highlight(title, body, media_html="", links=None):
    links_html = ""
    if links:
        links_html = '<div class="mt-4 flex flex-wrap gap-x-6 gap-y-2">' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener" class="text-sm font-medium text-tealdark hover:text-teal">{t} &rarr;</a>' for t,u in links) + "</div>"
    return f"""
    <div class="mb-24">
      <div class="md:flex md:items-start md:gap-16">
        <h3 class="text-xl md:text-2xl font-semibold md:w-2/5 mb-3 md:mb-0">{title}</h3>
        <div class="md:w-3/5"><p class="text-sm text-muted leading-6">{body}</p>{links_html}</div>
      </div>
      {media_html}
    </div>"""

H = IMGS
pages["highlights.html"] = HEAD.format(title="Highlights | Hope For Hearing", icon=ICON) + nav("Highlights") + page_hero(
    "What we've been up to", "Our highlights",
    "Concerts, competitions, features, and milestones from chapters across the country.") + f"""
<section class="pt-16 pb-8">
  <div class="max-w-5xl mx-auto px-6">
    {highlight("St. John Spring Coffeehouse",
      "The St. John's Chapter organized a fully student-run charity concert, and it was a huge success! We want to give a big thank you to all the talented performers who took the stage and everyone who joined us for the event.",
      carousel("coffee", [H['coffee1'], H['coffee2'], H['coffee3']], "St. John Spring Coffeehouse", pos={0: "center 30%"}))}
    {highlight("Upper Canada College Nuite Bleue 2024",
      "In April 2024, Hope For Hearing was featured at Upper Canada College's annual spring musical concert, raising another $1,500 for Sunnybrook's Cochlear Implant Department. We're thankful to all the parents, students, and volunteers who helped make this event an incredible success. A special thanks to Dr. Ben Chan, Nuit Bleue's opening keynote speaker, who is an experienced audiologist at People's Hearing.",
      carousel("nb24", [H['nb24_1'], H['nb24_2'], H['nb24_3']], "Upper Canada College Nuite Bleue 2024", pos={0: "center 2%"}))}
    {highlight("Canada Youth Club Summit Feature",
      "Hope For Hearing was selected as one of the top 10 youth organizations to present at the Canada Youth Club Summit, a youth leadership event with Canada's top youth leaders. Check out some pictures taken of Hope For Hearing at CYCS, as well as features in media coverage and news articles!",
      carousel("cycs", [H['cycs1'], H['cycs2'], H['cycs3']], "Canada Youth Club Summit"),
      links=[("Micro Headline", MICROWEI), ("Global Chinese Convergence Media", CGCTV)])}
    {highlight("Kitchener-Waterloo Charity Concert",
      "The Kitchener Waterloo Hope For Hearing chapter ran their own student-led concert! Renting out a venue, working with sponsors, promoting the event, and ultimately raising over $1,100! We're incredibly grateful to the KW chapter for their efforts and involvement in the Hope For Hearing cause.",
      carousel("kwc", [H['kwc1'], H['kwc2'], H['kwc3']], "Kitchener-Waterloo Charity Concert"))}
    {highlight("Canadian Hard of Hearing Association Article Feature",
      "Hope For Hearing was featured in a Canadian Hard of Hearing Association (CHHA) article!",
      links=[("Read the CHHA article", CHHA)])}
    {highlight("Sunnybrook Cochlear Implant Program hits 3,000th Implant Recipient",
      "&#127881; We're thrilled to celebrate a huge milestone with our partner, Sunnybrook Hospital's Cochlear Implant Program, as they reach their 3,000th implant recipient! To mark this incredible achievement, our entire organization is proud to donate towards supporting their life-changing work.",
      links=[("Read more at Sunnybrook", SB3000)])}
    {highlight("Delmanor Senior Home Performances",
      "This August, Hope For Hearing was welcomed at Delmanor Northtown's residential home to organize a short music program with student performers. Rather than a fundraiser for our cause, we used this opportunity to spread our love of music to the elderly, as they are disproportionally the most affected by hearing loss.",
      carousel("del", [H['del1'], H['del2'], H['del3']], "Delmanor Senior Home Performances"))}
    {highlight("Upper Canada College Nuite Bleue 2023",
      "In April 2023, Hope For Hearing was featured at Upper Canada College's annual spring musical concert, raising $2,000 for Sunnybrook's Cochlear Implant Department. We're incredibly thankful to all of the performers and parents who supported our cause.",
      carousel("nb23", [H['nb23_1'], H['nb23_2'], H['nb23_3']], "Upper Canada College Nuite Bleue 2023"))}
  </div>
</section>
""" + FOOTER + CAROUSEL_JS

# ---------------- CONTACT ----------------
pages["contact.html"] = HEAD.format(title="Contact | Hope For Hearing", icon=ICON) + nav("Contact") + page_hero(
    "Get in touch", "Contact us",
    "Questions, partnership ideas, or want to start a chapter? We'd love to hear from you.") + f"""
<section class="pb-24 pt-8">
  <div class="max-w-5xl mx-auto px-6">
    <div class="grid md:grid-cols-3 gap-4 mb-12">
      <a href="tel:2679518429" class="bg-white rounded-2xl p-6 block shadow-sm hover:shadow-md transition-shadow">
        <p class="text-xs font-semibold text-tealdark uppercase tracking-wide mb-2">Phone</p>
        <p class="font-semibold">267-951-8429</p>
      </a>
      <a href="mailto:info@hopeforhearing.ca" class="bg-white rounded-2xl p-6 block shadow-sm hover:shadow-md transition-shadow">
        <p class="text-xs font-semibold text-tealdark uppercase tracking-wide mb-2">Email</p>
        <p class="font-semibold">info@hopeforhearing.ca</p>
      </a>
      <div class="bg-white rounded-2xl p-6 shadow-sm">
        <p class="text-xs font-semibold text-tealdark uppercase tracking-wide mb-2">Social media</p>
        <p class="font-semibold space-x-4">
          <a href="{INSTA}" target="_blank" rel="noopener" class="hover:text-tealdark">Instagram</a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener" class="hover:text-tealdark">LinkedIn</a>
        </p>
      </div>
    </div>
    <div class="bg-white rounded-3xl p-8 md:p-12 max-w-3xl mx-auto shadow-sm">
      <p class="font-semibold text-lg mb-6">Send us a message</p>
      <form action="mailto:info@hopeforhearing.ca" method="get" enctype="text/plain" class="space-y-4">
        <div class="grid sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs font-medium text-muted mb-1.5" for="fn">First name</label>
            <input id="fn" name="first_name" type="text" class="w-full rounded-xl border border-black/10 bg-page px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-teal">
          </div>
          <div>
            <label class="block text-xs font-medium text-muted mb-1.5" for="ln">Last name</label>
            <input id="ln" name="last_name" type="text" class="w-full rounded-xl border border-black/10 bg-page px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-teal">
          </div>
        </div>
        <div>
          <label class="block text-xs font-medium text-muted mb-1.5" for="em">Email *</label>
          <input id="em" name="email" type="email" required class="w-full rounded-xl border border-black/10 bg-page px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-teal">
        </div>
        <div>
          <label class="block text-xs font-medium text-muted mb-1.5" for="msg">Message</label>
          <textarea id="msg" name="body" rows="5" class="w-full rounded-xl border border-black/10 bg-page px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-teal"></textarea>
        </div>
        <button type="submit" class="bg-ink text-white text-sm font-medium rounded-full px-6 py-3 hover:bg-black">Send</button>
      </form>
    </div>
  </div>
</section>
""" + FOOTER + END

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for name, html in pages.items():
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)
    print("wrote", name, len(html))
