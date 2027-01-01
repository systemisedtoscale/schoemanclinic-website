/**
 * The pages where the Meta pixel may load, once a visitor has agreed to advertising cookies.
 *
 * Meta's script always sends the address of the page it runs on, and on a clinic's website an address can
 * say something about a person's health. So this is a list of pages that are allowed, not of pages that are
 * barred: condition, treatment and service pages, the journal, and the pages registered patients see are
 * left out, and a new page stays out until it is added here. Never add a page whose address names a
 * condition or a treatment.
 */
const META_PIXEL_PAGES = new Set([
  "/",
  "/about/",
  "/book/",
  "/clinic/harley-street/",
  "/clinic/virtual-appointments/",
  "/clinic/wimbledon/",
  "/contact/",
  "/faqs/",
  "/methodology/",
  "/new-patients/",
  "/pricing/",
  "/specialists/",
  "/testimonials/",
  "/twelve-week-bridge/",
  "/womens-health-guide/",
  // Where the guide form sends people once their signup has gone through: the Lead is recorded here.
  "/womens-health-guide/joined/",
]);

export function allowsMetaPixel(path: string): boolean {
  return META_PIXEL_PAGES.has(path);
}
