async function api(url, body = null) {
  const opts = body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {};
  const r = await fetch(url, opts);
  return await r.json();
}

function switchTab(name, btn) {
  document.querySelectorAll(".panel").forEach(p => p.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  document.getElementById("tab-" + name).classList.add("active");
  btn.classList.add("active");
}

function renderVis(vis, activeIdx = null) {
  document.getElementById("st-size").textContent = `${vis.size} / ${vis.capacity}`;
  document.getElementById("st-alpha").textContent = vis.load_factor.toFixed(2);
  document.getElementById("st-bar").value = vis.load_factor;
  const cl = vis.clusters.map(c => `[нач=${c[0]}, дл=${c[1]}]`).join(", ") || "нет";
  document.getElementById("st-clusters").textContent = cl;

  const grid = document.getElementById("vis-grid");
  grid.innerHTML = vis.slots.map(s => {
    let cls = "slot " + s.status;
    if (s.in_cluster && s.status === "OCCUPIED") cls = "slot CLUSTER";
    if (s.idx === activeIdx) cls += " ACTIVE";
    const badge = s.in_cluster && s.status !== "EMPTY" ? "КЛ" : "";
    const txt = s.status === "OCCUPIED" ? `${s.key} -> ${s.value}` : (s.status === "DELETED" ? "&lt;DELETED&gt;" : "ПУСТО");
    return `<div class="${cls}"><div class="slot-head"><span>[${s.idx}]</span><span>${badge}</span></div><div class="slot-body">${txt}</div></div>`;
  }).join("");
}

function renderApp(app) {
  const rows = app.slots.filter(s => s.status !== "EMPTY").map(s => {
    const k = s.status === "OCCUPIED" ? s.key : "—";
    const v = s.status === "OCCUPIED" ? s.value : "Маркер Tombstone";
    return `<tr><td><b>[${s.idx}]</b></td><td>${s.status}</td><td>${k}</td><td>${v}</td></tr>`;
  }).join("");
  document.getElementById("app-tbody").innerHTML = rows || `<tr><td colspan="4">Реестр пуст</td></tr>`;
}

async function init() {
  const st = await api("/api/state");
  renderVis(st.vis);
  renderApp(st.app);
}

async function resetTable() {
  const capacity = document.getElementById("vis-cap").value;
  const strategy = document.getElementById("vis-strat").value;
  const res = await api("/api/reset", { capacity, strategy });
  renderVis(res.vis);
  document.getElementById("vis-log").textContent = `Создана таблица m=${capacity}, стратегия=${strategy}`;
}

async function loadDemo() {
  const capacity = document.getElementById("vis-cap").value;
  const strategy = document.getElementById("vis-strat").value;
  const res = await api("/api/demo", { capacity, strategy });
  renderVis(res.vis);
  document.getElementById("vis-log").textContent = "Загружены коллидирующие ключи и маркер DELETED для демонстрации кластера.";
}

async function runOp(op) {
  const key = document.getElementById("vis-key").value;
  const value = document.getElementById("vis-val").value;
  if (!key.trim()) return;
  const res = await api("/api/op", { op, key, value });
  const log = document.getElementById("vis-log");
  log.textContent = `>>> ${op.toUpperCase()}(${key}): итог=${res.result}, проб=${res.trace.length}\n`;
  for (const step of res.trace) {
    renderVis(res.vis, step[1]);
    log.textContent += `  шаг ${step[0]}: [${step[1]}] (${step[2]}) -> ${step[3]}\n`;
    await new Promise(r => setTimeout(r, 250));
  }
}

async function runApplied(op) {
  const key = document.getElementById("app-key").value;
  const value = document.getElementById("app-val").value;
  if (!key.trim()) return;
  const res = await api("/api/applied", { op, key, value });
  renderApp(res.app);
  document.getElementById("app-status").innerHTML = `Операция <b>${op.toUpperCase()}(${key})</b>: итог=${res.result}, проб=${res.trace.length} | α=${res.app.load_factor.toFixed(2)}`;
}

async function runBench() {
  document.getElementById("cmp-info").textContent = "Выполняется замер на сервере...";
  const { alphas, data } = await api("/api/benchmark");
  const svg = document.getElementById("cmp-svg");
  const maxY = Math.max(...Object.values(data).flat(), 6) * 1.1;
  const cols = { linear: "#dc2626", quadratic: "#d97706", double: "#2563eb" };
  let out = `<line x1="50" y1="20" x2="50" y2="280" stroke="#334155" stroke-width="2"/><line x1="50" y1="280" x2="730" y2="280" stroke="#334155" stroke-width="2"/>`;
  alphas.forEach((a, i) => {
    const x = 50 + (i / 8) * 660;
    out += `<text x="${x}" y="300" font-size="12" text-anchor="middle">${a}</text>`;
  });
  for (const [st, vals] of Object.entries(data)) {
    const pts = vals.map((v, i) => `${50 + (i / 8) * 660},${280 - (v / maxY) * 250}`).join(" ");
    out += `<polyline fill="none" stroke="${cols[st]}" stroke-width="2.5" points="${pts}"/>`;
  }
  out += `<text x="60" y="36" font-size="12" fill="#dc2626">■ Линейное</text><text x="160" y="36" font-size="12" fill="#d97706">■ Квадратичное</text><text x="285" y="36" font-size="12" fill="#2563eb">■ Двойное</text>`;
  svg.innerHTML = out;
  document.getElementById("cmp-info").textContent = "Готово: среднее число проб при неудачном поиске (m = 211)";
}

window.onload = init;
