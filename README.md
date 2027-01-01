# The Schoeman Clinic website

A rebuild of https://theschoemanclinic.com in Next.js (App Router, React, TypeScript), made from the live WordPress site's own markup, styles and scripts. Every page keeps its address, text, links, images, animations and SEO tags, and is pre-rendered as static HTML. A **Patient Portal** link to Clinic Hub is built in but hidden, with the Repeat Prescription link, until the portal opens to patients (`PORTAL_LINKS_LIVE` in `src/config/links.ts`).

## How it is built

| Path | What |
|---|---|
| `src/app/[[...slug]]/layout.tsx`, `page.tsx` | One static page per file in `src/data/pages`, at the live site's address (trailing slashes kept). The root layout sits under the catch-all route because each page brings its own `<head>` and `<body>` classes. |
| `src/app/global-not-found.tsx` | The 404 page, for every unknown address. |
| `src/app/sitemap.ts`, `public/robots.txt`, `next.config.ts` | Sitemap, robots file, and redirects from old WordPress addresses. |
| `src/components/PageDocument.tsx` | Puts a page together: its `<head>`, and the shell every page shares around its content. |
| `src/components/layout/` | `Header`, `Footer`, `MobileMenu`, `SearchOverlay`, `VideoModal`, `Preloader` (home page only), and `LandingHeader`: campaign pages whose JSON sets `"landing": {"cta": {"label", "href"}}` get the logo and that one button at the top instead of the site navigation, search and menu. |
| `src/components/head/` | Favicons, the page's SEO tags, analytics, and the WordPress and theme stylesheets. |
| `src/components/cookies/CookieConsent.tsx` | The CookieYes banner's settings, styles and template. |
| `src/components/scripts/` | `ThemeScripts` loads the cookie banner script, `site.js` and the page's own scripts. `SearchCatalog` is the list the search suggests from. |
| `src/data/pages/<slug>.json` | Each page: its SEO tags, which WordPress and theme styles and scripts it loads, and the markup of its `<main>`. |
| `src/data/search-catalog.json` | The pages and text the search dialog suggests. |
| `src/inline/` | Scripts and styles printed inline in the `<head>`, as WordPress printed them, apart from `analytics.js` and the cookie banner, which are edited here. |
| `src/config/meta-pixel.ts` | The pages where the Meta pixel may load, after advertising consent. Condition, treatment and journal pages are left out on purpose. |
| `src/config/links.ts` | The portal login address. Change it here when the portal moves to the clinic's domain. |
| `src/config/prices.ts` | Prices quoted in page copy. Page JSON writes `{{BRIDGE_PRICE}}` (or `{{BRIDGE_BOOKING_URL}}` from `links.ts`) and `src/lib/pages.ts` fills it in, so each value lives in one place; an unknown name fails the build. |
| `src/styles/tailwind.css` | Tailwind CSS v4 for new markup, with the `tw:` prefix (see below). |
| `public/wp-content/` | The theme's `site.css`, `custom.css`, `site.js` and page scripts, fonts and media, byte for byte as on the live site. |

The live theme is a frozen Tailwind build (`site.css`) plus hand-written CSS (`custom.css`) and vanilla scripts, so those are served as they are, and only the classes the old site used exist in them.

New markup uses Tailwind CSS v4, compiled here (`src/styles/tailwind.css`, `postcss.config.mjs`) with the `tw:` prefix: `tw:flex`, `tw:md:grid-cols-12`, `tw:text-bronze`. The prefix keeps it apart from the frozen build, and it adds utilities only (no preflight), so the migrated pages do not change. Colours and fonts are the theme's own variables (`bronze`, `foreground`, `muted-foreground`, `stone-warm`, `font-serif`…). It reads classes from `src/data/pages`, `src/components` and `src/app`.

### The theme scripts and React

`site.js` and the cookie banner change the page's markup (they add the footer accordions, the custom selects, the banner). They run from `ThemeScripts` once React has hydrated the page: run any earlier, and React finds markup it did not render and replaces the page. Links are plain `<a>` tags, so every page is a full page load, as on the live site.

### Analytics, the Meta pixel and consent

`src/inline/analytics.js` loads Google Analytics after analytics consent and the clinic's Meta pixel after advertising consent, never before. The pixel sends `PageView`, and a bare `Lead` when the enquiry form or the women's health guide form succeeds: no names, form content or other parameters, and Meta's automatic events are off. Meta still receives the page's address, so the pixel runs only on the pages in `src/config/meta-pixel.ts`; the other pages set a `strict-origin` referrer so their address does not reach Meta from the next page either.

A category in `src/inline/cookie-law-info-config.js` gets a switch in the preferences panel only if it lists at least one cookie.

## Commands

```bash
pnpm install
pnpm dev            # local site on http://localhost:3000
pnpm build          # static pages in .next/
pnpm start          # serve the build
pnpm typecheck
pnpm format         # Prettier
```

Checking the site against the live one (with `pnpm build && pnpm start -p 4329` running):

```bash
node scripts/compare-text.mjs   # every page's title, text and links against the download
node scripts/check-runtime.mjs  # every page in a browser: no console or hydration errors, banner, menu, footer
node scripts/serve-reference.mjs 4330   # the downloaded pages, served locally
node scripts/compare.mjs http://127.0.0.1:4329   # screenshots at 1440, 1024, 768 and 390px; report in compare/report.html
```

