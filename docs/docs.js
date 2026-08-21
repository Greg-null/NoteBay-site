/* Erzeugt von build-docs.py — Suche über einen vorab gebauten JSON-Index.
   Keine Fremdbibliothek: der Index wird beim ersten Tastendruck EINMAL geladen und danach im
   Speicher gefiltert. Rangfolge: Titel-Präfix, Titel-Teiltreffer, Bereich, Fließtext.
   Die Trefferliste wird ausschliesslich über DOM-Methoden und textContent gebaut. */
(function () {
  var input = document.getElementById("docs-q");
  var list = document.getElementById("docs-results");
  if (!input || !list) return;
  var index = null, loading = false;

  function fold(s) {
    return s.toLowerCase()
      .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
      .normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function score(entry, q) {
    var t = fold(entry.t);
    if (t.indexOf(q) === 0) return 100;
    if (t.indexOf(q) >= 0) return 70;
    if (fold(entry.s).indexOf(q) >= 0) return 40;
    if (fold(entry.x).indexOf(q) >= 0) return 20;
    return 0;
  }

  function clear() {
    while (list.firstChild) list.removeChild(list.firstChild);
  }

  function render(q) {
    clear();
    if (!q || !index) { list.hidden = true; return; }
    var hits = index.map(function (e) { return { e: e, s: score(e, q) }; })
                    .filter(function (h) { return h.s > 0; })
                    .sort(function (a, b) { return b.s - a.s; })
                    .slice(0, 8);
    if (!hits.length) {
      var empty = document.createElement("li");
      empty.className = "empty";
      empty.textContent = input.getAttribute("data-empty") || "";
      list.appendChild(empty);
      list.hidden = false;
      return;
    }
    hits.forEach(function (hit) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.setAttribute("href", hit.e.u);
      var section = document.createElement("span");
      section.className = "hit-section";
      section.textContent = hit.e.s;
      a.appendChild(section);
      a.appendChild(document.createTextNode(hit.e.t));
      li.appendChild(a);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  input.addEventListener("input", function () {
    if (!index && !loading) {
      loading = true;
      fetch(input.getAttribute("data-index"))
        .then(function (r) { return r.json(); })
        .then(function (data) { index = data; render(fold(input.value.trim())); })
        .catch(function () { loading = false; });
      return;
    }
    render(fold(input.value.trim()));
  });

  input.addEventListener("keydown", function (event) {
    if (event.key === "Escape") { input.value = ""; render(""); return; }
    if (event.key === "ArrowDown") {
      var first = list.querySelector("a");
      if (first) { event.preventDefault(); first.focus(); }
    }
  });

  document.addEventListener("click", function (event) {
    if (!list.contains(event.target) && event.target !== input) list.hidden = true;
  });
})();
