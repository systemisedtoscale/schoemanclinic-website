# Women's Health magazine: QR code

The QR code goes to `https://theschoemanclinic.com/wh/`, which redirects to `/womens-health-guide/` with
tracking tags (`utm_source=womens-health-magazine`, `utm_medium=print`, `utm_campaign=womens-health-guide`),
so the clinic can count readers who arrive from the magazine. The redirect is in `next.config.ts`; it is
temporary (307), so the printed code can be pointed somewhere else later without reprinting.

- `qr-womens-health-guide.svg`: vector, for the magazine's designer (preferred).
- `qr-womens-health-guide.png`: 2400 × 2400 pixels, if they need a bitmap.

Colour: the clinic's near-black `#171310` on white. Error correction level M, with the standard white border
(quiet zone) included: keep it when placing the code.

**Print size:** at least 2 cm × 2 cm, ideally 2.5 to 3 cm. Do not place it over a photo or a coloured
background, and do not recolour it in a light shade.

**Before it prints:** the code only works once `theschoemanclinic.com` points at the new website (the DNS
change in GoDaddy). Scan it on a phone to check.
