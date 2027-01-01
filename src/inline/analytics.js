
	(function (window, document) {
		'use strict';

		var measurementId = "G-T3BD51P8Z2";
		var legacyMeasurementId = "G-1XD1QZMYBM";
		var tagManagerId = "GTM-5M9W4C66";
		// The clinic's own Meta pixel. It runs only on the pages listed in src/config/meta-pixel.ts.
		var facebookPixelId = "1813005196433455";
		var facebookAllowedHere = document.currentScript.getAttribute('data-meta-pixel') === 'allowed';
		var enquiryFormOrigin = 'https://api.leadconnectorhq.com';
		var enquiryFormSelector = 'iframe[data-form-id="Uj3kQ6TSEtqDtjFn30R6"]';
		var guideFormSelector = 'form[action="/api/guide-signup/"]';
		var guideJoinedPath = '/womens-health-guide/joined/';
		var guideSentKey = 'schoeman-guide-sent';
		var enabled = true;
		var isLeadConfirmation = false;
		var loaded = false;
		var facebookLoaded = false;
		var trackingReady = false;
		var analyticsGranted = false;
		var advertisingGranted = false;
		var enquiryLeadRecorded = false;

		window.dataLayer = window.dataLayer || [];
		window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
		window.gtag('consent', 'default', {
			analytics_storage: 'denied',
			ad_storage: 'denied',
			ad_user_data: 'denied',
			ad_personalization: 'denied',
			wait_for_update: 2000
		});

		function sendEvent(name, parameters, destinations) {
			if (!trackingReady || !analyticsGranted) return;

			(destinations || [measurementId]).forEach(function (destination) {
				var payload = Object.assign({}, parameters || {}, { send_to: destination });
				window.gtag('event', name, payload);
			});
		}

		function recordLeadConfirmation() {
			if (!isLeadConfirmation || !analyticsGranted) return;

			// The published legacy container listens for this data-layer event.
			window.dataLayer.push({ event: 'form_submit' });
			sendEvent('contact_form_submission', { method: 'website_enquiry' }, [measurementId]);
			sendEvent('generate_lead', { method: 'website_enquiry' }, [measurementId]);
		}

		function handleTagManagerReady() {
			trackingReady = true;
			recordLeadConfirmation();
		}

		window.schoemanLoadAnalytics = function () {
			if (loaded || !enabled) return;
			loaded = true;

			window.gtag('js', new Date());
			window.gtag('config', measurementId);

			var script = document.createElement('script');
			script.async = true;
			script.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(tagManagerId);
			script.addEventListener('load', handleTagManagerReady, { once: true });
			document.head.appendChild(script);
		};

		function schoemanLoadFacebookPixel() {
			if (!enabled || !facebookPixelId || !facebookAllowedHere) return;
			// A search address (/?s=...) holds what the visitor typed.
			if (/[?&]s=/.test(window.location.search)) return;
			if (facebookLoaded) {
				window.fbq('consent', 'grant');
				return;
			}
			facebookLoaded = true;

			if (!window.fbq) {
				window.fbq = function () {
					window.fbq.callMethod
						? window.fbq.callMethod.apply(window.fbq, arguments)
						: window.fbq.queue.push(arguments);
				};
				window.fbq.push = window.fbq;
				window.fbq.loaded = true;
				window.fbq.version = '2.0';
				window.fbq.disablePushState = true; // one PageView a page, whatever scripts do to the address
				window.fbq.queue = [];
				window._fbq = window.fbq;

				var script = document.createElement('script');
				script.async = true;
				script.src = 'https://connect.facebook.net/en_US/fbevents.js';
				document.head.appendChild(script);
			}

			// No automatic events: they read button text, form fields and page details. Nor does init get any
			// customer details (advanced matching). Only the events named in this file are sent, bare.
			window.fbq('set', 'autoConfig', false, facebookPixelId);
			window.fbq('init', facebookPixelId);
			window.fbq('track', 'PageView');
			recordGuideLead();
		}

		// The choice as stored now, in case it was withdrawn in another tab.
		function advertisingStillGranted() {
			return advertisingGranted && /(^|[;,\s=])advertisement:yes(,|;|$)/.test(document.cookie);
		}

		// Meta's standard Lead event, with no parameters: nothing about the person, the form or the page.
		function recordFacebookLead() {
			if (!facebookLoaded || !advertisingStillGranted()) return;
			window.fbq('track', 'Lead');
		}

		// The guide form is a normal form post that ends on the "joined" page. That page alone does not prove
		// a signup (it can be reloaded or bookmarked), so the form leaves a note for it, with consent only.
		function recordGuideLead() {
			if (window.location.pathname !== guideJoinedPath) return;
			try {
				if (!window.sessionStorage.getItem(guideSentKey)) return;
				window.sessionStorage.removeItem(guideSentKey);
			} catch (error) {
				return;
			}
			recordFacebookLead();
		}

		function forgetGuideForm() {
			try {
				window.sessionStorage.removeItem(guideSentKey);
			} catch (error) {
				// Storage is blocked, so there is nothing to forget.
			}
		}

		document.addEventListener('submit', function (event) {
			if (!event.target.matches || !event.target.matches(guideFormSelector)) return;
			if (!facebookLoaded || !advertisingStillGranted()) return;
			try {
				window.sessionStorage.setItem(guideSentKey, '1');
			} catch (error) {
				// Storage is blocked: this signup is not counted.
			}
		});

		// The enquiry form is LeadConnector's, in an iframe. Once an enquiry has been accepted it posts
		// ['set-sticky-contacts', 'embedded_iframe_...', ...] to the page, which LeadConnector's own embed
		// script reads as "lead collected". Only those two labels are looked at; the message's other parts
		// are never read or passed on.
		window.addEventListener('message', function (event) {
			if (enquiryLeadRecorded || event.origin !== enquiryFormOrigin || !Array.isArray(event.data)) return;
			if (event.data[0] !== 'set-sticky-contacts') return;
			if (String(event.data[1]).indexOf('embedded_iframe_') !== 0) return;

			var fromEnquiryForm = Array.prototype.some.call(
				document.querySelectorAll(enquiryFormSelector),
				function (frame) { return frame.contentWindow === event.source; }
			);
			if (!fromEnquiryForm) return;
			enquiryLeadRecorded = true;
			recordFacebookLead();
		});

		function clearFacebookStorage() {
			var labels = window.location.hostname.split('.');
			['_fbp', '_fbc'].forEach(function (name) {
				document.cookie = name + '=; Max-Age=0; path=/; SameSite=Lax';
				for (var i = 0; i < labels.length; i += 1) {
					document.cookie = name + '=; Max-Age=0; path=/; domain=.' + labels.slice(i).join('.') + '; SameSite=Lax';
				}
			});
			try {
				// Meta's script also keeps the last outside website the visitor came from.
				window.localStorage.removeItem('lastExternalReferrer');
				window.localStorage.removeItem('lastExternalReferrerTime');
			} catch (error) {
				// Storage is blocked, so there is nothing to clear.
			}
		}

		function stopFacebookPixel() {
			if (facebookLoaded) window.fbq('consent', 'revoke');
			clearFacebookStorage();
			forgetGuideForm();
		}

		function clearGoogleCookies() {
			document.cookie.split(';').forEach(function (part) {
				var name = part.split('=')[0].trim();
				if (
					name !== '_ga' &&
					name.indexOf('_ga_') !== 0 &&
					name.indexOf('_gcl_') !== 0
				) return;
				document.cookie = name + '=; Max-Age=0; path=/; SameSite=Lax';
				document.cookie = name + '=; Max-Age=0; path=/; domain=.' + window.location.hostname + '; SameSite=Lax';
			});
		}

		function applyCookieYesConsent() {
			var consent = typeof window.getCkyConsent === 'function'
				? window.getCkyConsent()
				: null;
			var categories = consent && consent.categories ? consent.categories : {};
			analyticsGranted = Boolean(
				consent &&
				consent.isUserActionCompleted &&
				categories.analytics
			);
			// People who answered the banner before it asked about advertising have no stored answer for it,
			// which reads as no.
			advertisingGranted = Boolean(
				consent &&
				consent.isUserActionCompleted &&
				categories.advertisement
			);

			window.gtag('consent', 'update', {
				analytics_storage: analyticsGranted ? 'granted' : 'denied',
				// The banner's advertising choice names Meta only, so Google's advertising signals stay off.
				ad_storage: 'denied',
				ad_user_data: 'denied',
				ad_personalization: 'denied'
			});

			if (analyticsGranted) {
				window.schoemanLoadAnalytics();
			} else if (loaded) {
				clearGoogleCookies();
			}

			if (advertisingGranted) {
				schoemanLoadFacebookPixel();
			} else if (consent) {
				stopFacebookPixel();
			}
		}

		document.addEventListener('click', function (event) {
			var link = event.target.closest && event.target.closest('a[href]');
			if (!link || !analyticsGranted || !trackingReady) return;

			var href = link.getAttribute('href') || '';
			if (href.indexOf('mailto:') === 0) {
				// GTM sends the same event to the legacy stream.
				sendEvent('email_button_click', { link_url: link.href }, [measurementId]);
				return;
			}

			if (href.indexOf('tel:') === 0) {
				// GTM sends the same event to the legacy stream.
				sendEvent('click_to_call', { link_url: link.href }, [measurementId]);
				return;
			}

			var url;
			try {
				url = new URL(link.href, window.location.href);
			} catch (error) {
				return;
			}

			var isCurrentBookingLink =
				url.origin === window.location.origin &&
				(/^\/book\/?$/.test(url.pathname) || /^\/appointments\/?$/.test(url.pathname));
			var isLegacyBookingLink = url.href.indexOf('https://questionnaire.semble.io/') === 0;

			if (isCurrentBookingLink) {
				sendEvent(
					'book_now_button_click',
					{ link_url: url.href },
					[measurementId, legacyMeasurementId]
				);
			} else if (isLegacyBookingLink) {
				// The legacy GTM trigger covers its own stream.
				sendEvent('book_now_button_click', { link_url: url.href }, [measurementId]);
			}
		});

		document.addEventListener('cookieyes_consent_update', applyCookieYesConsent);
		document.addEventListener('schoeman-consent-ready', applyCookieYesConsent);
		window.addEventListener('load', applyCookieYesConsent, { once: true });
	})(window, document);
	