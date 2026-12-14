import type { LandingOptions } from "@/lib/pages";

/**
 * The header of a campaign landing page: the logo and the page's own call to action, without the site
 * navigation, search or menu, so the page leads to one action. Same bar as the site header.
 */
export function LandingHeader({ cta }: LandingOptions) {
  return (
    <header className="fixed top-0 inset-x-0 z-[80] isolate text-foreground">
      <div
        className="relative"
        style={{
          background: "color-mix(in oklab, var(--background) 94%, transparent)",
          backdropFilter: "blur(28px) saturate(1.25)",
          borderBottom: "1px solid color-mix(in oklab, var(--foreground) 8%, transparent)",
          boxShadow: "0 10px 38px color-mix(in oklab, var(--foreground) 5%, transparent)",
        }}
      >
        <div
          className="mx-auto flex max-w-[1440px] items-center justify-between gap-4 px-6 md:px-12"
          style={{ paddingTop: "1.4rem", paddingBottom: "1.4rem" }}
        >
          <a href="/" className="flex shrink-0 items-center" aria-label="The Schoeman Clinic home">
            <img
              src="/wp-content/themes/schoeman-clinic/assets/Logo.avif"
              alt="The Schoeman Clinic"
              className="w-auto"
              style={{ height: "3.2rem" }}
            />
          </a>
          <a
            href={cta.href}
            className="group relative inline-flex items-center overflow-hidden whitespace-nowrap border px-5 py-3 md:px-6 md:py-3.5 text-[0.65rem] uppercase tracking-[0.28em]"
            style={{ borderColor: "color-mix(in oklab, var(--foreground) 55%, transparent)" }}
          >
            <span
              aria-hidden="true"
              className="absolute inset-0 -translate-y-full transition-transform duration-[700ms] ease-[cubic-bezier(0.7,0,0.15,1)] group-hover:translate-y-0"
              style={{ background: "var(--bronze)" }}
            ></span>
            <span className="relative z-10 transition-colors duration-500 group-hover:text-[color:var(--background)]">
              {cta.label}
            </span>
          </a>
        </div>
      </div>
    </header>
  );
}
