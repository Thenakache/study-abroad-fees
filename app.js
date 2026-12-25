{
  const RATES_DEFAULT = { CNY: 14.24, USD: 96.47, EUR: 110.12, JPY: 0.59, NOK: 9.97, VND: 0.0037 };
  const SYMBOL = { CNY: "RMB", USD: "US$", EUR: "€", JPY: "¥", NOK: "NOK", VND: "VND" };
  const MAX_PICK = 3;
  const rates = Object.assign({}, RATES_DEFAULT);
  let data = [];
  let picked = [];
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const safeUrl = u => /^https:\/\/[^\s"'<>]+$/.test(u) ? u : "#";
  const num = n => Math.round(n).toLocaleString("en-IN");
  const money = (cur, n) => n == null ? "Not stated" : (SYMBOL[cur] || cur) + " " + Number(n).toLocaleString("en-US");
  const rupees = n => n == null ? "" : "₹" + num(n);
  const uniq = arr => Array.from(new Set(arr.filter(Boolean))).sort((a, b) => a.localeCompare(b));

  // Yearly tuition in the university's own currency, worked out from how it is published.
  function perYear(u, v) {
    if (v == null) return null;
    if (u.period === "semester") return v * 2;
    if (u.period === "course") return u.years ? v / u.years : null;
    return v;
  }
  function inrYear(u) {
    const r = rates[u.currency];
    const y = perYear(u, u.tuition);
    return r && y != null ? y * r : null;
  }
  function inrYearMax(u) {
    const r = rates[u.currency];
    const y = perYear(u, u.tuitionMax);
    return r && y != null ? y * r : null;
  }
  const periodLabel = u => u.period === "semester" ? "per semester" : u.period === "course" ? "whole course" : "per year";
  const feeText = u => money(u.currency, u.tuition) + (u.tuitionMax ? " to " + Number(u.tuitionMax).toLocaleString("en-US") : "");
  const inrText = u => {
    const a = inrYear(u), b = inrYearMax(u);
    if (a == null) return "Yearly rupee figure not available";
    return "≈ " + rupees(a) + (b ? " to " + rupees(b) : "") + " a year";
  };
  const badge = u => u.status === "confirmed"
    ? '<span class="badge ok">Confirmed ' + esc(u.intake) + "</span>"
    : '<span class="badge warn">Check again</span>';
  const typeLabel = u => u.type === "Public" ? "Government · " + u.govCategory : "Private · " + u.privCategory;

  function fill(sel, values, allLabel) {
    const cur = sel.value;
    sel.innerHTML = '<option value="">' + esc(allLabel) + "</option>" + values.map(v => '<option value="' + esc(v) + '">' + esc(v) + "</option>").join("");
    if (values.indexOf(cur) !== -1) sel.value = cur;
  }

  function refreshPlaces() {
    const c = $("country").value;
    const inCountry = data.filter(u => !c || u.country === c);
    fill($("state"), uniq(inCountry.map(u => u.state)), c ? "All states / provinces" : "All");
    const s = $("state").value;
    fill($("city"), uniq(inCountry.filter(u => !s || u.state === s).map(u => u.city)), "All cities");
    const t = $("type").value;
    $("gov-wrap").hidden = t !== "Public";
    $("priv-wrap").hidden = t !== "Private";
    fill($("gov"), uniq(inCountry.filter(u => u.type === "Public").map(u => u.govCategory)), "All government types");
    fill($("priv"), uniq(inCountry.filter(u => u.type === "Private").map(u => u.privCategory)), "All private types");
  }

  function filtered() {
    const q = $("q").value.trim().toLowerCase();
    const f = { country: $("country").value, state: $("state").value, city: $("city").value, type: $("type").value,
      gov: $("gov").value, priv: $("priv").value, field: $("field").value, level: $("level").value };
    const max = parseFloat($("max").value);
    const onlyOk = $("confirmed").checked;
    const list = data.filter(u => {
      if (f.country && u.country !== f.country) return false;
      if (f.state && u.state !== f.state) return false;
      if (f.city && u.city !== f.city) return false;
      if (f.type && u.type !== f.type) return false;
      if (f.type === "Public" && f.gov && u.govCategory !== f.gov) return false;
      if (f.type === "Private" && f.priv && u.privCategory !== f.priv) return false;
      if (f.field && u.field !== f.field) return false;
      if (f.level && u.level !== f.level) return false;
      if (onlyOk && u.status !== "confirmed") return false;
      if (max) { const y = inrYear(u); if (y == null || y > max) return false; }
      if (q && (u.name + " " + u.city + " " + u.state + " " + u.country + " " + u.program).toLowerCase().indexOf(q) === -1) return false;
      return true;
    });
    const s = $("sort").value;
    const y = u => { const v = inrYear(u); return v == null ? Infinity : v; };
    list.sort((a, b) => s === "high" ? (y(b) === Infinity ? -1 : y(a) === Infinity ? 1 : y(b) - y(a))
      : s === "name" ? a.name.localeCompare(b.name)
      : s === "country" ? a.country.localeCompare(b.country) || y(a) - y(b)
      : y(a) - y(b));
    return list;
  }

  function card(u) {
    const on = picked.indexOf(u.id) !== -1;
    return '<article class="card' + (on ? " on" : "") + '">' +
      '<div class="card-top"><div><h3>' + esc(u.name) + '</h3><p class="meta">' + esc(u.city) + ", " + esc(u.state) + ", " + esc(u.country) + "</p></div>" + badge(u) + "</div>" +
      '<p class="type ' + (u.type === "Public" ? "pub" : "pri") + '">' + esc(typeLabel(u)) + "</p>" +
      '<p class="prog">' + esc(u.program) + '</p><p class="lvl">' + esc(u.level) + " · " + esc(u.field) + "</p>" +
      '<p class="price">' + esc(feeText(u)) + " <span>" + periodLabel(u) + "</span></p>" +
      '<p class="inr">' + esc(inrText(u)) + "</p>" +
      "<dl><dt>Course length</dt><dd>" + (u.years ? u.years + " years" : "Not stated") + "</dd>" +
      "<dt>Application fee</dt><dd>" + esc(money(u.currency, u.applicationFee)) + "</dd></dl>" +
      (u.notes ? '<p class="note">' + esc(u.notes) + "</p>" : "") +
      '<p class="src">Source: <a href="' + esc(safeUrl(u.source)) + '" target="_blank" rel="noopener noreferrer">' + esc(u.sourceName) + "</a>, checked " + esc(u.checked) + "</p>" +
      '<label class="pick"><input type="checkbox" data-id="' + u.id + '"' + (on ? " checked" : "") + (!on && picked.length >= MAX_PICK ? " disabled" : "") + "> Compare</label>" +
      "</article>";
  }

  function render() {
    const list = filtered();
    $("count").textContent = list.length + " of " + data.length + " programs shown. Tick up to " + MAX_PICK + " to compare.";
    $("list").innerHTML = list.map(card).join("") || '<p class="empty">No programs match. Try clearing a filter.</p>';
    renderCompare();
    renderBars();
  }

  function renderCompare() {
    const rows = picked.map(id => data[id]).filter(Boolean);
    $("compare").hidden = rows.length < 2;
    if (rows.length < 2) return;
    const fields = [
      ["Place", u => esc(u.city + ", " + u.country)],
      ["Type", u => esc(typeLabel(u))],
      ["Program", u => esc(u.program)],
      ["Published fee", u => esc(feeText(u)) + "<br><small>" + periodLabel(u) + "</small>"],
      ["In rupees", u => esc(inrText(u))],
      ["Course length", u => u.years ? u.years + " years" : "Not stated"],
      ["Application fee", u => esc(money(u.currency, u.applicationFee))],
      ["Figures", u => badge(u)]
    ];
    $("ctable").innerHTML = "<thead><tr><th></th>" + rows.map(u => "<th>" + esc(u.name) + "</th>").join("") + "</tr></thead><tbody>" +
      fields.map(f => '<tr><th class="name">' + f[0] + "</th>" + rows.map(u => "<td>" + f[1](u) + "</td>").join("") + "</tr>").join("") + "</tbody>";
  }

  function renderBars() {
    const byC = {};
    data.forEach(u => { const y = inrYear(u); if (y == null) return; if (!byC[u.country] || y < byC[u.country].y) byC[u.country] = { y: y, u: u }; });
    const items = Object.keys(byC).map(c => ({ c: c, y: byC[c].y, u: byC[c].u })).sort((a, b) => a.y - b.y);
    const top = Math.max.apply(null, items.map(i => i.y).concat([1]));
    $("bars").innerHTML = items.map(i =>
      '<button type="button" class="bar" data-country="' + esc(i.c) + '" title="' + esc(i.u.name + ": " + i.u.program) + '">' +
      '<span class="bl">' + esc(i.c) + '</span><span class="bt"><span class="bf" style="width:' + Math.max(3, (i.y / top) * 100).toFixed(1) + '%"></span></span>' +
      '<span class="bv">' + rupees(i.y) + "</span></button>").join("");
  }

  function renderRates() {
    $("rates").innerHTML = Object.keys(RATES_DEFAULT).map(c =>
      '<label>1 ' + esc(SYMBOL[c] === c ? c : c + " (" + SYMBOL[c] + ")") + " = ₹" +
      '<input id="rate-' + c + '" data-cur="' + c + '" type="number" min="0" step="any" inputmode="decimal" value="' + rates[c] + '"></label>').join("");
  }

  function init(rows) {
    data = rows.map((u, i) => Object.assign({ id: i }, u));
    $("n-uni").textContent = uniq(data.map(u => u.name)).length;
    $("n-country").textContent = uniq(data.map(u => u.country)).length;
    const dates = data.map(u => u.checked).sort();
    $("checked").textContent = dates[dates.length - 1] || "";
    fill($("country"), uniq(data.map(u => u.country)), "All countries");
    fill($("field"), uniq(data.map(u => u.field)), "All fields");
    fill($("level"), uniq(data.map(u => u.level)), "All levels");
    renderRates();
    refreshPlaces();
    render();
  }

  $("list").addEventListener("change", e => {
    const id = Number(e.target.getAttribute("data-id"));
    if (isNaN(id) || !e.target.hasAttribute("data-id")) return;
    const i = picked.indexOf(id);
    if (e.target.checked && i === -1 && picked.length < MAX_PICK) picked.push(id);
    if (!e.target.checked && i !== -1) picked.splice(i, 1);
    render();
  });
  $("clear").addEventListener("click", () => { picked = []; render(); });
  $("reset").addEventListener("click", () => {
    ["q", "country", "state", "city", "type", "gov", "priv", "field", "level", "max"].forEach(id => { $(id).value = ""; });
    $("sort").value = "low"; $("confirmed").checked = false;
    refreshPlaces(); render();
  });
  $("bars").addEventListener("click", e => {
    const b = e.target.closest(".bar");
    if (!b) return;
    $("country").value = b.getAttribute("data-country");
    refreshPlaces(); render();
    $("list").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  $("rates").addEventListener("input", e => {
    const c = e.target.getAttribute("data-cur");
    const v = parseFloat(e.target.value);
    if (c) { rates[c] = v > 0 ? v : RATES_DEFAULT[c]; render(); }
  });
  ["country", "state", "type"].forEach(id => $(id).addEventListener("change", () => { if (id === "country") $("state").value = ""; if (id !== "type") $("city").value = ""; refreshPlaces(); render(); }));
  ["q", "city", "gov", "priv", "field", "level", "max", "sort", "confirmed"].forEach(id => {
    $(id).addEventListener("input", render);
    $(id).addEventListener("change", render);
  });

  fetch("universities.json")
    .then(r => { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(init)
    .catch(() => { $("list").innerHTML = '<p class="empty">The fee list did not load. Reload the page to try again.</p>'; });
}
