(() => {
  const SUPABASE_URL = "https://deeuvcgppbyxflvrelzy.supabase.co";
  const SUPABASE_KEY = "sb_publishable_xySGLwiTEcmqO2vUInkWDA_cbxeFccW";
  const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

  const insert = (table, row) => fetch(`${SUPABASE_URL}/rest/v1/${table}`, {
    method: "POST",
    headers: { apikey: SUPABASE_KEY, Authorization: `Bearer ${SUPABASE_KEY}`, "Content-Type": "application/json", Prefer: "return=minimal" },
    body: JSON.stringify(row),
  });
  const clean = (v) => v.trim().replace(/\s+/g, " ");
  const say = (msg, text, color) => { msg.style.color = color || ""; msg.textContent = text; };
  const ERR = "#B3261E", OK = "#1F3FBF";

  // City signup, then on to Substack
  const alertForm = document.getElementById("alertForm");
  if (alertForm) {
    const msg = document.getElementById("alertMsg");
    const btn = alertForm.querySelector("button");
    alertForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const email = alertForm.email.value.trim();
      const city = clean(alertForm.city.value);
      if (alertForm.company.value) return;
      if (!EMAIL.test(email)) { say(msg, "Please enter a valid email.", ERR); alertForm.email.focus(); return; }
      if (city.length < 2) { say(msg, "Please add your city.", ERR); alertForm.city.focus(); return; }
      btn.disabled = true; say(msg, "Signing you up…");
      try {
        const res = await insert("sale_alert_signups", { email, city, source: alertForm.dataset.source });
        if (!res.ok && res.status !== 409) throw new Error(res.status);
        say(msg, `Got it, ${city}. Taking you to Substack…`, OK);
        alertForm.reset();
        setTimeout(() => { window.location.href = "https://safekeepingirl.substack.com/subscribe?email=" + encodeURIComponent(email); }, 700);
      } catch {
        say(msg, "Something went wrong. Please try again.", ERR);
      } finally { btn.disabled = false; }
    });
  }

  // Family estate help request
  const helpForm = document.getElementById("helpForm");
  if (helpForm) {
    const msg = document.getElementById("helpMsg");
    const btn = helpForm.querySelector("button");
    const from = new URLSearchParams(location.search).get("city");
    if (from) helpForm.city.value = from.slice(0, 80);
    helpForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (helpForm.company.value) return;
      const city = clean(helpForm.city.value);
      const email = helpForm.email.value.trim();
      const goal = helpForm.querySelector("[name=goal]:checked");
      if (city.length < 2) { say(msg, "Please add the city the home is in.", ERR); helpForm.city.focus(); return; }
      if (!goal) { say(msg, "Please choose what you'd like to happen.", ERR); helpForm.querySelector("[name=goal]").focus(); return; }
      if (!EMAIL.test(email)) { say(msg, "Please enter a valid email.", ERR); helpForm.email.focus(); return; }
      if (!helpForm.consent.checked) { say(msg, "Please tick the box so we can use your details to help.", ERR); helpForm.consent.focus(); return; }
      const kinds = [...helpForm.querySelectorAll("[name=kind]:checked")].map((k) => k.value).join(", ");
      const contents = [kinds, helpForm.details.value.trim()].filter(Boolean).join("\n");
      btn.disabled = true; say(msg, "Sending…");
      try {
        const res = await insert("estate_help_requests", {
          city,
          timeline: helpForm.timeline.value || null,
          house_size: helpForm.house_size.value || null,
          contents: contents || null,
          goal: goal.value,
          contact_name: clean(helpForm.contact_name.value) || null,
          contact_email: email,
          contact_phone: clean(helpForm.phone.value) || null,
          consent_match: true,
          consent_version: helpForm.dataset.consentVersion,
        });
        if (!res.ok) throw new Error(res.status);
        helpForm.reset();
        say(msg, "Thank you. We have your request and will reply by email.", OK);
      } catch {
        say(msg, "Something went wrong and your request wasn't sent. Please try again.", ERR);
      } finally { btn.disabled = false; }
    });
  }

  // Estate sale submitted for the weekly list
  const saleForm = document.getElementById("saleForm");
  if (saleForm) {
    const f = saleForm.elements;
    const msg = document.getElementById("saleMsg");
    const btn = saleForm.querySelector("button");
    const isLink = (v) => /^https?:\/\/[^\s.]+\.\S+$/i.test(v);
    const stop = (text, field) => { say(msg, text, ERR); field.focus(); };
    saleForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (f.company.value) return;
      for (const [name, text] of [["company_name", "Please add your company name."], ["contact_name", "Please add your name."]])
        if (!clean(f[name].value)) return stop(text, f[name]);
      if (!EMAIL.test(f.email.value.trim())) return stop("Please enter a valid email.", f.email);
      for (const [name, text] of [["city", "Please add the city."], ["neighborhood", "Please add the neighborhood."], ["starts_on", "Please add the first day."], ["ends_on", "Please add the last day."]])
        if (!clean(f[name].value)) return stop(text, f[name]);
      if (f.ends_on.value < f.starts_on.value) return stop("The last day is before the first day.", f.ends_on);
      if (!clean(f.hours.value)) return stop("Please add the hours.", f.hours);
      if (!clean(f.address.value)) return stop("Please add the street address.", f.address);
      if (!f.address_rule.value) return stop("Please tell us if we can share the address.", f.address_rule[0]);
      if (!isLink(f.link.value.trim())) return stop("Please add a full link, starting with https://", f.link);
      if (f.photos_link.value.trim() && !isLink(f.photos_link.value.trim())) return stop("Please add a full photo link, starting with https://", f.photos_link);
      if (!f.family.value) return stop("Please answer the question about the family.", f.family[0]);
      if (!f.consent.checked) return stop("Please tick the box so we can use your sale.", f.consent);
      const kinds = [...saleForm.querySelectorAll("[name=kind]:checked")].map((k) => k.value).join(", ");
      btn.disabled = true; say(msg, "Sending…");
      try {
        const res = await insert("sale_submissions", {
          company_name: clean(f.company_name.value), contact_name: clean(f.contact_name.value), contact_email: f.email.value.trim(),
          city: clean(f.city.value), neighborhood: clean(f.neighborhood.value),
          starts_on: f.starts_on.value, ends_on: f.ends_on.value, hours: clean(f.hours.value),
          address: clean(f.address.value), address_rule: f.address_rule.value,
          contents: [kinds, f.details.value.trim()].filter(Boolean).join("\n") || null,
          link: f.link.value.trim(), photos_link: f.photos_link.value.trim() || null,
          family: f.family.value, consent: true, consent_version: saleForm.dataset.consentVersion,
        });
        if (!res.ok) throw new Error(res.status);
        saleForm.reset();
        say(msg, "Thank you. We have your sale and will look at it for the next list.", OK);
      } catch {
        say(msg, "Something went wrong and your sale wasn't sent. Please try again.", ERR);
      } finally { btn.disabled = false; }
    });
  }
})();
