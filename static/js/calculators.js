(function () {
  const money = new Intl.NumberFormat("en-KE", {
    style: "currency",
    currency: "KES",
    maximumFractionDigits: 0,
  });

  function value(form, selector) {
    return Number(form.querySelector(selector).value);
  }

  function showResult(form, heading, detail) {
    const output = form.querySelector(".calculator-result");
    output.replaceChildren();
    output.append(document.createTextNode(heading));
    if (detail) {
      const note = document.createElement("span");
      note.textContent = detail;
      output.append(note);
    }
    output.classList.add("is-visible");
  }

  function monthlyPaye(income) {
    const bands = [
      [24000, 0.1],
      [32000, 0.25],
      [500000, 0.3],
      [800000, 0.325],
      [Infinity, 0.35],
    ];
    let remaining = income;
    let previousLimit = 0;
    let tax = 0;
    for (const [limit, rate] of bands) {
      const taxableInBand = Math.max(0, Math.min(remaining, limit - previousLimit));
      tax += taxableInBand * rate;
      remaining -= taxableInBand;
      previousLimit = limit;
      if (remaining <= 0) break;
    }
    return Math.max(0, tax - 2400);
  }

  document.querySelectorAll("[data-calculator]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      if (!form.reportValidity()) return;

      const type = form.dataset.calculator;
      if (type === "paye") {
        const income = value(form, "#paye-income");
        showResult(
          form,
          `Estimated monthly PAYE: ${money.format(monthlyPaye(income))}`,
          "Illustrative estimate after KES 2,400 personal relief. See the calculator notes for important exclusions.",
        );
      } else if (type === "vat") {
        const amount = value(form, "#vat-amount");
        const rate = value(form, "#vat-rate") / 100;
        const vat = amount * rate;
        showResult(
          form,
          `VAT: ${money.format(vat)} · Total: ${money.format(amount + vat)}`,
          `Calculated using the ${(rate * 100).toLocaleString("en-KE", { maximumFractionDigits: 2 })}% rate you entered.`,
        );
      } else if (type === "loan") {
        const principal = value(form, "#loan-principal");
        const annualRate = value(form, "#loan-rate") / 100;
        const months = value(form, "#loan-term") * 12;
        const monthlyRate = annualRate / 12;
        const payment =
          monthlyRate === 0
            ? principal / months
            : (principal * monthlyRate) /
              (1 - Math.pow(1 + monthlyRate, -months));
        showResult(
          form,
          `Estimated monthly repayment: ${money.format(payment)}`,
          `Approximate total repayments over ${months} months: ${money.format(payment * months)}. Fees and lender terms are not included.`,
        );
      } else if (type === "growth") {
        const contribution = value(form, "#growth-contribution");
        const annualRate = value(form, "#growth-rate") / 100;
        const months = value(form, "#growth-years") * 12;
        const monthlyRate = annualRate / 12;
        const futureValue =
          monthlyRate === 0
            ? contribution * months
            : contribution *
              ((Math.pow(1 + monthlyRate, months) - 1) / monthlyRate);
        showResult(
          form,
          `Illustrative future value: ${money.format(futureValue)}`,
          `Your contributions total ${money.format(contribution * months)}. Assumed return is not guaranteed.`,
        );
      }
    });
  });
})();
