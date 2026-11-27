"""Known data types and services used to build the policy.

The catalog keeps the generated text honest: a policy only mentions the data
types and services the owner selected during the interview.
"""

DATA_TYPES = {
    "newsletter_email": {
        "label": "Newsletter sign-up",
        "collect": "your email address and the date you subscribed",
        "use": "send the newsletter you asked for and manage your subscription",
        "retention": "until you unsubscribe or ask us to delete it",
    },
    "contact_form": {
        "label": "Contact form",
        "collect": "your name, email address, and the message you send",
        "use": "reply to your question or request",
        "retention": "for as long as needed to answer you, then for a short records period",
    },
    "server_logs": {
        "label": "Server and hosting logs",
        "collect": "your IP address, browser type, the page you requested, and the time of the request",
        "use": "keep the site secure and diagnose technical problems",
        "retention": "for a short period set by the hosting provider",
    },
    "analytics": {
        "label": "Privacy-friendly analytics",
        "collect": "aggregated page views and basic device information",
        "use": "understand which pages are useful and improve the site",
        "retention": "in aggregated or anonymised form",
    },
    "cookies": {
        "label": "Cookies",
        "collect": "small files stored by your browser, described in the cookies section",
        "use": "remember settings and keep the site working",
        "retention": "for the lifetime of each cookie",
    },
    "purchases": {
        "label": "Purchases",
        "collect": "your name, email address, order details, and the last four digits of your payment card; full card details are handled by the payment provider",
        "use": "deliver your purchase, provide support, and meet tax and accounting duties",
        "retention": "for as long as tax and accounting rules require",
    },
    "comments": {
        "label": "Comments",
        "collect": "your name, email address, and the comment you post",
        "use": "display and moderate comments",
        "retention": "until you ask us to remove the comment or we close the site",
    },
    "accounts": {
        "label": "User accounts",
        "collect": "your name, email address, and login details",
        "use": "create and secure your account and provide the service",
        "retention": "until you close your account or ask us to delete it",
    },
    "surveys": {
        "label": "Surveys and feedback",
        "collect": "your answers and any contact details you choose to share",
        "use": "understand readers and improve our work",
        "retention": "until the survey results are summarised",
    },
    "affiliate": {
        "label": "Affiliate links",
        "collect": "a referral code that tells the seller which site sent you",
        "use": "track commissions when you buy through a link",
        "retention": "as set by the affiliate network",
    },
}

SERVICES = {
    "github_pages": {
        "label": "GitHub Pages",
        "purpose": "website hosting",
        "note": "GitHub may keep standard server logs, including IP addresses, when it serves the site.",
    },
    "netlify": {
        "label": "Netlify",
        "purpose": "website hosting and form handling",
        "note": "Netlify may keep standard server logs and form submissions on its systems.",
    },
    "cloudflare_pages": {
        "label": "Cloudflare Pages",
        "purpose": "website hosting and content delivery",
        "note": "Cloudflare may keep standard server logs as part of serving and protecting the site.",
    },
    "buttondown": {
        "label": "Buttondown",
        "purpose": "email newsletter",
        "note": "Buttondown stores subscriber email addresses and subscription status on its systems.",
    },
    "mailchimp": {
        "label": "Mailchimp",
        "purpose": "email newsletter",
        "note": "Mailchimp stores subscriber email addresses and may record whether emails were opened.",
    },
    "convertkit": {
        "label": "Kit (formerly ConvertKit)",
        "purpose": "email newsletter",
        "note": "Kit stores subscriber email addresses and may record whether emails were opened.",
    },
    "substack": {
        "label": "Substack",
        "purpose": "newsletter and subscriptions",
        "note": "Substack stores subscriber details and handles any paid subscriptions on its platform.",
    },
    "gumroad": {
        "label": "Gumroad",
        "purpose": "digital product sales",
        "note": "Gumroad handles checkout and payment details and shares order information with the seller.",
    },
    "stripe": {
        "label": "Stripe",
        "purpose": "payment processing",
        "note": "Stripe processes card payments and shares limited order information with the seller.",
    },
    "payhip": {
        "label": "Payhip",
        "purpose": "digital product sales",
        "note": "Payhip handles checkout and payment details and shares order information with the seller.",
    },
    "lemon_squeezy": {
        "label": "Lemon Squeezy",
        "purpose": "digital product sales and payment processing",
        "note": "Lemon Squeezy handles checkout, payment, and tax details for digital sales.",
    },
    "google_analytics": {
        "label": "Google Analytics",
        "purpose": "website analytics",
        "note": "Google Analytics uses cookies and collects usage data; your settings there control retention.",
    },
    "plausible": {
        "label": "Plausible Analytics",
        "purpose": "privacy-friendly website analytics",
        "note": "Plausible reports aggregated usage without building individual profiles.",
    },
    "formspree": {
        "label": "Formspree",
        "purpose": "contact form handling",
        "note": "Formspree receives form submissions and forwards them to the site owner.",
    },
    "google_forms": {
        "label": "Google Forms",
        "purpose": "forms and surveys",
        "note": "Google stores form responses on its systems.",
    },
    "disqus": {
        "label": "Disqus",
        "purpose": "comments",
        "note": "Disqus hosts comments and may use cookies or ads on its platform.",
    },
    "bookfunnel": {
        "label": "BookFunnel",
        "purpose": "ebook delivery and reader magnets",
        "note": "BookFunnel stores reader email addresses and delivery records.",
    },
    "amazon_associates": {
        "label": "Amazon Associates",
        "purpose": "affiliate links",
        "note": "Amazon uses a referral tag to attribute purchases made through affiliate links.",
    },
    "youtube": {
        "label": "YouTube",
        "purpose": "embedded video",
        "note": "YouTube may set cookies and collect usage data when a video is embedded.",
    },
}

PAYMENT_SERVICES = {"gumroad", "stripe", "payhip", "lemon_squeezy"}

PRODUCT_TYPES = {
    "ebook": "ebooks",
    "paperback": "print books",
    "course": "online courses",
    "template": "digital templates",
    "consulting": "consulting and editing services",
    "physical": "physical goods",
}

RIGHTS_REGIONS = {
    "gdpr": "the European Economic Area, the United Kingdom, or Switzerland (GDPR and UK GDPR)",
    "ccpa": "California (CCPA and CPRA)",
    "other_us": "other United States state privacy laws",
    "other": "another country or region with its own privacy rules",
}
