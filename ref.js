/* Weekly Money Brief share links.
   - A reader's share code is made from their email (same math as scripts/brief_referrals.py), so it works on any device.
   - ?ref=CODE on any page is saved on this device, removed from the address bar, and sent with the Kit sign-up form
     as the custom field "referred_by". The new reader's own code goes as "ref_code".
   - Nothing here is sent anywhere except the Kit form the reader submits. */
(function () {
  if (window.CCRef) return;
  var FORM = "app.kit.com/forms/10289646";
  function hash(str) { // cyrb53
    var h1 = 0xdeadbeef ^ 7, h2 = 0x41c6ce57 ^ 7;
    for (var i = 0; i < str.length; i++) {
      var c = str.charCodeAt(i);
      h1 = Math.imul(h1 ^ c, 2654435761);
      h2 = Math.imul(h2 ^ c, 1597334677);
    }
    h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507);
    h1 ^= Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507);
    h2 ^= Math.imul(h1 ^ (h1 >>> 13), 3266489909);
    return 4294967296 * (2097151 & h2) + (h1 >>> 0);
  }
  function code(email) {
    email = String(email || "").trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return "";
    return ("00000000" + hash("cc-brief:" + email).toString(36)).slice(-8);
  }
  var ok = /^[a-z0-9]{8}$/;
  function get(k) { try { return localStorage.getItem(k) || ""; } catch (e) { return ""; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  // 1. Arriving through a friend's link
  try {
    var u = new URL(location.href), r = (u.searchParams.get("ref") || "").toLowerCase();
    if (r) {
      if (ok.test(r) && r !== get("cc-ref")) put("cc-ref-by", r);
      u.searchParams.delete("ref");
      history.replaceState(history.state, "", u.pathname + (u.search || "") + u.hash);
    }
  } catch (e) {}

  // 2. Sign-up forms carry both codes
  function wire(f) {
    if (f.dataset.ref || (f.getAttribute("action") || "").indexOf(FORM) < 0) return;
    f.dataset.ref = "1";
    var mine = document.createElement("input"), by = document.createElement("input");
    mine.type = by.type = "hidden";
    mine.name = "fields[ref_code]"; by.name = "fields[referred_by]";
    f.appendChild(mine); f.appendChild(by);
    var em = f.querySelector('input[type="email"]');
    function fill() {
      var c = code(em && em.value), b = get("cc-ref-by");
      mine.value = c;
      by.value = ok.test(b) && b !== c ? b : "";
      return c;
    }
    if (em) em.addEventListener("input", fill);
    f.addEventListener("submit", function () { var c = fill(); if (c) put("cc-ref", c); });
  }
  function scan() { var fs = document.forms; for (var i = 0; i < fs.length; i++) wire(fs[i]); }
  scan();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan);

  window.CCRef = {
    code: code,
    mine: function () { var c = get("cc-ref"); return ok.test(c) ? c : ""; },
    save: function (c) { if (ok.test(c)) put("cc-ref", c); },
    link: function (c) { return "https://cuccioandco.com/newsletter?ref=" + c; },
    scan: scan
  };
})();
