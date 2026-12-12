const box = document.getElementById("q");
const out = document.getElementById("results");
const statusLine = document.getElementById("statusLine");
let programs = [];

fetch("programs.json")
  .then(r => r.json())
  .then(data => { programs = data; render(); });

function esc(s) {
  return s.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function highlight(text, q) {
  const lower = text.toLowerCase();
  let html = "", i = 0, idx;
  while ((idx = lower.indexOf(q, i)) !== -1) {
    html += esc(text.slice(i, idx)) + "<mark>" + esc(text.slice(idx, idx + q.length)) + "</mark>";
    i = idx + q.length;
  }
  return html + esc(text.slice(i));
}

function render() {
  if (programs.length === 0) { statusLine.textContent = "Loading..."; return; }
  const raw = box.value.trim();
  const q = raw.toLowerCase();
  out.innerHTML = "";
  let shown = 0;

  for (const p of programs) {
    if (q && !p.question.toLowerCase().includes(q)) continue;
    shown++;

    const div = document.createElement("div");
    div.className = "result";

    const a = document.createElement("a");
    a.href = "code.html?file=" + encodeURIComponent(p.file);
    a.target = "_blank";
    a.rel = "noopener";
    a.innerHTML = q ? highlight(p.question, q) : esc(p.question);
    div.appendChild(a);

    const label = document.createElement("div");
    label.className = "label";
    label.textContent = (p.label ? p.label + " · " : "") + p.file;
    div.appendChild(label);

    out.appendChild(div);
  }

  statusLine.textContent = q
    ? shown + " of " + programs.length + " questions contain \"" + raw + "\""
    : programs.length + " questions";
}

box.addEventListener("input", render);
