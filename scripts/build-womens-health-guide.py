# Writes the three /womens-health-guide/ page files in src/data/pages/. Edit here, then run:
#   python3 -I scripts/build-womens-health-guide.py src/data/pages
import json, sys, html
OUT = sys.argv[1]
ORIGIN = "https://theschoemanclinic.com"
PATH = "/womens-health-guide/"
URL = ORIGIN + PATH
TITLE = "The Women's Health & Longevity Guide: 35 & Beyond | Schoeman Clinic"
DESC = "A free guide from Dr Gina Schoeman for women over 35: perimenopause, metabolism, sleep, heart, bone and brain health, and the tests worth discussing with your doctor."
TODAY = "2026-12-17"
BODY = "wp-singular page-template page-template-templates page wp-embed-responsive wp-theme-schoeman-clinic page-womens-health-guide"
H2 = 'font-serif text-[2rem] leading-[1.08] md:text-[2.6rem]'
P = 'tw:text-[1.02rem] tw:leading-[1.85] tw:text-muted-foreground'

CHAPTERS = [
  ("Longevity science", "What is healthspan?", "The biology of ageing in plain terms, and why strength, sleep, food, blood pressure and not smoking matter more than any single test or supplement."),
  ("Hormonal health", "Could it be perimenopause?", "How fluctuating hormones can affect sleep, mood, temperature, cycles and joints, often before periods stop, and what else can cause similar symptoms."),
  ("Metabolic health", "Why is my weight changing?", "Midlife changes in muscle, fat distribution, sleep and appetite, how insulin sensitivity is assessed, and a sustainable approach to food and training."),
  ("Brain and recovery", "Protect your cognitive future", "Brain fog, mood and sleep: the habits that support a steady circadian rhythm, and the signs that need a doctor's assessment."),
  ("Gut and immune health", "The gut is part of the picture", "What the microbiome can and cannot tell you, when bloating or bowel changes need investigating, and nutrition as the foundation."),
  ("Physical resilience", "Build the body you want at 80", "Why strength training at least twice a week matters, how menopause affects bone, and building balance and aerobic fitness at your own level."),
  ("Cardiovascular health", "Protect your heart early", "The factors behind heart risk, what a lipid profile can and cannot show, and the everyday steps that form the core of prevention."),
  ("Skin and hair", "Your skin is part of the story", "How hormones, nutrition and thyroid health can show in skin and hair, and why a pattern is worth discussing with your clinician."),
  ("Precision diagnostics", "What should I measure?", "Foundational and targeted blood tests, the newer longevity tools, and three questions to ask before any test."),
  ("Your personal plan", "Your healthspan checklist", "A short checklist to reflect, review and choose two achievable actions for the next 90 days."),
]

FAQ = [
  ("Who is the guide for?", "Women from their mid-thirties onwards who want to understand how hormones, metabolism, sleep, heart, bone and brain health connect, whether they have noticed changes or simply want to plan ahead."),
  ("Is the guide free?", "Yes. You can download it straight away, with no form to fill in."),
  ("Who wrote it?", "Dr Gina Schoeman, Founder and Medical Director of The Schoeman Clinic, with the clinic's team. Each chapter has evidence notes, and the sources are listed at the end."),
  ("Does the guide replace seeing a doctor?", "No. It is education, not a diagnosis or a prescription. It suggests questions to bring to your own doctor, and the symptoms that need prompt medical attention."),
  ("What is the women's health list?", "Emails from the clinic's doctors: a series of six over your first five weeks, then about once a month. Short, evidence-based notes on women's health and longevity, and first notice of talks and events. We ask you to confirm your email address first, and you can leave at any time."),
]

