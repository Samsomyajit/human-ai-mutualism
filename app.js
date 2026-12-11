const allocationScenarios = [
  [.50,1.381597,.555556,.444444,.172222],
  [.51,1.376425,.559959,.434885,.167442],
  [.52,1.370960,.558060,.427421,.163710],
  [.53,1.365238,.556193,.419787,.159893],
  [.54,1.359246,.554360,.411978,.155989],
  [.55,1.352971,.552566,.403989,.151994],
  [.56,1.346400,.550814,.395814,.147907],
  [.57,1.339518,.549110,.387449,.143725],
  [.58,1.332311,.547456,.378887,.139444],
  [.59,1.324764,.545858,.370122,.135061],
  [.60,1.316859,.544322,.361149,.130575],
  [.61,1.308579,.542853,.351962,.125981],
  [.62,1.299906,.541456,.342553,.121277],
  [.63,1.290821,.540139,.332917,.116458],
  [.64,1.281304,.538908,.323046,.111523],
  [.65,1.271332,.537771,.312935,.106467],
  [.66,1.260884,.536735,.302575,.101287],
  [.67,1.249937,.535809,.291959,.095980],
  [.68,1.238464,.535001,.281081,.090540],
  [.69,1.226439,.534323,.269932,.084966],
  [.70,1.213836,.533783,.258504,.079252],
  [.71,1.200625,.533393,.246791,.073396],
  [.72,1.186774,.533164,.234783,.067392],
  [.73,1.172252,.533111,.222473,.061237],
  [.74,1.157025,.533245,.209853,.054926],
  [.75,1.141056,.533582,.196913,.048457],
  [.76,1.124309,.534137,.183646,.041823],
  [.77,1.106742,.534926,.170044,.035022],
  [.78,1.088315,.535968,.156097,.028049],
  [.79,1.068983,.537281,.141797,.020899],
  [.80,1.048701,.538886,.127137,.013569]
];

const networkResults = {
  random: { label: "Random", threshold: .849605, participation: 62.16, random: 1.068, degree: 1.240, spectral: 1.216 },
  small: { label: "Small world", threshold: .966347, participation: 82.11, random: 1.050, degree: 1.085, spectral: 1.050 },
  preferential: { label: "Preferential attachment", threshold: .610793, participation: 19.17, random: 1.061, degree: 1.806, spectral: 1.782 },
  modular: { label: "Modular", threshold: .851027, participation: 51.76, random: 1.065, degree: 1.233, spectral: 1.168 },
  core: { label: "Core–periphery", threshold: .551415, participation: 31.04, random: 1.074, degree: 1.645, spectral: 1.623 },
  spatial: { label: "Spatial", threshold: .778754, participation: 42.68, random: 1.069, degree: 1.306, spectral: 1.239 }
};

const byId = (id) => document.getElementById(id);
const setText = (id, value) => {
  const element = byId(id);
  if (element) element.textContent = value;
};
const setWidth = (id, value) => {
  const element = byId(id);
  if (element) element.style.width = value + "%";
};

function initializeAllocationLab() {
  const slider = byId("capability-slider");
  const line = byId("allocation-line");
  const area = byId("allocation-area");
  const cursor = byId("allocation-cursor");
  const point = byId("allocation-point");
  const halo = byId("allocation-halo");
  const tooltip = byId("allocation-tooltip");
  if (!slider || !line || !area || !cursor || !point || !halo || !tooltip) return;

  const plot = { left: 70, right: 680, top: 45, bottom: 265 };
  const toPoint = (row, index) => ({
    x: plot.left + (index / (allocationScenarios.length - 1)) * (plot.right - plot.left),
    y: plot.bottom - ((row[1] - 1.0) / .4) * (plot.bottom - plot.top)
  });
  const points = allocationScenarios.map(toPoint);
  const path = points.map((p, i) => (i ? "L" : "M") + p.x.toFixed(2) + " " + p.y.toFixed(2)).join(" ");
  line.setAttribute("d", path);
  area.setAttribute("d", path + " L" + plot.right + " " + plot.bottom + " L" + plot.left + " " + plot.bottom + " Z");

  function update() {
    const index = Math.max(0, Math.min(allocationScenarios.length - 1, Number(slider.value)));
    const row = allocationScenarios[index];
    const p = points[index];
    const human = Math.max(0, 1 - row[2] - row[3]);
    const tooltipX = p.x > 520 ? p.x - 157 : p.x + 15;
    const tooltipY = Math.max(10, Math.min(p.y - 25, 210));

    setText("capability-value", Math.round(row[0] * 100) + "%");
    setText("human-value", (human * 100).toFixed(1) + "%");
    setText("hybrid-value", (row[2] * 100).toFixed(1) + "%");
    setText("autonomous-value", (row[3] * 100).toFixed(1) + "%");
    setText("fallback-value", (row[4] * 100).toFixed(1) + "%");
    setText("surplus-value", row[1].toFixed(3));
    setWidth("human-bar", human * 100);
    setWidth("hybrid-bar", row[2] * 100);
    setWidth("autonomous-bar", row[3] * 100);
    setWidth("fallback-bar", row[4] * 100);

    cursor.setAttribute("x1", p.x);
    cursor.setAttribute("x2", p.x);
    point.setAttribute("cx", p.x);
    point.setAttribute("cy", p.y);
    halo.setAttribute("cx", p.x);
    halo.setAttribute("cy", p.y);
    tooltip.setAttribute("transform", "translate(" + tooltipX + " " + tooltipY + ")");
    setText("tooltip-floor", Math.round(row[0] * 100) + "% capability");
    setText("tooltip-surplus", row[1].toFixed(3) + " surplus units");
    slider.setAttribute("aria-valuetext", Math.round(row[0] * 100) + " percent independent capability");
  }
  slider.addEventListener("input", update);
  update();
}

