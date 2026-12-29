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
})();
