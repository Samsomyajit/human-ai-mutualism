const scenarios = [
  { floor: .50, surplus: 1.381597, autonomous: .444444, fallback: .172222 },
  { floor: .51, surplus: 1.376425, autonomous: .434885, fallback: .167442 },
  { floor: .52, surplus: 1.370960, autonomous: .427421, fallback: .163710 },
  { floor: .53, surplus: 1.365238, autonomous: .419787, fallback: .159893 },
  { floor: .54, surplus: 1.359246, autonomous: .411978, fallback: .155989 },
  { floor: .55, surplus: 1.352971, autonomous: .403989, fallback: .151994 },
  { floor: .56, surplus: 1.346400, autonomous: .395814, fallback: .147907 },
  { floor: .57, surplus: 1.339518, autonomous: .387449, fallback: .143725 },
  { floor: .58, surplus: 1.332311, autonomous: .378887, fallback: .139444 },
  { floor: .59, surplus: 1.324764, autonomous: .370122, fallback: .135061 },
  { floor: .60, surplus: 1.316859, autonomous: .361149, fallback: .130575 },
  { floor: .61, surplus: 1.308579, autonomous: .351962, fallback: .125981 },
  { floor: .62, surplus: 1.299906, autonomous: .342553, fallback: .121277 },
  { floor: .63, surplus: 1.290821, autonomous: .332917, fallback: .116458 },
  { floor: .64, surplus: 1.281304, autonomous: .323046, fallback: .111523 },
  { floor: .65, surplus: 1.271332, autonomous: .312935, fallback: .106467 },
  { floor: .66, surplus: 1.260884, autonomous: .302575, fallback: .101287 },
  { floor: .67, surplus: 1.249937, autonomous: .291959, fallback: .095980 },
  { floor: .68, surplus: 1.238464, autonomous: .281081, fallback: .090540 },
  { floor: .69, surplus: 1.226439, autonomous: .269932, fallback: .084966 },
  { floor: .70, surplus: 1.213836, autonomous: .258504, fallback: .079252 },
  { floor: .71, surplus: 1.200625, autonomous: .246791, fallback: .073396 },
  { floor: .72, surplus: 1.186774, autonomous: .234783, fallback: .067392 },
  { floor: .73, surplus: 1.172252, autonomous: .222473, fallback: .061237 },
  { floor: .74, surplus: 1.157025, autonomous: .209853, fallback: .054926 },
  { floor: .75, surplus: 1.141056, autonomous: .196913, fallback: .048457 },
  { floor: .76, surplus: 1.124309, autonomous: .183646, fallback: .041823 },
  { floor: .77, surplus: 1.106742, autonomous: .170044, fallback: .035022 },
  { floor: .78, surplus: 1.088315, autonomous: .156097, fallback: .028049 },
  { floor: .79, surplus: 1.068983, autonomous: .141797, fallback: .020899 },
  { floor: .80, surplus: 1.048701, autonomous: .127137, fallback: .013569 },
];

const slider = document.querySelector("#capability-slider");
const chartLine = document.querySelector("#chart-line");
const chartArea = document.querySelector("#chart-area");
const chartCursor = document.querySelector("#chart-cursor");
const chartPoint = document.querySelector("#chart-point");
const chartHalo = document.querySelector("#chart-point-halo");
const chartTooltip = document.querySelector("#chart-tooltip");
const capabilityValue = document.querySelector("#capability-value");
const autonomousValue = document.querySelector("#autonomous-value");
const fallbackValue = document.querySelector("#fallback-value");
const surplusValue = document.querySelector("#surplus-value");

if (slider && chartLine && chartArea && chartCursor && chartPoint && chartHalo && chartTooltip) {
  const plot = { left: 62, right: 646, top: 42, bottom: 213 };
  const minSurplus = 1.0;
  const maxSurplus = 1.4;
  const points = scenarios.map((scenario, index) => ({
    x: plot.left + (index / (scenarios.length - 1)) * (plot.right - plot.left),
    y: plot.bottom - ((scenario.surplus - minSurplus) / (maxSurplus - minSurplus)) * (plot.bottom - plot.top),
  }));
  const path = points.map((point, index) => `${index ? "L" : "M"}${point.x.toFixed(2)} ${point.y.toFixed(2)}`).join(" ");

  chartLine.setAttribute("d", path);
  chartArea.setAttribute("d", `${path} L${plot.right} ${plot.bottom} L${plot.left} ${plot.bottom} Z`);

  const updateScenario = () => {
    const index = Number(slider.value);
    const scenario = scenarios[index];
    const point = points[index];
    const tooltipX = point.x > 500 ? point.x - 137 : point.x + 14;
    const tooltipY = Math.max(12, Math.min(point.y - 23, 164));

    capabilityValue.value = `${Math.round(scenario.floor * 100)}%`;
    autonomousValue.textContent = `${(scenario.autonomous * 100).toFixed(1)}%`;
    fallbackValue.textContent = `${(scenario.fallback * 100).toFixed(1)}%`;
    surplusValue.textContent = scenario.surplus.toFixed(3);
    document.querySelector("#autonomous-bar").style.width = `${scenario.autonomous * 100}%`;
    document.querySelector("#fallback-bar").style.width = `${scenario.fallback * 100}%`;
    chartCursor.setAttribute("x1", point.x);
    chartCursor.setAttribute("x2", point.x);
    chartPoint.setAttribute("cx", point.x);
    chartPoint.setAttribute("cy", point.y);
    chartHalo.setAttribute("cx", point.x);
    chartHalo.setAttribute("cy", point.y);
    chartTooltip.setAttribute("transform", `translate(${tooltipX} ${tooltipY})`);
    document.querySelector("#tooltip-floor").textContent = `${Math.round(scenario.floor * 100)}% capability`;
    document.querySelector("#tooltip-surplus").textContent = `${scenario.surplus.toFixed(3)} surplus units`;
  };

  slider.addEventListener("input", updateScenario);
  updateScenario();
}

const revealObserver = "IntersectionObserver" in window
  ? new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      }
    }, { threshold: 0.14 })
  : null;

if (revealObserver) {
  document.querySelectorAll(".research-card, .data-card, .model-panel").forEach((item) => {
    item.classList.add("reveal-on-scroll");
    revealObserver.observe(item);
  });
}
