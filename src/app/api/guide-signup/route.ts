import { NextResponse, type NextRequest } from "next/server";

/**
 * The women's health list signup on /womens-health-guide/ posts here. It checks the form, then passes the
 * person's first name and email to the clinic's GoHighLevel inbound webhook, whose address stays on the
 * server (GHL_GUIDE_WEBHOOK_URL in Vercel) and never appears in the page. GoHighLevel's workflow creates
 * or finds the contact and asks the person to confirm by email (double opt-in) before anything else is sent.
 *
 * Works without JavaScript: the form posts normally and the visitor is sent on to a thank-you page, or to
 * a "please try again" page if anything goes wrong. A hidden field that people leave empty catches most
 * automated submissions; those are sent to the thank-you page and quietly dropped.
 */

const JOINED = "/womens-health-guide/joined/";
const CONSENT_VERSION = "2026-12-17";
const NOT_SENT = "/womens-health-guide/not-sent/";
const EMAIL = /^[^\s@<>()[\]\\,;:"]{1,64}@[^\s@<>()[\]\\,;:"]{1,250}\.[A-Za-z]{2,}$/;
/** The only host a GoHighLevel inbound webhook lives on. */
const WEBHOOK = /^https:\/\/services\.leadconnectorhq\.com\/hooks\/[A-Za-z0-9/_-]{10,300}$/;

function go(request: NextRequest, path: string) {
  return NextResponse.redirect(new URL(path, request.nextUrl.origin), 303);
}

function field(form: FormData, name: string): string {
  const value = form.get(name);
  return typeof value === "string" ? value.trim() : "";
}

export async function POST(request: NextRequest) {
  // Only the site's own pages may post here. Browsers always send Origin with a form post.
  if (request.headers.get("origin") !== request.nextUrl.origin) return new NextResponse(null, { status: 403 });

  let form: FormData;
  try {
    form = await request.formData();
  } catch {
    return go(request, NOT_SENT);
  }
  if (field(form, "website")) return go(request, JOINED);

  const firstName = field(form, "first_name").replace(/\s+/g, " ");
  const email = field(form, "email").toLowerCase();
  if (!firstName || firstName.length > 80 || /[<>{}]/.test(firstName) || email.length > 254 || !EMAIL.test(email)) {
    return go(request, NOT_SENT);
  }

  const webhook = (process.env.GHL_GUIDE_WEBHOOK_URL ?? "").trim();
  if (!WEBHOOK.test(webhook)) {
    console.error("Guide signup: GHL_GUIDE_WEBHOOK_URL is missing or not a GoHighLevel inbound webhook.");
    return go(request, NOT_SENT);
  }

  try {
    const response = await fetch(webhook, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        first_name: firstName,
        email,
        source: "womens-health-guide",
        list: "womens-health-list",
        consent: "Joined the women's health list on theschoemanclinic.com/womens-health-guide/",
        consent_at: new Date().toISOString(),
        // The date of the signup wording on the page; change it whenever that wording changes.
        consent_version: CONSENT_VERSION,
      }),
      signal: AbortSignal.timeout(8000),
      cache: "no-store",
    });
    if (!response.ok) {
      console.error(`Guide signup: GoHighLevel answered ${response.status}.`);
      return go(request, NOT_SENT);
    }
  } catch {
    console.error("Guide signup: GoHighLevel could not be reached.");
    return go(request, NOT_SENT);
  }
  return go(request, JOINED);
}