def faq_html():
    out = []
    for q, a in FAQ:
        out.append(f'''<div class="group border-t" style="border-color:color-mix(in oklab, var(--foreground) 12%, transparent)">
<button aria-expanded="false" class="flex w-full items-start justify-between gap-8 py-7 text-left transition-colors hover:text-[color:var(--bronze)] md:py-8" type="button">
<span class="font-serif text-[1.15rem] leading-[1.35] md:text-[1.35rem]">{html.escape(q)}</span>
<span aria-hidden="true" class="relative mt-2 inline-block h-[14px] w-[14px] shrink-0">
<span class="absolute left-0 top-1/2 block h-px w-full -translate-y-1/2" style="background:var(--bronze)"></span>
<span class="absolute left-1/2 top-0 block h-full w-px -translate-x-1/2 transition-transform duration-500" style="background:var(--bronze);transform:scaleY(1)"></span>
</span>
</button>
<div class="grid overflow-hidden transition-[grid-template-rows] duration-500 ease-[cubic-bezier(0.2,0.7,0.2,1)]" style="grid-template-rows:0fr">
<div class="min-h-0">
<div class="tsc-faq-answer pb-8 pl-0 pr-10 text-[0.98rem] leading-[1.85] text-[color:var(--muted-foreground)] md:text-[1.02rem]">
<p>{html.escape(a)}</p>
</div>
</div>
</div>
</div>''')
    return "\n".join(out)

def signup_form(heading_id, heading, lede):
    return f'''<section id="join" class="tw:bg-stone-warm tw:scroll-mt-24" aria-labelledby="{heading_id}">
<div class="tw:mx-auto tw:grid tw:max-w-[1440px] tw:grid-cols-1 tw:gap-12 tw:px-6 tw:py-24 tw:md:px-12 tw:md:py-32 tw:lg:grid-cols-12 tw:lg:gap-16">
<div class="tw:lg:col-span-6">
<div class="eyebrow tw:mb-6">The women's health list</div>
<h2 id="{heading_id}" class="{H2}">{heading}</h2>
<p class="{P} tw:mt-6">{lede}</p>
<ul class="tw:mt-8 tw:list-disc tw:space-y-3 tw:pl-5 tw:marker:text-bronze tw:text-[1rem] tw:leading-[1.7] tw:text-foreground">
<li>Six short, evidence-based notes from our doctors over your first five weeks, then about one a month</li>
<li>Clear answers to the questions women ask us most: hormones, sleep, weight and energy</li>
<li>First notice of talks, events and new services</li>
</ul>
</div>
<div class="tw:lg:col-span-6 tw:lg:self-center">
<!-- Posts to the website's own server (src/app/api/guide-signup/route.ts), which passes it to the clinic's
     GoHighLevel inbound webhook. Works without JavaScript. -->
<form method="post" action="/api/guide-signup/" class="tw:flex tw:flex-col tw:gap-5">
<div class="tw:flex tw:flex-col tw:gap-2">
<label for="{heading_id}-first-name" class="tw:text-[0.7rem] tw:font-medium tw:uppercase tw:tracking-[0.28em] tw:text-foreground">First name</label>
<input id="{heading_id}-first-name" name="first_name" type="text" autocomplete="given-name" required maxlength="80" class="tw:w-full tw:border tw:border-foreground/20 tw:bg-background tw:px-4 tw:py-3 tw:text-[1rem] tw:text-foreground tw:focus:border-bronze tw:focus:outline-none">
</div>
<div class="tw:flex tw:flex-col tw:gap-2">
<label for="{heading_id}-email" class="tw:text-[0.7rem] tw:font-medium tw:uppercase tw:tracking-[0.28em] tw:text-foreground">Email</label>
<input id="{heading_id}-email" name="email" type="email" autocomplete="email" required maxlength="254" class="tw:w-full tw:border tw:border-foreground/20 tw:bg-background tw:px-4 tw:py-3 tw:text-[1rem] tw:text-foreground tw:focus:border-bronze tw:focus:outline-none">
</div>
<div aria-hidden="true" class="tw:absolute tw:-left-[9999px] tw:h-px tw:w-px tw:overflow-hidden">
<label for="{heading_id}-website">Leave this empty</label>
<input id="{heading_id}-website" name="website" type="text" tabindex="-1" autocomplete="off">
</div>
<div><button type="submit" class="btn-luxe">Join the list</button></div>
<p class="tw:text-[0.85rem] tw:leading-[1.6] tw:text-muted-foreground">By joining, you agree to receive these emails from The Schoeman Clinic. No spam, and you can leave at any time with one click. See our <a href="/privacy/" class="tw:underline tw:hover:text-bronze">privacy policy</a>.</p>
</form>
</div>
</div>
</section>'''

def download_button(label="Download the free guide"):
    return f'<a class="btn-luxe" href="{{{{GUIDE_PDF_URL}}}}" target="_blank" rel="noopener">{label}</a>'

