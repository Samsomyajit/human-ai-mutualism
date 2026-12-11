function searchableText(item) {
  return [
    item.id, item.kind, item.title, item.source, item.topic,
    item.assumptions, item.statement, item.proof, item.interpretation, item.limitations
  ].flat(Infinity).filter(Boolean).join(' ').toLocaleLowerCase();
}

export function filterTheorems(theorems, { query = '', topic = 'all' } = {}) {
  const needle = String(query).trim().toLocaleLowerCase();
  return theorems.filter((item) => {
    const topicMatches = topic === 'all' || item.topic === topic;
    return topicMatches && (!needle || searchableText(item).includes(needle));
  });
}
