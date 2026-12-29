# Black Estate Sales

Static site for blackestatesales.com. Deployed by Netlify from `main`.

- City signups go to the Supabase table `sale_alert_signups`.
- Family help requests go to `estate_help_requests`.
- `index.html`, `site.css` and `site.js` are edited by hand.
- The city pages, `family-help.html` and `sitemap.xml` are written by `python3 scripts/build_pages.py`. Edit that script, not the pages.
- City pages never list sales. Sales go in the paid weekly list on Substack.
