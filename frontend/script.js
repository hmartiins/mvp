const MONTHS = [
  { name: "Setembro", status: "PAY_0", index: 1 },
  { name: "Agosto", status: "PAY_2", index: 2 },
  { name: "Julho", status: "PAY_3", index: 3 },
  { name: "Junho", status: "PAY_4", index: 4 },
  { name: "Maio", status: "PAY_5", index: 5 },
  { name: "Abril", status: "PAY_6", index: 6 },
];

const STATUS_OPTIONS = [
  [-2, "Sem consumo"],
  [-1, "Pago em dia"],
  [0, "Parcial"],
  ...Array.from({ length: 9 }, (_, i) => [i + 1, `Atraso: ${i + 1} ${i ? "meses" : "mês"}`]),
];

const EXAMPLES = {
  regular: { limit: 200000, age: 35, status: [-1, -1, -1, -1, -1, -1], bill: 20000, paid: 20000 },
  late: { limit: 30000, age: 27, status: [3, 2, 2, 2, 0, 0], bill: 29000, paid: 0 },
};

const form = document.querySelector("#client-form");
const result = document.querySelector("#result");
const errorMessage = document.querySelector("#error");
const submitButton = form.querySelector("[type=submit]");

function createField(tag, name, attributes = {}) {
  const field = document.createElement(tag);
  Object.assign(field, { name, required: true, ...attributes });
  return field;
}

function createHistoryRow({ name, status, index }) {
  const select = createField("select", status, { ariaLabel: `Situação em ${name}` });
  STATUS_OPTIONS.forEach(([value, label]) => select.add(new Option(label, value)));
  select.value = "-1";

  const bill = createField("input", `BILL_AMT${index}`, {
    type: "number", step: "any", ariaLabel: `Fatura de ${name}`,
  });
  const paid = createField("input", `PAY_AMT${index}`, {
    type: "number", step: "any", min: "0", ariaLabel: `Valor pago em ${name}`,
  });

  const row = document.createElement("tr");
  [name, select, bill, paid].forEach((content) => {
    const cell = document.createElement("td");
    cell.append(content);
    row.append(cell);
  });
  return row;
}

function fillExample({ limit, age, status, bill, paid }) {
  const fields = form.elements;
  fields.LIMIT_BAL.value = limit;
  fields.AGE.value = age;
  MONTHS.forEach((month, position) => {
    fields[month.status].value = status[position];
    fields[`BILL_AMT${month.index}`].value = bill;
    fields[`PAY_AMT${month.index}`].value = paid;
  });
  hideFeedback();
}

function hideFeedback() {
  result.hidden = true;
  errorMessage.hidden = true;
}

function formatPercent(value) {
  return value.toLocaleString("pt-BR", { style: "percent", maximumFractionDigits: 1 });
}

function showResult({ prediction, label, probability, threshold }) {
  result.classList.toggle("risk", prediction === 1);
  document.querySelector("#result-label").textContent = label;
  document.querySelector("#result-detail").textContent =
    `Probabilidade estimada: ${formatPercent(probability)} (alerta a partir de ${formatPercent(threshold)}).`;
  // Com "optimum" em zero, a barra muda de cor quando passa do limiar.
  Object.assign(document.querySelector("#result-meter"), {
    low: threshold, high: threshold, optimum: 0, value: probability,
  });
  result.hidden = false;
  result.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function classify(event) {
  event.preventDefault();
  hideFeedback();
  submitButton.disabled = true;

  const payload = Object.fromEntries(
    [...new FormData(form)].map(([name, value]) => [name, Number(value)]),
  );

  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!response.ok) {
      throw new Error("Não foi possível classificar. Revise os valores informados.");
    }
    showResult(await response.json());
  } catch (error) {
    errorMessage.textContent = error.message;
    errorMessage.hidden = false;
  } finally {
    submitButton.disabled = false;
  }
}

document.querySelector("#history").append(...MONTHS.map(createHistoryRow));
document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => fillExample(EXAMPLES[button.dataset.example]));
});
form.addEventListener("submit", classify);
form.addEventListener("input", hideFeedback);
