import { theorems } from './proofs/theorems.mjs';
import { filterTheorems } from './proofs/library-utils.mjs';

const topicLabels = {
  allocation: 'Allocation & welfare', capability: 'Human capability', cooperation: 'Cooperation & sharing',
  dynamics: 'Nonlinear dynamics', fallback: 'Fallback & deployment', incentives: 'Incentives',
  investment: 'Investment portfolios', network: 'Network resilience', participation: 'Participation',
  risk: 'Systemic risk', withdrawal: 'Selective withdrawal'
};

const searchInput = document.getElementById('proof-search');
const topicFilter = document.getElementById('topic-filter');
const indexRoot = document.getElementById('proof-index');
const resultsRoot = document.getElementById('proof-results');
const indexCount = document.getElementById('proof-index-count');
const mathStatus = document.getElementById('math-status');

function anchorId(id) {
  return 'result-' + String(id).toLowerCase().replace(/[^a-z0-9]+/g, '-');
}

function makeElement(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = String(text);
  return node;
}

function appendSection(parent, heading, content, className = '') {
  const section = makeElement('section', ('theorem-section ' + className).trim());
  section.append(makeElement('h3', 'theorem-section-title', heading));
  section.append(content);
  parent.append(section);
  return section;
}

function makeIndexLink(item) {
  const link = makeElement('a', 'proof-index-item');
  link.href = '#' + anchorId(item.id);
  link.append(makeElement('span', 'proof-index-id', item.id));
  const copy = makeElement('span', 'proof-index-copy');
  copy.append(makeElement('strong', '', item.title));
  copy.append(makeElement('small', '', item.kind));
  link.append(copy);
  return link;
}

function makeTheoremCard(item, allById) {
  const article = makeElement('article', 'theorem-card');
  article.id = anchorId(item.id);
  const header = makeElement('div', 'theorem-card-header');
  const identity = makeElement('div', 'theorem-identity');
  identity.append(makeElement('span', 'result-kind', item.kind));
  identity.append(makeElement('span', 'result-id', item.id));
  header.append(identity);
  header.append(makeElement('span', 'result-source', item.source));
  article.append(header);
  article.append(makeElement('h2', 'theorem-title', item.title));
  article.append(makeElement('span', 'theorem-topic', topicLabels[item.topic] || item.topic));

  const assumptions = makeElement('ul', 'assumption-list');
  for (const assumption of item.assumptions) assumptions.append(makeElement('li', '', assumption));
  appendSection(article, 'Assumptions', assumptions, 'assumptions-section');
  appendSection(article, 'Formal statement', makeElement('div', 'theorem-statement', item.statement), 'statement-section');

  const proofDetails = makeElement('details', 'proof-details');
  proofDetails.append(makeElement('summary', '', 'Full proof and derivation'));
  proofDetails.append(makeElement('div', 'proof-copy', item.proof));
  appendSection(article, 'Proof', proofDetails, 'proof-section');

  const notes = makeElement('div', 'theorem-notes');
  const interpretation = makeElement('div', 'theorem-note interpretation-note');
  interpretation.append(makeElement('h3', '', 'Interpretation'), makeElement('p', '', item.interpretation));
  const limitations = makeElement('div', 'theorem-note limitations-note');
  limitations.append(makeElement('h3', '', 'Scope and limitations'), makeElement('p', '', item.limitations));
  notes.append(interpretation, limitations);
  article.append(notes);

  if (item.related && item.related.length) {
    const related = makeElement('div', 'related-results');
    related.append(makeElement('span', '', 'RELATED RESULTS'));
    const links = makeElement('div', 'related-links');
    for (const id of item.related) {
      const target = allById.get(id);
      if (!target) continue;
      const link = makeElement('a', '', id + ' · ' + target.title);
      link.href = 'proofs.html#' + anchorId(id);
      links.append(link);
    }
    related.append(links);
    article.append(related);
  }
  return article;
}

function renderMath(root) {
  const render = window.renderMathInElement;
  if (typeof render !== 'function') {
    mathStatus.hidden = false;
    mathStatus.textContent = 'The math renderer could not be loaded. Raw mathematical notation is still shown below.';
    return;
  }
  try {
    render(root, {
      delimiters: [
        { left: '\\[', right: '\\]', display: true },
        { left: '\\(', right: '\\)', display: false }
      ],
      ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code', 'option'],
      throwOnError: false,
      strict: 'ignore'
    });
    mathStatus.hidden = true;
  } catch {
    mathStatus.hidden = false;
    mathStatus.textContent = 'Some equations could not be typeset. Their original notation remains visible.';
  }
}

function render() {
  const filtered = filterTheorems(theorems, { query: searchInput.value, topic: topicFilter.value });
  const allById = new Map(theorems.map((item) => [item.id, item]));
  indexRoot.replaceChildren(...filtered.map(makeIndexLink));
  resultsRoot.replaceChildren();
  if (filtered.length === 0) {
    const empty = makeElement('div', 'proof-empty');
    empty.append(makeElement('strong', '', 'No results match these filters.'));
    empty.append(makeElement('p', '', 'Try a broader term or reset the topic filter.'));
    resultsRoot.append(empty);
  } else {
    for (const item of filtered) resultsRoot.append(makeTheoremCard(item, allById));
  }
  indexCount.textContent = 'Showing ' + filtered.length + ' of ' + theorems.length + ' results';
  renderMath(resultsRoot);
}

searchInput.addEventListener('input', render);
topicFilter.addEventListener('change', render);
document.getElementById('reset-filters').addEventListener('click', () => {
  searchInput.value = '';
  topicFilter.value = 'all';
  const autoRenderScript = document.querySelector('script[src*="auto-render.min.js"]');
if (typeof window.renderMathInElement !== 'function') {
  autoRenderScript?.addEventListener('load', () => renderMath(resultsRoot), { once: true });
}

render();

const initialHash = window.location.hash;
if (initialHash) {
  const targetId = decodeURIComponent(initialHash.slice(1));
  document.getElementById(targetId)?.scrollIntoView({ block: 'start' });
}
  searchInput.focus();
});
document.getElementById('expand-proofs').addEventListener('click', () => {
  resultsRoot.querySelectorAll('.proof-details').forEach((details) => { details.open = true; });
});
document.getElementById('collapse-proofs').addEventListener('click', () => {
  resultsRoot.querySelectorAll('.proof-details').forEach((details) => { details.open = false; });
});

render();
