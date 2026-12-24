(function () {
  "use strict";
  var data = (window.UNIVERSITIES || []).map(function (u, i) {
    return Object.assign({ id: i }, u);
  });
  var picked = [];
  var MAX_PICK = 3;
  var $ = function (id) { return document.getElementById(id); };

  function fmt(n) { return n == null ? "Not stated" : "RMB " + n.toLocaleString("en-IN"); }
  function inr(n) {
    var r = parseFloat($("rate").value);
    if (n == null || !r) return "";
    return "≈ ₹" + Math.round(n * r).toLocaleString("en-IN");
  }
  function total(u) { return u.years ? u.tuition * u.years : null; }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function safeUrl(u) { return /^https:\/\//.test(u) ? u : "#"; }

  // Fill the field filter
  var cats = Array.from(new Set(data.map(function (u) { return u.category; }))).sort();
  cats.forEach(function (c) {
    var o = document.createElement("option");
    o.value = c; o.textContent = c; $("cat").appendChild(o);
  });
  var dates = data.map(function (u) { return u.checked; }).sort();
  $("checked").textContent = dates[dates.length - 1] || "";

  function filtered() {
    var q = $("q").value.trim().toLowerCase();
    var cat = $("cat").value;
    var max = parseFloat($("max").value);
    var list = data.filter(function (u) {
      if (cat && u.category !== cat) return false;
      if (max && u.tuition > max) return false;
      if (q && (u.name + " " + u.city + " " + u.program).toLowerCase().indexOf(q) === -1) return false;
      return true;
    });
    var s = $("sort").value;
    list.sort(function (a, b) {
      if (s === "tuition-desc") return b.tuition - a.tuition;
      if (s === "name") return a.name.localeCompare(b.name);
      if (s === "total-asc") return (total(a) || Infinity) - (total(b) || Infinity);
      return a.tuition - b.tuition;
    });
    return list;
  }

  function badge(u) {
    return u.status === "confirmed"
      ? '<span class="badge ok">Confirmed for ' + esc(u.intake) + "</span>"
      : '<span class="badge warn">Check again</span>';
  }

  function render() {
    var list = filtered();
    $("count").textContent = list.length + " of " + data.length + " programs shown. Tick up to " + MAX_PICK + " to compare.";
    $("list").innerHTML = list.map(function (u) {
      var on = picked.indexOf(u.id) !== -1;
      return '<article class="card' + (on ? " on" : "") + '">' +
        '<div class="card-top"><div><h3>' + esc(u.name) + "</h3>" +
        '<p class="meta">' + esc(u.city) + " · " + esc(u.program) + "</p></div>" + badge(u) + "</div>" +
        '<p class="price">' + fmt(u.tuition) + ' <span>per year</span></p>' +
        (inr(u.tuition) ? '<p class="inr">' + inr(u.tuition) + " per year</p>" : "") +
        "<dl>" +
        "<dt>Program length</dt><dd>" + (u.years ? u.years + " years" : "Not stated") + "</dd>" +
        "<dt>Full course tuition</dt><dd>" + (total(u) ? fmt(total(u)) : "Not stated") + "</dd>" +
        "<dt>Application fee</dt><dd>" + fmt(u.applicationFee) + "</dd>" +
        "<dt>Hostel</dt><dd>" + esc(u.housingNote) + "</dd>" +
        "</dl>" +
        (u.notes ? '<p class="note">' + esc(u.notes) + "</p>" : "") +
        '<p class="src">Source: <a href="' + esc(safeUrl(u.source)) + '" target="_blank" rel="noopener noreferrer">' + esc(u.sourceName) + "</a>, checked " + esc(u.checked) + "</p>" +
        '<label class="pick"><input type="checkbox" data-id="' + u.id + '"' + (on ? " checked" : "") +
        (!on && picked.length >= MAX_PICK ? " disabled" : "") + "> Compare</label>" +
        "</article>";
    }).join("") || '<p class="empty">No programs match. Try clearing a filter.</p>';
    renderCompare();
  }

  function renderCompare() {
    var rows = picked.map(function (id) { return data[id]; });
    $("compare").hidden = rows.length < 2;
    if (rows.length < 2) return;
    var fields = [
      ["City", function (u) { return esc(u.city); }],
      ["Program", function (u) { return esc(u.program); }],
      ["Tuition per year", function (u) { return fmt(u.tuition) + (inr(u.tuition) ? "<br><small>" + inr(u.tuition) + "</small>" : ""); }],
      ["Program length", function (u) { return u.years ? u.years + " years" : "Not stated"; }],
      ["Full course tuition", function (u) { return total(u) ? fmt(total(u)) + (inr(total(u)) ? "<br><small>" + inr(total(u)) + "</small>" : "") : "Not stated"; }],
      ["Application fee", function (u) { return fmt(u.applicationFee); }],
      ["Hostel", function (u) { return esc(u.housingNote); }],
      ["Figures", function (u) { return badge(u); }]
    ];
    var html = "<thead><tr><th></th>" + rows.map(function (u) { return "<th>" + esc(u.name) + "</th>"; }).join("") + "</tr></thead><tbody>";
    fields.forEach(function (f) {
      html += "<tr><th>" + f[0] + "</th>" + rows.map(function (u) { return "<td>" + f[1](u) + "</td>"; }).join("") + "</tr>";
    });
    $("compare-table").innerHTML = html + "</tbody>";
  }

  $("list").addEventListener("change", function (e) {
    var id = Number(e.target.getAttribute("data-id"));
    if (isNaN(id)) return;
    var i = picked.indexOf(id);
    if (e.target.checked && i === -1 && picked.length < MAX_PICK) picked.push(id);
    if (!e.target.checked && i !== -1) picked.splice(i, 1);
    render();
  });
  $("clear").addEventListener("click", function () { picked = []; render(); });
  ["q", "cat", "sort", "max", "rate"].forEach(function (id) {
    $(id).addEventListener("input", render);
  });
  render();
})();
