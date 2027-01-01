import { allowsMetaPixel } from "@/config/meta-pixel";
import { inline } from "@/lib/inline";

/**
 * Google Tag Manager, GA4 and the Meta pixel. Nothing loads until the visitor accepts analytics (Google) or
 * advertising (Meta) in the cookie banner (src/inline/analytics.js listens for CookieYes consent).
 *
 * The Meta pixel also needs the page to be on the list in config/meta-pixel.ts. The other pages tell the
 * browser to pass on only the site's address, not the page's, when a link is followed: Meta's script sends
 * the previous page's address too, so a condition page would otherwise show up from the next page.
 */
export function Analytics({ path }: { path: string }) {
  const metaPixel = allowsMetaPixel(path);
  return (
    <>
      {!metaPixel && <meta name="referrer" content="strict-origin" />}
      <script
        id="schoeman-analytics"
        data-meta-pixel={metaPixel ? "allowed" : undefined}
        dangerouslySetInnerHTML={{ __html: inline("analytics.js") }}
      />
    </>
  );
}
