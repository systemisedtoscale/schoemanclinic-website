/**
 * Links that may change: the patient portal and the booking systems. Change them here only.
 * The portal moves to the clinic's own domain (for example portal.theschoemanclinic.com) later.
 */
/**
 * The Patient Portal and Repeat Prescription links show only when this is true. Off until Clinic Hub
 * opens to patients (Dr Schoeman, 15 December 2026): until then the site shows neither link.
 */
export const PORTAL_LINKS_LIVE = false;

export const PORTAL_LOGIN_URL = "https://schoemanclinic.systemizedtoscale.com/login";

/**
 * Where existing patients request a repeat prescription: the clinic's Typeform for now. Point it at the
 * portal (PORTAL_LOGIN_URL) once the portal takes repeat prescription requests.
 */
export const REPEAT_PRESCRIPTION_URL = "https://form.typeform.com/to/Q98AOXB0";

/**
 * Where the twelve-week bridge's "Start your 12 weeks" buttons go: Clinic Hub makes a fresh £445 Stripe
 * payment page there and sends the visitor to it; after paying they come back to
 * /twelve-week-bridge/thank-you/. If Stripe cannot be reached, Clinic Hub sends them to this page's
 * contact strip instead. Change the host when the portal moves to the clinic's own domain.
 */
export const BRIDGE_BOOKING_URL = "https://schoemanclinic.systemizedtoscale.com/pay/twelve-week-bridge";

/**
 * The Women's Health & Longevity Guide (PDF), hosted in GoHighLevel's media library. Free to download
 * from /womens-health-guide/, with no form in front of it. Replace this address when Dr Schoeman's edited
 * edition is uploaded.
 */
export const GUIDE_PDF_URL = "https://files.leadconnectorhq.com/file/6b24142ef58d5b79e4fe898a/schoeman-longevity-guide-womens-health.pdf";
