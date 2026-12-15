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
 * Where the twelve-week bridge's "Start your 12 weeks" buttons go. PROVISIONAL: the contact strip at the
 * foot of its own page (WhatsApp, email, phone). Point it at the Clinic Hub booking-with-payment page
 * once that exists; the page's JSON writes {{BRIDGE_BOOKING_URL}} and picks this up.
 */
export const BRIDGE_BOOKING_URL = "#enquiry";