function initializeEvidenceFilters() {
  const buttons = document.querySelectorAll(".filter-button");
  const cards = document.querySelectorAll(".data-card[data-category]");
  buttons.forEach((button) => {
    button.addEventListener("click", () => {
      const filter = button.dataset.filter;
      buttons.forEach((item) => {
        const active = item === button;
        item.classList.toggle("is-active", active);
        item.setAttribute("aria-pressed", active ? "true" : "false");
      });
      cards.forEach((card) => {
        card.hidden = filter !== "all" && card.dataset.category !== filter;
      });
    });
  });
}

function initializeLabTabs() {
  const tabs = document.querySelectorAll(".lab-tab");
  const panels = document.querySelectorAll(".lab-panel[data-panel]");
  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const target = tab.dataset.tab;
      tabs.forEach((item) => {
        const active = item === tab;
        item.classList.toggle("is-active", active);
        item.setAttribute("aria-selected", active ? "true" : "false");
        item.tabIndex = active ? 0 : -1;
      });
      panels.forEach((panel) => {
        const active = panel.dataset.panel === target;
        panel.hidden = !active;
        panel.classList.toggle("is-active", active);
      });
    });
  });
}

function initializeNetworkLab() {
  const topology = byId("network-topology");
  const gain = byId("coupling-slider");
  const svg = byId("network-lab-svg");
  const state = byId("network-state");
  if (!topology || !gain || !svg || !state) return;

  function update() {
    const result = networkResults[topology.value] || networkResults.preferential;
    const g = Number(gain.value);
    const margin = g / result.threshold - 1;
    const unstable = margin >= 0;

    setText("coupling-value", g.toFixed(2));
    setText("network-threshold", result.threshold.toFixed(3));
    setText("network-margin", (margin >= 0 ? "+" : "") + margin.toFixed(3));
    setText("random-protection-value", result.random.toFixed(2) + "×");
    setText("degree-protection-value", result.degree.toFixed(2) + "×");
    setText("spectral-protection-value", result.spectral.toFixed(2) + "×");
    setWidth("random-protection", Math.min(100, result.random / 2 * 100));
    setWidth("degree-protection", Math.min(100, result.degree / 2 * 100));
    setWidth("spectral-protection", Math.min(100, result.spectral / 2 * 100));

    svg.dataset.state = unstable ? "unstable" : "stable";
    state.classList.toggle("is-unstable", unstable);
    state.classList.toggle("is-stable", !unstable);
    state.innerHTML = unstable ? "<i></i> THRESHOLD CROSSED" : "<i></i> BELOW THRESHOLD";
    gain.setAttribute("aria-valuetext", "Coupling gain " + g.toFixed(2));
  }
  topology.addEventListener("change", update);
  gain.addEventListener("input", update);
  update();
}

function initializeShockLab() {
  const units = byId("shock-units");
  const buttons = document.querySelectorAll(".shock-button");
  if (!units || !buttons.length) return;

  units.innerHTML = Array.from({ length: 20 }, () => '<span class="shock-unit"></span>').join("");

  function update(mode) {
    const common = mode === "common";
    units.dataset.mode = mode;
    units.setAttribute("aria-label", common
      ? "Twenty units exposed to one shared provider shock"
      : "Twenty units with separate independent outage risks");
    buttons.forEach((button) => {
      const active = button.dataset.shock === mode;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", active ? "true" : "false");
    });
    setText("shock-mode-label", common ? "SHARED PROVIDER EVENT" : "INDEPENDENT EVENTS");
    setText("shock-variance", common ? "19.0" : "0.95");
    setText("shock-tail", common ? "0.050 (5%)" : "1.13 × 10⁻⁸");
    setText("shock-explanation", common
      ? "A single provider event can affect all 20 units together. The chance of 10 or more simultaneous outages is 5%, despite the same expected count."
      : "Independent risks diversify across units. The probability of 10 or more simultaneous outages is approximately 1.13 × 10⁻⁸.");
  }
  buttons.forEach((button) => button.addEventListener("click", () => update(button.dataset.shock)));
  update("independent");
}

function initializeCooperationLab() {
  const slider = byId("discount-slider");
  const status = byId("cooperation-status");
  if (!slider || !status) return;
  const threshold = .5;

  function update() {
    const beta = Number(slider.value);
    const sustained = beta >= threshold;
    setText("discount-value", beta.toFixed(2));
    status.classList.toggle("is-sustained", sustained);
    status.classList.toggle("is-not-sustained", !sustained);
    status.innerHTML = sustained
      ? "<i></i><strong>Incentive condition met</strong><span>β is at or above the threshold.</span>"
      : "<i></i><strong>Incentive condition not met</strong><span>β is below the threshold.</span>";
    slider.setAttribute("aria-valuetext", "Discount factor " + beta.toFixed(2));
  }
  slider.addEventListener("input", update);
  update();
}

function initializeRevealAnimations() {
  const items = document.querySelectorAll(".research-card, .data-card, .lab-shell, .boundary-list article");
  if (!("IntersectionObserver" in window)) return;
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: .12 });
  items.forEach((item) => {
    item.classList.add("reveal-on-scroll");
    observer.observe(item);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initializeAllocationLab();
  initializeEvidenceFilters();
  initializeLabTabs();
  initializeNetworkLab();
  initializeShockLab();
  initializeCooperationLab();
  initializeRevealAnimations();
});