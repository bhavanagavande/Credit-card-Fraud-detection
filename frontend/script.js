const $ = id => document.getElementById(id);
let frauds = [];
let latest = 0;
const level = f => f.chance >= 80 ? "High" : "Medium";

async function check(file) {
  const run = ++latest;
  $("status").textContent = "Checking...";
  show({ total: 0, count: 0, amount: 0, frauds: [] });
  const body = new FormData();
  body.append("file", file);
  try {
    const res = await fetch("/predict", { method: "POST", body });
    const data = await res.json();
    if (run !== latest) return;
    if (!res.ok) throw new Error(data.error);
    show(data);
    $("status").textContent = data.count > 100 ? "Done. Table and charts use the first 100 frauds." : "Done!";
  } catch (err) {
    $("status").textContent = "" + err.message;
  }
}

function show(data) {
  frauds = data.frauds;
  $("total").textContent = data.total;
  $("safe").textContent = data.total - data.count;
  $("count").textContent = data.count;
  $("amount").textContent = data.amount;
  const pct = data.total ? data.count / data.total * 100 : 0;
  $("percent").textContent = pct.toFixed(1) + "%";
  $("donut").style.background = `conic-gradient(#ef4444 ${pct}%, ${data.total ? "#16a34a" : "#a78bfa55"} 0)`;
  const top = [...frauds].sort((a, b) => b.amount - a.amount).slice(0, 5);
  const max = top[0]?.amount || 1;
  $("bars").innerHTML = top.map(f => `<div class="bar">Row ${f.row}: €${f.amount}<i style="width:${f.amount / max * 100}%"></i></div>`).join("") || "No data yet";
  $("save").disabled = !frauds.length;
  table();
}

function table() {
  const q = $("search").value.trim();
  const key = $("sort").value;
  const list = frauds
    .filter(f => ($("risk").value === "all" || level(f) === $("risk").value) && `${f.row} ${f.amount}`.includes(q))
    .sort((a, b) => key === "row" ? a.row - b.row : b[key] - a[key]);
  $("rows").innerHTML = list.map(f => `<tr><td>${f.row}</td><td>${f.amount}</td><td>${f.chance}%</td><td><span class="${level(f)}">${level(f)}</span></td></tr>`).join("");
}

["search", "risk", "sort"].forEach(id => $(id).addEventListener("input", table));
$("file").addEventListener("change", e => e.target.files[0] && check(e.target.files[0]));
$("demo").addEventListener("click", async () => {
  const res = await fetch("/sample");
  if (!res.ok) return $("status").textContent = "" + await res.text();
  check(await res.blob());
});
["dragover", "dragleave", "drop"].forEach(type => $("drop").addEventListener(type, e => {
  e.preventDefault();
  $("drop").classList.toggle("over", type === "dragover");
  if (type === "drop" && e.dataTransfer.files[0]) check(e.dataTransfer.files[0]);
}));
$("theme").addEventListener("click", () => {
  const dark = document.body.classList.toggle("dark");
  $("theme").textContent = dark ? "Light mode" : "Dark mode";
});
$("save").addEventListener("click", () => {
  const csv = ["Row,Amount,Probability,Risk", ...frauds.map(f => `${f.row},${f.amount},${f.chance},${level(f)}`)].join("\n");
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([csv], { type: "text/csv" }));
  link.download = "fraud_report.csv";
  link.click();
});
