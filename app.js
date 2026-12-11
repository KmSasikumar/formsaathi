// FormSaathi — offline retrieval over the form-Q&A dataset. No network, no sign-up.
(function () {
  var DATA = window.FORMSAATHI_DATA;
  var STOP = {what:1,is:1,the:1,a:1,an:1,of:1,to:1,for:1,in:1,on:1,my:1,i:1,do:1,how:1,should:1,write:1,enter:1,mean:1,means:1};
  function tokens(s) {
    return (s || "").toLowerCase().replace(/[^a-z0-9\u0900-\u097F\u0C00-\u0C7F ]/g, " ")
      .split(/\s+/).filter(function (t) { return t.length > 2 && !STOP[t]; });
  }
  function score(entry, qt) {
    var hay = tokens(entry.question + " " + entry.keywords + " " + entry.category);
    var set = {}; hay.forEach(function (t) { set[t] = 1; });
    var s = 0;
    qt.forEach(function (t) {
      if (set[t]) s += 2;
      else hay.forEach(function (h) { if (h.indexOf(t) === 0 || t.indexOf(h) === 0) s += 1; });
    });
    return s;
  }
  function search(q) {
    var qt = tokens(q);
    return DATA.entries.map(function (e) { return { e: e, s: score(e, qt) }; })
      .filter(function (r) { return r.s > 0; })
      .sort(function (a, b) { return b.s - a.s; }).slice(0, 3).map(function (r) { return r.e; });
  }
  if (typeof module !== "undefined") { module.exports = { search: search, tokens: tokens }; return; }

  var $ = function (id) { return document.getElementById(id); };
  var examples = ["What is annual family income?", "Permanent vs correspondence address?",
    "How to convert CGPA to percentage?", "Photo upload size failing", "Expected CTC for fresher?"];
  examples.forEach(function (x) {
    var c = document.createElement("span"); c.className = "chip"; c.textContent = x;
    c.onclick = function () { $("q").value = x; ask(); }; $("examples").appendChild(c);
  });
  function ask() {
    var lang = $("lang").value, hits = search($("q").value);
    $("resultsCard").classList.remove("hidden");
    $("results").innerHTML = hits.length ? hits.map(function (e) {
      var docs = e.documents.length
        ? '<p class="meta">Keep ready: ' + e.documents.join(" · ") + "</p>" : "";
      return '<div class="result"><span class="badge">' + e.category + '</span>' +
        '<div class="q">' + e.question + '</div><p class="a">' + (e.answers[lang] || e.answers.en) + "</p>" + docs + "</div>";
    }).join("") : '<p class="a">No close match in the dataset yet. Try simpler words, e.g. "income", "domicile", "cgpa". ' +
      "This gap is exactly what expanding the dataset with Adaption fixes.</p>";
  }
  $("ask").onclick = ask;
  $("q").addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); ask(); } });

  var sel = $("formType");
  Object.keys(DATA.checklists).forEach(function (k) {
    var o = document.createElement("option"); o.textContent = k; sel.appendChild(o);
  });
  function renderCheck() {
    $("checklist").innerHTML = DATA.checklists[sel.value].map(function (d) {
      return "<li>☐ " + d + "</li>";
    }).join("");
  }
  sel.onchange = renderCheck; renderCheck();
  $("copyCheck").onclick = function () {
    var text = sel.value + " — documents to keep ready:\n" +
      DATA.checklists[sel.value].map(function (d) { return "- " + d; }).join("\n");
    if (navigator.clipboard) navigator.clipboard.writeText(text);
    $("copyCheck").textContent = "Copied ✓";
    setTimeout(function () { $("copyCheck").textContent = "Copy checklist"; }, 1500);
  };
})();
