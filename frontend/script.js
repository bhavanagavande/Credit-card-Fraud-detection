const $ = id => document.getElementById(id);
let frauds = [];

$("form").addEventListener("submit", async e => {
  e.preventDefault();
  frauds = [];
  $("rows").replaceChildren();
  $("save").disabled = true;
  ["total", "safe", "count", "amount"].forEach(id => $(id).textContent = 0);
  $("status").textContent = "Checking...";
  const body = new FormData();
  body.append("file", $("file").files[0]);
  try {
    const res = await fetch("/predict", { method: "POST", body });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error);
    frauds = data.frauds;
    $("total").textContent = data.total;
    $("safe").textContent = data.total - data.count;
    $("count").textContent = data.count;
    $("amount").textContent = data.amount;
    $("status").textContent = data.count > 100 ? "Done. Showing the first 100 frauds." : "Done.";
    $("save").disabled = frauds.length === 0;
    frauds.forEach(f => {
      const row = $("rows").insertRow();
      [f.row, f.amount, `${f.chance}%`].forEach(v => row.insertCell().textContent = v);
    });
  } catch (err) {
    $("status").textContent = err.message;
  }
});

$("save").addEventListener("click", () => {
  const csv = ["Row,Amount,Probability", ...frauds.map(f => `${f.row},${f.amount},${f.chance}`)].join("\n");
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([csv], { type: "text/csv" }));
  link.download = "fraud_report.csv";
  link.click();
});