chapters_html = "\n".join(
    f'''<li class="tw:border-t tw:border-foreground/10 tw:py-7">
<div class="tw:text-[0.7rem] tw:font-medium tw:uppercase tw:tracking-[0.28em] tw:text-bronze">{html.escape(k)}</div>
<h3 class="tw:mt-2 tw:font-serif tw:text-[1.35rem] tw:leading-[1.3] tw:text-foreground">{html.escape(t)}</h3>
<p class="{P} tw:mt-2">{html.escape(d)}</p>
</li>''' for k, t, d in CHAPTERS)

main = f'''
<!-- The Women's Health & Longevity Guide: a free download (no form in front of it) and the women's health
     email list. The guide's chapters are summarised here in HTML so search engines and AI search can read
     them; the PDF address is {{{{GUIDE_PDF_URL}}}} (src/config/links.ts). The magazine's QR code points at /wh/,
     which redirects here (next.config.ts). -->
<section class="tw:bg-background">
<div class="tw:mx-auto tw:grid tw:max-w-[1440px] tw:grid-cols-1 tw:gap-12 tw:px-6 tw:pt-32 tw:pb-20 tw:md:px-12 tw:md:pt-40 tw:md:pb-28 tw:lg:grid-cols-12 tw:lg:items-center tw:lg:gap-16">
<div class="tw:lg:col-span-7">
<div class="eyebrow tw:mb-6">Free guide · Dr Gina Schoeman</div>
<h1 class="tsc-about-hero__title font-serif">The Women's Health &amp; Longevity Guide<br><span class="italic text-[color:var(--bronze)]">35 &amp; Beyond</span></h1>
<p class="tw:mt-8 tw:max-w-[36rem] tw:text-[1.1rem] tw:leading-[1.6] tw:font-semibold tw:text-foreground">Understand your hormones. Discover your metabolism. Invest in your future health.</p>
<p class="tsc-about-hero__lede">Many women find that despite eating well and exercising, their energy, sleep, concentration or body composition has changed. This guide, written by Dr Gina Schoeman, explains how hormones, metabolism, the brain, the gut, the heart and bone connect, and the practical steps that help you stay well for longer.</p>
<div class="tsc-about-hero__actions">{download_button()}<a class="btn-ghost-luxe" href="#join">Join the list</a></div>
<p class="tw:mt-6 tw:text-[0.85rem] tw:text-muted-foreground">Free PDF, 17 pages. No form to fill in.</p>
</div>
<figure class="tw:m-0 tw:w-full tw:max-w-[24rem] tw:lg:col-span-5 tw:lg:justify-self-end">
<a href="{{{{GUIDE_PDF_URL}}}}" target="_blank" rel="noopener" class="tw:block tw:overflow-hidden tw:border tw:border-foreground/10 tw:bg-stone-warm">
<img src="/wp-content/uploads/2026/12/womens-health-guide-cover.webp" width="800" height="1132" alt="Cover of The Women's Health and Longevity Guide: 35 and Beyond, by Dr Gina Schoeman, Founder and Medical Director of The Schoeman Clinic" class="tw:block tw:h-auto tw:w-full" decoding="async" fetchpriority="high">
</a>
<figcaption class="tw:mt-4 tw:text-[0.6rem] tw:uppercase tw:tracking-[0.32em] tw:text-muted-foreground"><a href="/specialists/gina/" class="tw:hover:text-bronze">Dr Gina Schoeman · Founder &amp; Medical Director</a></figcaption>
</figure>
</div>
</section>
<section class="tw:bg-secondary" aria-labelledby="who-it-is-for">
<div class="mx-auto grid max-w-[1440px] grid-cols-1 gap-14 px-6 py-24 md:grid-cols-12 md:gap-16 md:px-12 md:py-32">
<div class="md:col-span-4"><h2 id="who-it-is-for" class="{H2}">Feeling well and ageing well should go hand in hand</h2></div>
<div class="md:col-span-8">
<p class="{P}">Hormones are one part of a network that includes metabolism, immunity, digestion, the nervous system and the environment. Changes in midlife deserve attention, not dismissal, and they are best understood together rather than one symptom at a time.</p>
<p class="{P} tw:mt-6">The guide follows the clinic's four pillars: conventional medicine, hormone therapy, functional medicine and longevity medicine. Each chapter ends with one practical step, and the evidence behind it is listed at the end. Read the chapters that speak to you, then bring your questions to your doctor.</p>
<div class="tw:mt-10"><a class="btn-ghost-luxe" href="/methodology/">Our methodology</a></div>
</div>
</div>
</section>
<section class="tw:bg-background" aria-labelledby="inside-the-guide">
<div class="mx-auto grid max-w-[1440px] grid-cols-1 gap-14 px-6 py-24 md:grid-cols-12 md:gap-16 md:px-12 md:py-32">
<div class="md:col-span-4"><div class="eyebrow tw:mb-6">Inside the guide</div><h2 id="inside-the-guide" class="{H2}">Ten chapters, one whole-person view</h2>
<div class="tw:mt-10">{download_button("Download the guide")}</div></div>
<div class="md:col-span-8">
<ol class="tw:m-0 tw:list-none tw:p-0">
{chapters_html}
</ol>
</div>
</div>
</section>
<section class="tw:bg-ink tw:text-background" aria-labelledby="about-the-author">
<div class="tw:mx-auto tw:grid tw:max-w-[1440px] tw:grid-cols-1 tw:gap-14 tw:px-6 tw:py-24 tw:md:grid-cols-12 tw:md:gap-16 tw:md:px-12 tw:md:py-32">
<div class="tw:md:col-span-4"><div class="tw:mb-6 tw:text-[0.7rem] tw:font-medium tw:uppercase tw:tracking-[0.28em] tw:text-champagne">About the author</div><h2 id="about-the-author" class="font-serif text-[2rem] leading-[1.08] md:text-[2.6rem]">Dr Gina Schoeman</h2></div>
<div class="tw:md:col-span-8">
<p class="tw:text-[1.02rem] tw:leading-[1.85] tw:text-background/80">Dr Gina Schoeman is the Founder and Medical Director of The Schoeman Clinic on Harley Street and in Wimbledon, specialising in hormone, longevity and functional medicine. Her approach is to understand the individual in front of her, rather than treating a symptom in isolation.</p>
<p class="tw:text-[1.02rem] tw:leading-[1.85] tw:text-background/80 tw:mt-6">The guide was written with the clinic's team: Dr Sonia Tsukagoshi, Dr Nathan Curran and Dr Zia Knippenberg-Stratos, Longevity and Functional Medicine Specialists, and Cécile Vallée, Longevity and Functional Medicine Health Coach.</p>
<p class="tw:mt-6 tw:text-[0.85rem] tw:text-background/60">Medically reviewed by Dr Gina Schoeman · December 2026</p>
<div class="tw:mt-10"><a class="btn-ghost-luxe" href="/specialists/gina/">Meet Dr Schoeman</a></div>
</div>
</div>
</section>
{signup_form("join-the-list", "Women's health, from the clinic, in your inbox", "The guide is a starting point. Join the women's health list and our doctors will keep you up to date with what matters for your health from 35 onwards.")}
<section class="tw:bg-background" aria-labelledby="further-reading">
<div class="mx-auto grid max-w-[1440px] grid-cols-1 gap-14 px-6 py-24 md:grid-cols-12 md:gap-16 md:px-12 md:py-32">
<div class="md:col-span-4"><h2 id="further-reading" class="{H2}">Read more on our website</h2></div>
<div class="md:col-span-8">
<ul class="tw:m-0 tw:grid tw:list-none tw:grid-cols-1 tw:gap-4 tw:p-0 tw:sm:grid-cols-2">
<li><a href="/perimenopause/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Perimenopause</a></li>
<li><a href="/menopause/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Menopause</a></li>
<li><a href="/insulin-resistance/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Insulin resistance</a></li>
<li><a href="/sleep-disturbance/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Sleep disturbance</a></li>
<li><a href="/brain-health-longevity/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Brain health and longevity</a></li>
<li><a href="/diagnostics/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Diagnostics and blood tests</a></li>
<li><a href="/hormone-health/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Hormone health and optimisation</a></li>
<li><a href="/longevity/" class="tw:block tw:border-t tw:border-foreground/10 tw:py-4 tw:font-serif tw:text-[1.15rem] tw:hover:text-bronze">Longevity</a></li>
</ul>
</div>
</div>
</section>
<section class="tw:bg-secondary" aria-labelledby="questions">
<div class="mx-auto grid max-w-[1440px] grid-cols-1 gap-14 px-6 py-24 md:grid-cols-12 md:gap-16 md:px-12 md:py-32">
<div class="md:col-span-4"><h2 id="questions" class="{H2}">Questions about the guide</h2></div>
<div class="md:col-span-8" data-accordion>
{faq_html()}
</div>
</div>
</section>
<section class="tw:bg-background" aria-labelledby="next-chapter">
<div class="tw:mx-auto tw:max-w-[1440px] tw:px-6 tw:py-24 tw:md:px-12 tw:md:py-32">
<div class="eyebrow tw:mb-6">Your next chapter</div>
<h2 id="next-chapter" class="tsc-about-hero__title font-serif">Your hormones are only <span class="italic text-[color:var(--bronze)]">part of the story</span></h2>
<p class="tsc-about-hero__lede">Whether you are noticing changes in your health or want to take a more proactive approach to ageing, our patient office can help you explore whether our approach is right for you.</p>
<div class="tsc-about-hero__actions"><a class="btn-luxe" href="/book/">Book a discovery call</a>{download_button("Download the guide")}</div>
</div>
</section>
'''

