/* Keep existing deep links usable when an optional reading layer is closed. */
function revealGuideFragment() {
  if (!location.hash) return;
  let key;
  try { key = decodeURIComponent(location.hash.slice(1)); }
  catch { return; }
  const target = document.getElementById(key);
  if (!target) return;
  let changed = false;
  for (let parent = target.parentElement; parent; parent = parent.parentElement) {
    if (parent.matches('details:not([open])')) {
      parent.open = true;
      changed = true;
    }
  }
  if (changed) requestAnimationFrame(() => target.scrollIntoView());
}

revealGuideFragment();
window.addEventListener('hashchange', revealGuideFragment);

const radarSearch = document.getElementById('radar-catalogue-search');
if (radarSearch) {
  const field = radarSearch.querySelector('input');
  const status = radarSearch.querySelector('[role="status"]');
  const rows = Array.from(document.querySelectorAll('.tech-radar-article table tbody tr'))
    .filter(row => row.querySelector('th[scope="row"]'))
    .map(row => {
      const product = row.querySelector('th[scope="row"]').cloneNode(true);
      product.querySelectorAll('.cell-label').forEach(label => label.remove());
      return {row, name: product.textContent.toLowerCase()};
    });
  function filterRadar() {
    const needle = field.value.trim().toLowerCase();
    let matches = 0;
    for (const {row, name} of rows) {
      row.hidden = !name.includes(needle);
      if (!row.hidden) matches++;
    }
    status.textContent = needle
      ? `${matches} matching product ${matches === 1 ? 'row' : 'rows'}.`
      : `Showing all ${rows.length} product rows.`;
  }
  radarSearch.hidden = false;
  filterRadar();
  field.addEventListener('input', filterRadar);
  field.addEventListener('search', filterRadar);
}