`compare.mjs` checks against the downloaded copy by default, because the live server blocks repeated full-page loads from one address. The first time, install its browser with `npx playwright install chromium`.

Downloading the live site again:

```bash
pnpm mirror                 # pages to scrape/raw, files to public/
node scripts/extract.mjs    # rebuild src/data/pages from scrape/raw (overwrites edits made there)
```

## What differs from the live site

- **Patient Portal**: a labelled button beside search in the header (an icon on phones), and links in the Patients menu, the mobile menu and the footer. All go to `PORTAL_LOGIN_URL`. Hidden, with Repeat Prescription, while `PORTAL_LINKS_LIVE` in `src/config/links.ts` is false (until Clinic Hub opens to patients).
- **Navigation** (`src/config/navigation.ts`, shared by the header's mega menu and the mobile menu): Approach and The Clinic are one "About" menu; Conditions comes before Services; a new "Patients" menu gathers New Patients, Pricing, FAQs, Book a Follow-up, Repeat Prescription and Patient Portal; "Journal" reads "Insights" (the address stays `/journal/`, the listing's title is "Insights & Research"). The footer's columns follow the same groups. Repeat Prescription goes to the Typeform until the portal takes those requests (`REPEAT_PRESCRIPTION_URL` in `src/config/links.ts`). `compare-text.mjs` reports these menu links as differences on every page.
- **Share images**: each page has its own 1200×630 PNG (`/og/<page>.png`), made at build time by `src/app/og/[...slug]/route.tsx` from the page's title, in the site's type (Cormorant Garamond and Inter, from `@fontsource`) and colours. `src/lib/og.ts` puts it in the page's `og:image` and `twitter:image` in place of WordPress's shared WebP. The URLs use the production domain, so link previews only work once the site is live there.
- **SEO fixes**: the Insights listing's pages 2 and 3 have their own titles; three titles over 60 characters were shortened, and descriptions that WordPress had cut off mid-sentence with "…" were rewritten to under 155; the sitemap gives each page's last-modified date.
- **Styles for the additions** are in `src/styles/site-additions.css`: the theme's Tailwind build is frozen, so only the classes the live site used exist.
- **No WordPress**: feeds, the REST API, oEmbed and admin are gone. Old sitemap and feed addresses redirect.
- **Cookie banner**: the CookieYes (Cookie Law Info) plugin's front end is kept as it is (GPL), so the banner, preferences and revisit button look and behave the same, and analytics still load only after consent. It makes no calls to WordPress.
- **Diagnostics page**: a stray `</div>` in the live markup closed the page's `<main>` early; it is fixed here (see `FIXES` in `scripts/extract.mjs`).

## Editing content

Page content lives in `src/data/pages/*.json`: the SEO tags and the markup of `<main>`. Small text changes can be made there. To add a journal article, copy an existing article's JSON, change the path, SEO tags and markup, and add a card for it on `journal.json` and the home page. The header, footer and menus are React components in `src/components/layout`.

Next steps: turn the page sections into React components with Tailwind compiled from source, and move journal articles into MDX.

## The twelve-week bridge (not published yet)

`/twelve-week-bridge/` is the campaign page for Cécile Vallée's coaching programme, built from Gina's copy. Until Gina approves it:

- it is `noindex, nofollow`, so it stays out of the sitemap; it is not in the site search (`search-catalog.json`), `llms.txt` or the navigation;
- its share image tags are written in its JSON, because `lib/og.ts` only adds them to indexed pages.

To publish: set `robots` to `index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1`, remove the hand-written `og:image*` and `twitter:image` tags (the generated ones take over), and add the page to the search catalogue.

Settled in December 2026: the price (`BRIDGE_PRICE`, £445), Cécile's portrait and films, and the booking link (`BRIDGE_BOOKING_URL`: Clinic Hub makes the Stripe payment page and returns the payer to `/twelve-week-bridge/thank-you/`). Still open: Gina's approval of the medical wording, the cancellation and refund policy, and the empty price cells in the table.

## Deploying

Vercel, as a Next.js project (build `pnpm build`). `vercel.json` sets the framework to Next.js, because the Vercel project was first set up for the Astro build (output `dist`); once this is on `main`, set the project's Framework Preset to Next.js and clear any Output Directory override in Project Settings → Build and Deployment. Vercel Web Analytics and Speed Insights are in the page (`PageDocument`); turn both on in the project's Analytics and Speed Insights tabs on Vercel, or they collect nothing. They use no cookies, so they run without consent, unlike Google Analytics and the Meta pixel. Point `theschoemanclinic.com` at it only when the clinic is ready to switch off WordPress. Third-party forms (LeadConnector), bookings (LeadConnector, Semble), Typeform and Google Maps are embedded with their original IDs.

## Missing assets

None: every file the pages reference was downloaded (`scrape/missing-assets.txt` is empty).

## Search and AI search

- December 2026: titles and descriptions on Hormone Health (the hormone clinic page, for "hormone clinic London" and "hormonal imbalance treatment"), Hormonal Health (the list of conditions, so the two no longer compete), Brain Health (qEEG brain mapping in London), Bloating & IBS (specialist in London), and the Neurological and Digestive lists. The Neurological list names "qEEG brain mapping".
- `public/llms.txt`: a plain summary of the clinic, its locations and its main pages, for AI search engines.