graph = {"@context": "https://schema.org", "@graph": [
  {"@type": ["WebPage", "MedicalWebPage"], "@id": URL, "url": URL, "name": TITLE.split(" | ")[0], "description": DESC,
   "inLanguage": "en-GB", "isPartOf": {"@id": ORIGIN + "/#website"}, "datePublished": TODAY, "dateModified": TODAY, "lastReviewed": TODAY,
   "audience": {"@type": "PeopleAudience", "audienceType": "Women aged 35 and over"},
   "reviewedBy": {"@id": URL + "#author"}, "author": {"@id": URL + "#author"}, "about": [
     {"@type": "MedicalCondition", "name": "Perimenopause"}, {"@type": "MedicalCondition", "name": "Menopause"},
     {"@type": "MedicalCondition", "name": "Insulin resistance"}],
   "mainEntity": {"@id": URL + "#guide"}},
  {"@type": "Book", "@id": URL + "#guide", "name": "The Women's Health & Longevity Guide: 35 & Beyond", "bookFormat": "https://schema.org/EBook",
   "inLanguage": "en-GB", "numberOfPages": 17, "isAccessibleForFree": True, "author": {"@id": URL + "#author"},
   "publisher": {"@id": ORIGIN + "/#organization"}, "image": ORIGIN + "/wp-content/uploads/2026/12/womens-health-guide-cover.webp", "url": URL},
  {"@type": "Person", "@id": URL + "#author", "name": "Dr Gina Schoeman", "jobTitle": "Founder and Medical Director", "url": ORIGIN + "/specialists/gina/",
   "worksFor": {"@type": "MedicalClinic", "@id": ORIGIN + "/#organization", "name": "The Schoeman Clinic", "url": ORIGIN + "/"}},
  {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
    {"@type": "ListItem", "position": 2, "name": "Women's Health & Longevity Guide"}]}]}
faq = {"@context": "https://schema.org", "@type": "FAQPage", "@id": URL + "#faq", "url": URL,
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

def seo(path, title, desc, index=True, extra=()):
    u = ORIGIN + path
    tags = [{"tag": "meta", "attrs": {"name": "robots", "content": "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" if index else "noindex, nofollow"}},
            {"tag": "title", "attrs": {}, "text": title},
            {"tag": "meta", "attrs": {"name": "description", "content": desc}},
            {"tag": "link", "attrs": {"rel": "canonical", "href": u}},
            {"tag": "meta", "attrs": {"property": "og:locale", "content": "en_GB"}},
            {"tag": "meta", "attrs": {"property": "og:type", "content": "article"}},
            {"tag": "meta", "attrs": {"property": "og:title", "content": title}},
            {"tag": "meta", "attrs": {"property": "og:description", "content": desc}},
            {"tag": "meta", "attrs": {"property": "og:url", "content": u}},
            {"tag": "meta", "attrs": {"property": "og:site_name", "content": "The Schoeman Clinic"}}]
    if index:
        tags += [{"tag": "meta", "attrs": {"property": "article:modified_time", "content": TODAY + "T09:00:00+00:00"}},
                 {"tag": "meta", "attrs": {"property": "og:image", "content": ORIGIN + "/og/womens-health-guide.png"}},
                 {"tag": "meta", "attrs": {"property": "og:image:width", "content": "1200"}},
                 {"tag": "meta", "attrs": {"property": "og:image:height", "content": "630"}},
                 {"tag": "meta", "attrs": {"property": "og:image:type", "content": "image/png"}},
                 {"tag": "meta", "attrs": {"property": "og:image:alt", "content": "The Women's Health & Longevity Guide: 35 & Beyond"}},
                 {"tag": "meta", "attrs": {"name": "twitter:card", "content": "summary_large_image"}},
                 {"tag": "meta", "attrs": {"name": "twitter:image", "content": ORIGIN + "/og/womens-health-guide.png"}}]
    tags += list(extra)
    return tags

def page(path, body, title, desc, main_html, index=True, extra=(), scripts=()):
    return {"path": path, "lang": "en-GB", "bodyClass": body, "seo": seo(path, title, desc, index, extra),
            "wordpressStyles": [], "themeStyles": [], "scripts": list(scripts), "main": main_html}

pages = {
 "womens-health-guide.json": page(PATH, BODY, TITLE, DESC, main, True,
     [{"tag": "script", "attrs": {"type": "application/ld+json"}, "text": json.dumps(graph, ensure_ascii=False, separators=(",", ":"))},
      {"tag": "script", "attrs": {"type": "application/ld+json"}, "text": json.dumps(faq, ensure_ascii=False, separators=(",", ":"))}], ["faq"]),
}

def simple(path, slugclass, title, desc, h1, accent, paras, actions):
    ps = "\n".join(f'<p class="tsc-about-hero__lede">{p}</p>' for p in paras)
    m = f'''
<!-- {html.escape(desc)} noindex, not in the sitemap or navigation. -->
<section class="tw:bg-background">
<div class="tw:mx-auto tw:max-w-[1440px] tw:px-6 tw:pt-32 tw:pb-24 tw:md:px-12 tw:md:pt-40 tw:md:pb-32">
<div class="eyebrow tw:mb-6">The women's health list</div>
<h1 class="tsc-about-hero__title font-serif">{h1} <span class="italic text-[color:var(--bronze)]">{accent}</span></h1>
{ps}
<div class="tsc-about-hero__actions">{actions}</div>
</div>
</section>
'''
    return page(path, BODY.replace("page-womens-health-guide", slugclass), title, desc, m, False)

pages["womens-health-guide__joined.json"] = simple("/womens-health-guide/joined/", "page-womens-health-guide-joined",
  "Please check your inbox | Schoeman Clinic", "Where the women's health list signup goes once someone has joined.",
  "Thank you,", "please check your inbox",
  ["We have sent you an email to confirm your address. Please click the button in it, and your welcome email will follow. If it has not arrived in a few minutes, please check your spam or promotions folder.",
   "In the meantime, the Women's Health &amp; Longevity Guide is yours to read."],
  download_button("Download the guide") + '<a class="btn-ghost-luxe" href="/womens-health-guide/">Back to the guide</a>')
pages["womens-health-guide__confirmed.json"] = simple("/womens-health-guide/confirmed/", "page-womens-health-guide-confirmed",
  "You are on the list | Schoeman Clinic", "Where the confirmation button in the women's health list email leads.",
  "Thank you,", "you are on the list",
  ["Your place on the women's health list is confirmed. Your welcome email is on its way, then six short notes follow over your first five weeks, and after that about one a month: one subject at a time, explained clearly, from hormones and sleep to metabolism and the markers worth knowing.",
   "You can leave at any time, with the link at the foot of every email."],
  download_button("Download the guide") + '<a class="btn-ghost-luxe" href="/journal/">Read the journal</a>')
pages["womens-health-guide__not-sent.json"] = simple("/womens-health-guide/not-sent/", "page-womens-health-guide-not-sent",
  "Please try again | Schoeman Clinic", "Where the women's health list signup goes if it could not be sent.",
  "Sorry,", "that did not go through",
  ["We could not add you to the list just now. Please check your email address and try again, or email us at <a href=\"mailto:info@theschoemanclinic.com\" class=\"tw:underline\">info@theschoemanclinic.com</a>.",
   "The guide itself is free to download, with no form to fill in."],
  '<a class="btn-luxe" href="/womens-health-guide/#join">Try again</a>' + download_button("Download the guide"))

for name, d in pages.items():
    with open(f"{OUT}/{name}", "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2); f.write("\n")
print("written", list(pages))
