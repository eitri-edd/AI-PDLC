const navigation = document.querySelector('.site-navigation');
const pageLayout = document.querySelector('.page-layout');
const navSummary = navigation?.querySelector('summary');

function syncNavigationState() {
  if (!navigation) return;
  const isCollapsed = !navigation.open;
  if (pageLayout) {
    pageLayout.classList.toggle('sidebar-collapsed', isCollapsed);
  }
  if (navSummary) {
    navSummary.setAttribute(
      'title',
      isCollapsed ? 'Expand guide navigation' : 'Collapse guide navigation'
    );
    navSummary.setAttribute(
      'aria-label',
      isCollapsed ? 'Expand guide navigation' : 'Collapse guide navigation'
    );
  }
}

if (navigation) {
  // Keep the desktop rail open, but start the single-column layout with the
  // disclosure closed so article content is visible first on smaller screens.
  const singleColumnNavigation = window.matchMedia('(max-width: 1099px)');
  navigation.open = !singleColumnNavigation.matches;
  syncNavigationState();
  navigation.addEventListener('toggle', syncNavigationState);
  navigation.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navigation.open) {
      navigation.open = false;
      navSummary?.focus();
    }
  });
}

const contentsLinks = [...document.querySelectorAll('.page-contents a')];
const sections = contentsLinks.map((link) => document.querySelector(link.hash)).filter(Boolean);
function updateContents() {
  let active = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= window.innerHeight * 0.35) active = section;
  }
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 4) {
    active = sections[sections.length - 1];
  }
  for (const link of contentsLinks) {
    if (active && link.hash === `#${active.id}`) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
}

// Ensure shared SVG gradients and refined arrowheads exist on every page with diagrams.
function ensureSharedDiagramDefs() {
  const svgNS = 'http://www.w3.org/2000/svg';
  let defsSvg = document.querySelector('.diagram-defs');
  if (!defsSvg && document.querySelector('.concept-figure svg, .agent-flow svg')) {
    defsSvg = document.createElementNS(svgNS, 'svg');
    defsSvg.setAttribute('class', 'diagram-defs');
    defsSvg.setAttribute('width', '0');
    defsSvg.setAttribute('height', '0');
    defsSvg.setAttribute('aria-hidden', 'true');
    defsSvg.setAttribute('focusable', 'false');
    document.body.prepend(defsSvg);
  }
  if (!defsSvg) return;

  let defs = defsSvg.querySelector('defs');
  if (!defs) {
    defs = document.createElementNS(svgNS, 'defs');
    defsSvg.appendChild(defs);
  }

  if (!defs.querySelector('#arrow')) {
    defs.insertAdjacentHTML(
      'beforeend',
      `<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 10 5 0 10Z" fill="#475569"/></marker>
      <marker id="arrow-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 10 5 0 10Z" fill="#007568"/></marker>`
    );
  }
  if (!defs.querySelector('#d-grad-node')) {
    defs.insertAdjacentHTML(
      'beforeend',
      `<linearGradient id="d-grad-node" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#ffffff"/>
        <stop offset="100%" stop-color="#f6f9f8"/>
      </linearGradient>
      <linearGradient id="d-grad-accent" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#edfaf7"/>
        <stop offset="100%" stop-color="#ccf1e9"/>
      </linearGradient>`
    );
  }
  if (!defs.querySelector('#d-grad-decision')) {
    defs.insertAdjacentHTML(
      'beforeend',
      `<linearGradient id="d-grad-decision" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#fbffea"/>
        <stop offset="100%" stop-color="#ebf9b7"/>
      </linearGradient>`
    );
  }
  if (!defs.querySelector('#iso-grad-top')) {
    defs.insertAdjacentHTML(
      'beforeend',
      `<linearGradient id="iso-grad-top" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ffffff"/>
        <stop offset="100%" stop-color="#eef6f5"/>
      </linearGradient>
      <linearGradient id="iso-grad-left" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#dbeae8"/>
        <stop offset="100%" stop-color="#c4dbd7"/>
      </linearGradient>
      <linearGradient id="iso-grad-right" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#a3c8c1"/>
        <stop offset="100%" stop-color="#85aea8"/>
      </linearGradient>
      <linearGradient id="iso-grad-accent-top" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#50c9b6"/>
        <stop offset="100%" stop-color="#007568"/>
      </linearGradient>
      <linearGradient id="iso-grad-accent-left" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#007568"/>
        <stop offset="100%" stop-color="#007568"/>
      </linearGradient>
      <linearGradient id="iso-grad-accent-right" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#005b52"/>
        <stop offset="100%" stop-color="#103436"/>
      </linearGradient>
      <linearGradient id="iso-grad-decision-top" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ccf1e9"/>
        <stop offset="100%" stop-color="#dbf491"/>
      </linearGradient>
      <linearGradient id="iso-grad-decision-left" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#a2dba1"/>
        <stop offset="100%" stop-color="#398e79"/>
      </linearGradient>
      <linearGradient id="iso-grad-decision-right" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#007568"/>
        <stop offset="100%" stop-color="#007568"/>
      </linearGradient>
      <linearGradient id="iso-floor-grad" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ffffff"/>
        <stop offset="100%" stop-color="#eff7f5"/>
      </linearGradient>`
    );
  }
}

// Enhance diagrams with clean 2D View (original) + Isoflow-style isometric 3D View, plus Replay/Pause controls.
const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

const ISO_COS = 0.8660254;
const ISO_SIN = 0.5;

// Node treatments that become isometric prisms, in 2D source order. Accent blocks can
// appear without the base node class, so they are listed explicitly.
const DIAGRAM_NODE_SELECTOR = '.d-node, .d-node-accent, .d-decision, .d-planned, .node';

// Smallest 2D label size, in rendered pixels, that still reads comfortably. A figure whose
// smallest text would fall below it gets a minimum width, so a dense diagram scrolls inside
// its own frame instead of shrinking its labels. The scale is capped so an overview matrix
// stays a matrix rather than becoming a very wide strip.
const LEGIBLE_TEXT_PX = 12;
const MAX_LEGIBLE_SCALE = 1.6;

// Each isometric view owns a floor-grid pattern aligned to its own plate corner.
let isoGridSeq = 0;

function isoProject(x, y, z = 0) {
  return [(x - y) * ISO_COS, (x + y) * ISO_SIN - z];
}

function parsePolygonPoints(pointsStr) {
  if (!pointsStr) return [];
  const nums = pointsStr
    .trim()
    .split(/[\s,]+/)
    .map(Number)
    .filter((n) => !Number.isNaN(n));
  const pts = [];
  for (let i = 0; i + 1 < nums.length; i += 2) {
    pts.push([nums[i], nums[i + 1]]);
  }
  return pts;
}

function getShapeBox(el) {
  const tag = el.tagName.toLowerCase();
  if (tag === 'rect') {
    const x = parseFloat(el.getAttribute('x') || '0');
    const y = parseFloat(el.getAttribute('y') || '0');
    const w = parseFloat(el.getAttribute('width') || '0');
    const h = parseFloat(el.getAttribute('height') || '0');
    return { x, y, w, h, cx: x + w / 2, cy: y + h / 2 };
  }
  if (tag === 'polygon') {
    const pts = parsePolygonPoints(el.getAttribute('points'));
    if (!pts.length) return null;
    const xs = pts.map((p) => p[0]);
    const ys = pts.map((p) => p[1]);
    const minX = Math.min(...xs);
    const maxX = Math.max(...xs);
    const minY = Math.min(...ys);
    const maxY = Math.max(...ys);
    return {
      x: minX,
      y: minY,
      w: maxX - minX,
      h: maxY - minY,
      cx: (minX + maxX) / 2,
      cy: (minY + maxY) / 2,
      pts,
    };
  }
  return null;
}

function parseSvgPathToPoints(d) {
  if (!d) return [];
  const tokens = d.match(/[a-zA-Z]|-?\d*\.?\d+(?:e[-+]?\d+)?/g);
  if (!tokens) return [];
  const pts = [];
  let cmd = '';
  let x = 0;
  let y = 0;
  let sx = 0;
  let sy = 0;
  let i = 0;
  const num = () => parseFloat(tokens[i++]);

  while (i < tokens.length) {
    if (/^[a-zA-Z]$/.test(tokens[i])) {
      cmd = tokens[i++];
    }
    switch (cmd) {
      case 'M':
        x = num();
        y = num();
        sx = x;
        sy = y;
        pts.push([x, y]);
        cmd = 'L';
        break;
      case 'm':
        x += num();
        y += num();
        sx = x;
        sy = y;
        pts.push([x, y]);
        cmd = 'l';
        break;
      case 'L':
        x = num();
        y = num();
        pts.push([x, y]);
        break;
      case 'l':
        x += num();
        y += num();
        pts.push([x, y]);
        break;
      case 'H':
        x = num();
        pts.push([x, y]);
        break;
      case 'h':
        x += num();
        pts.push([x, y]);
        break;
      case 'V':
        y = num();
        pts.push([x, y]);
        break;
      case 'v':
        y += num();
        pts.push([x, y]);
        break;
      case 'Q': {
        const cx = num();
        const cy = num();
        const nx = num();
        const ny = num();
        pts.push([(x + 2 * cx + nx) / 4, (y + 2 * cy + ny) / 4]);
        x = nx;
        y = ny;
        pts.push([x, y]);
        break;
      }
      case 'C': {
        const c1x = num();
        const c1y = num();
        const c2x = num();
        const c2y = num();
        const nx = num();
        const ny = num();
        pts.push([(x + 3 * c1x + 3 * c2x + nx) / 8, (y + 3 * c1y + 3 * c2y + ny) / 8]);
        x = nx;
        y = ny;
        pts.push([x, y]);
        break;
      }
      case 'Z':
      case 'z':
        pts.push([sx, sy]);
        x = sx;
        y = sy;
        break;
      default:
        i++;
        break;
    }
  }
  return pts;
}

// Zone titles can be long; wrap them to at most two lines so the isometric plate stays compact.
function wrapZoneLabel(text, maxChars = 42) {
  if (text.length <= maxChars) return [text];
  const lines = [];
  let current = '';
  text.split(/\s+/).forEach((word) => {
    if (!current) {
      current = word;
    } else if ((current + ' ' + word).length <= maxChars) {
      current += ' ' + word;
    } else {
      lines.push(current);
      current = word;
    }
  });
  if (current) lines.push(current);
  if (lines.length <= 2) return lines;
  return [lines[0], `${lines[1]}…`];
}

// Wrap isometric callout titles into at most two clean lines of up to maxChars characters.
function wrapIsoLabel(text, maxChars = 22) {
  const clean = String(text || '').trim();
  if (clean.length <= maxChars) return [clean];
  const lines = [];
  let current = '';
  clean.split(/\s+/).forEach((word) => {
    if (!current) {
      current = word;
    } else if ((current + ' ' + word).length <= maxChars) {
      current += ' ' + word;
    } else {
      lines.push(current);
      current = word;
    }
  });
  if (current) lines.push(current);
  if (lines.length <= 2) return lines;
  const second = lines[1].length >= maxChars ? lines[1].slice(0, maxChars - 1).trimEnd() : lines[1];
  return [lines[0], `${second}…`];
}

function pointsAttr(pts) {
  return pts.map(([px, py]) => `${px.toFixed(1)},${py.toFixed(1)}`).join(' ');
}

function getNodeLabel(svg, node) {
  let sibling = node.nextElementSibling;
  let hops = 0;
  while (sibling && hops < 4) {
    if (sibling.classList?.contains('d-title')) {
      return sibling.textContent.trim();
    }
    sibling = sibling.nextElementSibling;
    hops++;
  }
  return '';
}

function buildIsometric3DSvg(sourceSvg, svgNS, options = {}) {
  const { isStatic = false } = options;
  const isoSvg = document.createElementNS(svgNS, 'svg');
  isoSvg.setAttribute('class', 'iso-3d-svg');
  isoSvg.setAttribute('role', 'img');
  const titleEl = sourceSvg.querySelector('title');
  if (titleEl) {
    const t = document.createElementNS(svgNS, 'title');
    t.textContent = `${titleEl.textContent} (3D isometric view)`;
    isoSvg.appendChild(t);
  }

  let minX = Infinity;
  let minY = Infinity;
  let maxX = -Infinity;
  let maxY = -Infinity;
  const track = (px, py) => {
    if (px < minX) minX = px;
    if (py < minY) minY = py;
    if (px > maxX) maxX = px;
    if (py > maxY) maxY = py;
  };
  const trackPts = (pts) => pts.forEach(([px, py]) => track(px, py));

  const floorLayer = document.createElementNS(svgNS, 'g');
  floorLayer.setAttribute('class', 'iso-floor');
  floorLayer.setAttribute('aria-hidden', 'true');

  const zonesLayer = document.createElementNS(svgNS, 'g');
  const connectorsLayer = document.createElementNS(svgNS, 'g');
  const prismsLayer = document.createElementNS(svgNS, 'g');
  const arrowsLayer = document.createElementNS(svgNS, 'g');
  const labelsLayer = document.createElementNS(svgNS, 'g');
  isoSvg.append(floorLayer, zonesLayer, connectorsLayer, prismsLayer, arrowsLayer, labelsLayer);

  // Source-space bounds of everything that lands on the isometric floor, so the plate
  // frames the model instead of a grid filling the whole viewBox.
  let srcMinX = Infinity;
  let srcMinY = Infinity;
  let srcMaxX = -Infinity;
  let srcMaxY = -Infinity;
  const trackSrc = (px, py) => {
    if (px < srcMinX) srcMinX = px;
    if (py < srcMinY) srcMinY = py;
    if (px > srcMaxX) srcMaxX = px;
    if (py > srcMaxY) srcMaxY = py;
  };

  // Collect all text elements from source SVG so we can attach them to nodes/zones cleanly
  const sourceTexts = [...sourceSvg.querySelectorAll('text')].map((el) => ({
    el,
    x: parseFloat(el.getAttribute('x') || '0'),
    y: parseFloat(el.getAttribute('y') || '0'),
    text: el.textContent.trim(),
    isTitle: el.classList.contains('d-title') || el.classList.contains('label'),
    isSub:
      el.classList.contains('d-sub') ||
      el.classList.contains('small') ||
      (!el.classList.length && el.textContent.trim().length > 0),
    isLabel: el.classList.contains('d-label') || el.classList.contains('d-label-accent'),
    isAccentLabel: el.classList.contains('d-label-accent'),
    used: false,
  }));

  // 1. Collect node descriptors first so connectors can snap cleanly to 3D prism edges
  const sourceNodes = [...sourceSvg.querySelectorAll(DIAGRAM_NODE_SELECTOR)];
  const prismSpecs = sourceNodes
    .map((node, origIndex) => {
      const box = getShapeBox(node);
      if (!box || box.w <= 0 || box.h <= 0) return null;
      trackSrc(box.x, box.y);
      trackSrc(box.x + box.w, box.y + box.h);

      const pad = 6;
      const insideTexts = sourceTexts.filter(
        (t) =>
          !t.used &&
          !t.isLabel &&
          t.x >= box.x - pad &&
          t.x <= box.x + box.w + pad &&
          t.y >= box.y - pad &&
          t.y <= box.y + box.h + pad
      );
      insideTexts.forEach((t) => {
        t.used = true;
      });

      const title =
        insideTexts.find((t) => t.isTitle)?.text ||
        insideTexts[0]?.text ||
        getNodeLabel(sourceSvg, node) ||
        `Step ${origIndex + 1}`;
      const sub = insideTexts.find((t) => t.isSub && t.text !== title)?.text || '';

      const isAccent = node.classList.contains('d-node-accent') || node.classList.contains('node-human');
      const isDecision = node.classList.contains('d-decision');
      const isPlanned = node.classList.contains('d-planned');
      const pw = Math.max(40, Math.min(76, box.w * 0.48));
      const ph = Math.max(36, Math.min(60, box.h * 0.62));

      return {
        origIndex,
        box,
        pw,
        ph,
        x0: box.cx - pw / 2,
        y0: box.cy - ph / 2,
        x1: box.cx + pw / 2,
        y1: box.cy + ph / 2,
        title,
        sub,
        isAccent,
        isDecision,
        isPlanned,
        depth: box.cx + box.cy,
      };
    })
    .filter(Boolean);

  // Dense figures get proportionally smaller labels so cards can stay next to their blocks.
  const topCentres = prismSpecs.map((s) => isoProject(s.box.cx, s.box.cy, 24));
  let minGap = Infinity;
  for (let i = 0; i < topCentres.length; i += 1) {
    for (let j = i + 1; j < topCentres.length; j += 1) {
      const gap = Math.hypot(topCentres[i][0] - topCentres[j][0], topCentres[i][1] - topCentres[j][1]);
      if (gap < minGap) minGap = gap;
    }
  }
  const typeScale = Number.isFinite(minGap) ? Math.max(0.72, Math.min(1, minGap / 95)) : 1;
  isoSvg.style.setProperty('--iso-type', typeScale.toFixed(3));

  // Snap a connector endpoint from the 2D node's outer edge inward to the 3D prism's footprint edge
  const snapEndpointToPrism = (pt) => {
    const [px, py] = pt;
    for (const s of prismSpecs) {
      const b = s.box;
      if (px >= b.x - 14 && px <= b.x + b.w + 14 && py >= b.y - 14 && py <= b.y + b.h + 14) {
        const clampedX = Math.max(s.x0, Math.min(s.x1, px));
        const clampedY = Math.max(s.y0, Math.min(s.y1, py));
        return [clampedX, clampedY];
      }
    }
    return pt;
  };

  // 2. Project enclosing zones (.d-group, .d-boundary, .frame) flat onto the isometric floor + zone header labels
  sourceSvg.querySelectorAll('.d-group, .d-boundary, .frame').forEach((zone) => {
    const box = getShapeBox(zone);
    if (!box || box.w <= 0 || box.h <= 0) return;
    trackSrc(box.x, box.y);
    trackSrc(box.x + box.w, box.y + box.h);
    const polyPts = [
      isoProject(box.x, box.y, 0),
      isoProject(box.x + box.w, box.y, 0),
      isoProject(box.x + box.w, box.y + box.h, 0),
      isoProject(box.x, box.y + box.h, 0),
    ];
    trackPts(polyPts);
    const poly = document.createElementNS(svgNS, 'polygon');
    poly.setAttribute('points', pointsAttr(polyPts));
    poly.setAttribute(
      'class',
      zone.classList.contains('d-boundary') || zone.classList.contains('frame')
        ? 'iso-zone-boundary'
        : 'iso-zone-fill'
    );
    zonesLayer.appendChild(poly);

    // Find any unused zone title text near the top of this zone and render it cleanly along the zone corner
    const zoneTitle = sourceTexts.find(
      (t) =>
        !t.used &&
        (t.isTitle || t.isLabel) &&
        t.x >= box.x &&
        t.x <= box.x + box.w &&
        t.y >= box.y &&
        t.y <= box.y + 44
    );
    if (zoneTitle) {
      zoneTitle.used = true;
      const [zx, zy] = isoProject(box.x + box.w, box.y + box.h + 18, 0);
      const lines = wrapZoneLabel(zoneTitle.text);
      const lineH = 19 * typeScale;
      const half = Math.max(64, Math.max(...lines.map((line) => line.length)) * 5.6 * typeScale + 8 * typeScale);
      track(zx - half, zy - (lines.length - 1) * lineH - 18 * typeScale);
      track(zx + half, zy + 6 * typeScale);
      const zLbl = document.createElementNS(svgNS, 'text');
      zLbl.setAttribute('x', zx.toFixed(1));
      zLbl.setAttribute('y', (zy - (lines.length - 1) * lineH).toFixed(1));
      zLbl.setAttribute('text-anchor', 'middle');
      zLbl.setAttribute('class', 'iso-zone-label');
      lines.forEach((line, index) => {
        const tspan = document.createElementNS(svgNS, 'tspan');
        tspan.setAttribute('x', zx.toFixed(1));
        if (index > 0) tspan.setAttribute('dy', String(lineH));
        tspan.textContent = line;
        zLbl.appendChild(tspan);
      });
      zonesLayer.appendChild(zLbl);
    }
  });

  // 3. Project forward and feedback connectors onto the isometric floor plane (snapped to prism edges)
  const isoLines = [];
  const isoArrows = [];
  const connectorPolylines = [];
  const sourceLines = [...sourceSvg.querySelectorAll('path.d-line, path.route')];
  sourceLines.forEach((line, index) => {
    if (line.getAttribute('style')?.includes('fill:')) return;
    const rawPts = parseSvgPathToPoints(line.getAttribute('d'));
    if (rawPts.length < 2) return;
    const pts2d = rawPts.map((p) => [p[0], p[1]]);
    pts2d[0] = snapEndpointToPrism(pts2d[0]);
    pts2d[pts2d.length - 1] = snapEndpointToPrism(pts2d[pts2d.length - 1]);
    pts2d.forEach(([px, py]) => trackSrc(px, py));
    const ptsIso = pts2d.map(([px, py]) => isoProject(px, py, 2));

    const isDash = line.classList.contains('d-dash') || line.hasAttribute('stroke-dasharray');
    const isAccent = line.classList.contains('d-line-accent');
    const hasEndArrow = Boolean(line.getAttribute('marker-end') || line.classList.contains('route'));
    const hasStartArrow = Boolean(line.getAttribute('marker-start'));

    // Arrowheads are their own polygons above the prisms: a floor-level marker vanishes
    // behind any block that a route arrives at from behind.
    const buildArrow = (tip, from) => {
      const len = Math.hypot(tip[0] - from[0], tip[1] - from[1]);
      if (len < 0.5) return null;
      const ux = (tip[0] - from[0]) / len;
      const uy = (tip[1] - from[1]) / len;
      const back = Math.min(10 * typeScale, len * 0.6);
      const base = [tip[0] - ux * back, tip[1] - uy * back];
      const half = 5.6 * typeScale;
      const tri = [tip, [base[0] - uy * half, base[1] + ux * half], [base[0] + uy * half, base[1] - ux * half]];
      trackPts(tri);
      const el = document.createElementNS(svgNS, 'polygon');
      el.setAttribute('points', pointsAttr(tri));
      el.setAttribute('class', isAccent ? 'iso-arrowhead iso-arrowhead-accent' : 'iso-arrowhead');
      arrowsLayer.appendChild(el);
      return base;
    };

    const distinctNeighbour = (fromIndex, step) => {
      let i = fromIndex + step;
      while (i >= 0 && i < ptsIso.length) {
        if (Math.hypot(ptsIso[fromIndex][0] - ptsIso[i][0], ptsIso[fromIndex][1] - ptsIso[i][1]) >= 0.5) return i;
        i += step;
      }
      return -1;
    };

    let arrowEl = null;
    if (hasEndArrow) {
      const prev = distinctNeighbour(ptsIso.length - 1, -1);
      if (prev >= 0) {
        const base = buildArrow(ptsIso[ptsIso.length - 1], ptsIso[prev]);
        if (base) {
          ptsIso[ptsIso.length - 1] = base;
          arrowEl = arrowsLayer.lastElementChild;
        }
      }
    }
    if (hasStartArrow) {
      const next = distinctNeighbour(0, 1);
      if (next >= 0) {
        const base = buildArrow(ptsIso[0], ptsIso[next]);
        if (base) ptsIso[0] = base;
      }
    }

    trackPts(ptsIso);
    connectorPolylines.push(ptsIso);
    const dIso = ptsIso
      .map(([px, py], i) => `${i === 0 ? 'M' : 'L'}${px.toFixed(1)} ${py.toFixed(1)}`)
      .join(' ');

    const pathEl = document.createElementNS(svgNS, 'path');
    pathEl.setAttribute('d', dIso);
    const cls = [
      'iso-connector',
      isAccent ? 'iso-connector-accent' : '',
      isDash ? 'iso-connector-dash' : '',
    ]
      .filter(Boolean)
      .join(' ');
    pathEl.setAttribute('class', cls);
    connectorsLayer.appendChild(pathEl);
    isoLines.push(pathEl);
    isoArrows.push(arrowEl);

    if (!isDash && !isStatic) {
      const pulse = document.createElementNS(svgNS, 'path');
      pulse.setAttribute('d', dIso);
      pulse.setAttribute('class', 'iso-flow-pulse');
      pulse.setAttribute('aria-hidden', 'true');
      pulse.style.animationDelay = `${(index * 0.22).toFixed(2)}s`;
      connectorsLayer.appendChild(pulse);

      const orb = document.createElementNS(svgNS, 'circle');
      orb.setAttribute('r', isAccent ? '3.8' : '3.1');
      orb.setAttribute('aria-hidden', 'true');
      orb.setAttribute('class', isAccent ? 'iso-signal-orb iso-signal-orb-accent' : 'iso-signal-orb');
      const motion = document.createElementNS(svgNS, 'animateMotion');
      motion.setAttribute('dur', isAccent ? '2.4s' : '2.9s');
      motion.setAttribute('begin', `${(index * 0.28).toFixed(2)}s`);
      motion.setAttribute('repeatCount', 'indefinite');
      motion.setAttribute('path', dIso);
      orb.appendChild(motion);
      connectorsLayer.appendChild(orb);
    }
  });

  // 4. Sort back-to-front (Painter's algorithm) for true 3D occlusion
  const sortedPrisms = [...prismSpecs].sort((a, b) => a.depth - b.depth);
  const isoNodeGroups = new Array(sourceNodes.length);
  const isoCalloutGroups = new Array(sourceNodes.length);
  const occupiedLabelBoxes = [];
  const prismBoxes = [];
  const boxOverlaps = (a, b, padX = 6, padY = 5) =>
    a.x1 < b.x2 + padX && a.x2 > b.x1 - padX && a.y1 < b.y2 + padY && a.y2 > b.y1 - padY;
  const overlapArea = (a, b, padX = 6, padY = 5) => {
    const ox = Math.min(a.x2 + padX, b.x2 + padX) - Math.max(a.x1 - padX, b.x1 - padX);
    const oy = Math.min(a.y2 + padY, b.y2 + padY) - Math.max(a.y1 - padY, b.y1 - padY);
    return ox > 0 && oy > 0 ? ox * oy : 0;
  };
  const samplePolylineAt = (pts, frac) => {
    let total = 0;
    const segs = [];
    for (let i = 0; i < pts.length - 1; i += 1) {
      const dx = pts[i + 1][0] - pts[i][0];
      const dy = pts[i + 1][1] - pts[i][1];
      const len = Math.hypot(dx, dy);
      if (len > 0.5) {
        segs.push({ x1: pts[i][0], y1: pts[i][1], dx, dy, len });
        total += len;
      }
    }
    if (!segs.length || total <= 0) return null;
    let target = total * frac;
    for (const s of segs) {
      if (target <= s.len || s === segs[segs.length - 1]) {
        const t = Math.max(0, Math.min(1, target / s.len));
        return {
          x: s.x1 + s.dx * t,
          y: s.y1 + s.dy * t,
          nx: -s.dy / s.len,
          ny: s.dx / s.len,
        };
      }
      target -= s.len;
    }
    return null;
  };
  const pointToPolylineDist = (pts, px, py) => {
    let best = Infinity;
    for (let i = 0; i < pts.length - 1; i += 1) {
      const [x1, y1] = pts[i];
      const [x2, y2] = pts[i + 1];
      const dx = x2 - x1;
      const dy = y2 - y1;
      const lenSq = dx * dx + dy * dy;
      const t = lenSq > 0 ? Math.max(0, Math.min(1, ((px - x1) * dx + (py - y1) * dy) / lenSq)) : 0;
      const d = Math.hypot(px - (x1 + t * dx), py - (y1 + t * dy));
      if (d < best) best = d;
    }
    return best;
  };

  // Register zone label positions so callouts and edge pills avoid them too
  zonesLayer.querySelectorAll('.iso-zone-label').forEach((zLbl) => {
    const zx = parseFloat(zLbl.getAttribute('x') || '0');
    const zy = parseFloat(zLbl.getAttribute('y') || '0');
    const spans = [...zLbl.querySelectorAll('tspan')];
    const lineCount = spans.length || 1;
    const longest = Math.max(...spans.map((t) => t.textContent.length), zLbl.textContent.length / lineCount);
    const zw = Math.max(128, longest * 11.2 * typeScale + 16 * typeScale);
    occupiedLabelBoxes.push({
      x1: zx - zw / 2,
      y1: zy - 18 * typeScale,
      x2: zx + zw / 2,
      y2: zy + (lineCount - 1) * 19 * typeScale + 6 * typeScale,
    });
  });

  // Pass 4a: Render all 3D prisms first and record their projected bounding boxes
  const prismMeta = [];
  sortedPrisms.forEach((spec) => {
    const { box, pw, ph, x0, y0, x1, y1, title, sub, isAccent, isDecision, isPlanned, origIndex } = spec;
    const g = document.createElementNS(svgNS, 'g');
    const cls = [
      'iso-node-group',
      isAccent ? 'iso-node-accent' : '',
      isDecision ? 'iso-node-decision' : '',
      isPlanned ? 'iso-node-planned' : '',
    ]
      .filter(Boolean)
      .join(' ');
    g.setAttribute('class', cls);
    g.setAttribute('tabindex', '0');
    g.setAttribute('role', 'button');
    g.setAttribute('aria-pressed', 'false');
    g.setAttribute(
      'aria-label',
      title ? (sub ? `${title} — ${sub}` : title) : `Step ${origIndex + 1}`
    );
    g.dataset.stepIndex = String(origIndex);

    const height = isAccent ? 34 : isDecision ? 31 : 24;
    let prismPts = [];

    if (isDecision) {
      // Chamfered 8-sided isometric prism for Decision Gates
      const c = Math.min(pw, ph) * 0.24;
      const base2d = [
        [x0 + c, y0],
        [x1 - c, y0],
        [x1, y0 + c],
        [x1, y1 - c],
        [x1 - c, y1],
        [x0 + c, y1],
        [x0, y1 - c],
        [x0, y0 + c],
      ];
      const botIso = base2d.map(([px, py]) => isoProject(px, py, 0));
      const topIso = base2d.map(([px, py]) => isoProject(px, py, height));
      const shdIso = base2d.map(([px, py]) => {
        const [sx, sy] = isoProject(px, py, 0);
        return [sx + 4, sy + 7];
      });
      prismPts = [...botIso, ...topIso];
      trackPts([...botIso, ...topIso, ...shdIso]);

      const shadow = document.createElementNS(svgNS, 'polygon');
      shadow.setAttribute('points', pointsAttr(shdIso));
      shadow.setAttribute('class', 'iso-shadow');
      g.appendChild(shadow);

      // Draw front-facing vertical faces (indices 2..6 in isometric view)
      const frontFaces = [
        [2, 3, 'iso-face-right'],
        [3, 4, 'iso-face-right'],
        [4, 5, 'iso-face-left'],
        [5, 6, 'iso-face-left'],
      ];
      frontFaces.forEach(([a, b, fCls]) => {
        const face = document.createElementNS(svgNS, 'polygon');
        face.setAttribute('points', pointsAttr([topIso[a], topIso[b], botIso[b], botIso[a]]));
        face.setAttribute('class', fCls);
        g.appendChild(face);
      });

      const topFace = document.createElementNS(svgNS, 'polygon');
      topFace.setAttribute('points', pointsAttr(topIso));
      topFace.setAttribute('class', 'iso-face-top');
      g.appendChild(topFace);
    } else {
      // Crisp 3D Rectangular Isometric Prism
      const b0 = isoProject(x0, y0, 0);
      const b1 = isoProject(x1, y0, 0);
      const b2 = isoProject(x1, y1, 0);
      const b3 = isoProject(x0, y1, 0);
      const t0 = isoProject(x0, y0, height);
      const t1 = isoProject(x1, y0, height);
      const t2 = isoProject(x1, y1, height);
      const t3 = isoProject(x0, y1, height);
      const shd = [b0, b1, b2, b3].map(([sx, sy]) => [sx + 5, sy + 7]);
      prismPts = [b0, b1, b2, b3, t0, t1, t2, t3];
      trackPts([...prismPts, ...shd]);

      const shadow = document.createElementNS(svgNS, 'polygon');
      shadow.setAttribute('points', pointsAttr(shd));
      shadow.setAttribute('class', 'iso-shadow');
      g.appendChild(shadow);

      const leftFace = document.createElementNS(svgNS, 'polygon');
      leftFace.setAttribute('points', pointsAttr([t3, t2, b2, b3]));
      leftFace.setAttribute('class', 'iso-face-left');
      g.appendChild(leftFace);

      const rightFace = document.createElementNS(svgNS, 'polygon');
      rightFace.setAttribute('points', pointsAttr([t2, t1, b1, b2]));
      rightFace.setAttribute('class', 'iso-face-right');
      g.appendChild(rightFace);

      const topFace = document.createElementNS(svgNS, 'polygon');
      topFace.setAttribute('points', pointsAttr([t0, t1, t2, t3]));
      topFace.setAttribute('class', 'iso-face-top');
      g.appendChild(topFace);
    }

    const pXs = prismPts.map((p) => p[0]);
    const pYs = prismPts.map((p) => p[1]);
    prismBoxes.push({
      x1: Math.min(...pXs),
      y1: Math.min(...pYs),
      x2: Math.max(...pXs),
      y2: Math.max(...pYs),
    });

    // Subtle step number monogram on the top face of the 3D block
    const [topCx, topCy] = isoProject(box.cx, box.cy, height);
    const badge = document.createElementNS(svgNS, 'text');
    badge.setAttribute('x', topCx.toFixed(1));
    badge.setAttribute('y', (topCy + 5.5 * typeScale).toFixed(1));
    badge.setAttribute('text-anchor', 'middle');
    badge.setAttribute('class', 'iso-node-badge');
    badge.textContent = String(origIndex + 1).padStart(2, '0');
    g.appendChild(badge);

    prismsLayer.appendChild(g);
    isoNodeGroups[origIndex] = g;
    prismMeta.push({ spec, topCx, topCy });
  });

  // Pass 4b: Place floating horizontal white callout cards avoiding all prisms & other labels
  prismMeta.forEach(({ spec, topCx, topCy }) => {
    const { x1, y1, title, sub, origIndex } = spec;
    const labelY = topCy - 34 * typeScale;
    const titleLines = wrapIsoLabel(title || `Step ${origIndex + 1}`, 22);
    const subShort = sub.length > 34 ? `${sub.slice(0, 33)}…` : sub;
    const maxTitleLen = Math.max(...titleLines.map((l) => l.length));
    const cardW = Math.max(
      122 * typeScale,
      Math.min(
        420 * typeScale,
        Math.max(maxTitleLen * 12.2, subShort.length * 9.2) * typeScale + 38 * typeScale
      )
    );
    const titleLineH = 18 * typeScale;
    const cardH = (titleLines.length > 1 ? (subShort ? 70 : 54) : (subShort ? 54 : 38)) * typeScale;
    const baseCardX = topCx - cardW / 2;
    const baseCardY = labelY - cardH;
    const stepY = cardH + 8 * typeScale;
    const [baseCx, baseCy] = isoProject(x1, y1, 0);
    const belowY = baseCy + 16 * typeScale;
    const sideGap = 20 * typeScale;

    const slots = [];
    [0, 0.5, -0.5, 1, -1, 1.5, -1.5].forEach((dx) => {
      [0, -1, -2, -3].forEach((dy) => {
        slots.push({ x: baseCardX + dx * cardW, y: baseCardY + dy * stepY, side: 0, below: false });
      });
    });
    [-1, 1].forEach((dir) => {
      [0, -1, 1, -2, 2].forEach((dy) => {
        slots.push({
          x: dir < 0 ? topCx - sideGap - cardW : topCx + sideGap,
          y: topCy - cardH / 2 + dy * stepY,
          side: dir,
          below: false,
        });
        slots.push({
          x: dir < 0 ? topCx - sideGap - cardW * 1.45 : topCx + sideGap + cardW * 0.45,
          y: topCy - cardH / 2 + dy * stepY,
          side: dir,
          below: false,
        });
      });
    });
    [0, 0.5, -0.5, 1, -1].forEach((dx) => {
      [0, 1, 2].forEach((dy) => {
        slots.push({ x: baseCardX + dx * cardW, y: belowY + dy * stepY, side: 0, below: true });
      });
    });

    const slotScore = (slot) => {
      const cand = { x1: slot.x, y1: slot.y, x2: slot.x + cardW, y2: slot.y + cardH };
      let penalty =
        Math.abs(slot.x - baseCardX) / cardW +
        (Math.abs(slot.y - baseCardY) / stepY) * 1.2 +
        (slot.below ? 2.2 : 0) +
        (slot.side ? 0.5 : 0);
      for (const occ of occupiedLabelBoxes) {
        if (boxOverlaps(cand, occ, 6, 5)) penalty += 10000;
      }
      for (const pb of prismBoxes) {
        if (boxOverlaps(cand, pb, 4, 4)) penalty += 3000;
      }
      return penalty;
    };

    let bestSlot = slots[0];
    let bestScore = Infinity;
    for (const slot of slots) {
      const s = slotScore(slot);
      if (s < bestScore) {
        bestScore = s;
        bestSlot = slot;
        if (s < 1.5) break;
      }
    }

    const cardX = bestSlot.x;
    const cardY = bestSlot.y;
    const cardBelow = bestSlot.below;
    const cardSide = bestSlot.side;

    track(cardX - 8, cardY - 8);
    track(cardX + cardW + 8, cardY + cardH + 8);
    occupiedLabelBoxes.push({ x1: cardX, y1: cardY, x2: cardX + cardW, y2: cardY + cardH });

    const cardCx = cardX + cardW / 2;
    const calloutG = document.createElementNS(svgNS, 'g');
    calloutG.setAttribute('class', 'iso-callout-group');
    calloutG.dataset.stepIndex = String(origIndex);
    calloutG.dataset.stepTitle = title || `Step ${origIndex + 1}`;

    const leader = document.createElementNS(svgNS, 'line');
    if (cardSide) {
      const edgeX = cardSide < 0 ? cardX + cardW : cardX;
      const edgeY = Math.max(cardY + 8 * typeScale, Math.min(cardY + cardH - 8 * typeScale, topCy));
      leader.setAttribute('x1', (topCx + cardSide * 6).toFixed(1));
      leader.setAttribute('y1', topCy.toFixed(1));
      leader.setAttribute('x2', edgeX.toFixed(1));
      leader.setAttribute('y2', edgeY.toFixed(1));
    } else {
      const leaderX = Math.max(cardX + 10 * typeScale, Math.min(cardX + cardW - 10 * typeScale, topCx));
      leader.setAttribute('x1', (cardBelow ? baseCx : topCx).toFixed(1));
      leader.setAttribute('y1', (cardBelow ? baseCy + 2 : topCy - 6 * typeScale).toFixed(1));
      leader.setAttribute('x2', leaderX.toFixed(1));
      leader.setAttribute('y2', (cardBelow ? cardY : cardY + cardH).toFixed(1));
    }
    leader.setAttribute('class', 'iso-leader');
    calloutG.appendChild(leader);

    const cardRect = document.createElementNS(svgNS, 'rect');
    cardRect.setAttribute('x', cardX.toFixed(1));
    cardRect.setAttribute('y', cardY.toFixed(1));
    cardRect.setAttribute('width', cardW.toFixed(1));
    cardRect.setAttribute('height', cardH.toFixed(1));
    cardRect.setAttribute('rx', (8 * typeScale).toFixed(1));
    cardRect.setAttribute('class', 'iso-callout-box');
    calloutG.appendChild(cardRect);

    const titleText = document.createElementNS(svgNS, 'text');
    const firstTitleY = cardY + (subShort || titleLines.length > 1 ? 21 : 24) * typeScale;
    titleText.setAttribute('x', cardCx.toFixed(1));
    titleText.setAttribute('y', firstTitleY.toFixed(1));
    titleText.setAttribute('text-anchor', 'middle');
    titleText.setAttribute('class', 'iso-callout-title');
    if (titleLines.length === 1) {
      titleText.textContent = titleLines[0];
    } else {
      titleLines.forEach((line, lIdx) => {
        const tspan = document.createElementNS(svgNS, 'tspan');
        tspan.setAttribute('x', cardCx.toFixed(1));
        if (lIdx > 0) tspan.setAttribute('dy', titleLineH.toFixed(1));
        tspan.textContent = line;
        titleText.appendChild(tspan);
      });
    }
    calloutG.appendChild(titleText);

    if (subShort) {
      const subText = document.createElementNS(svgNS, 'text');
      subText.setAttribute('x', cardCx.toFixed(1));
      subText.setAttribute('y', (firstTitleY + (titleLines.length > 1 ? 37 : 22) * typeScale).toFixed(1));
      subText.setAttribute('text-anchor', 'middle');
      subText.setAttribute('class', 'iso-callout-sub');
      subText.textContent = subShort;
      calloutG.appendChild(subText);
    }

    labelsLayer.appendChild(calloutG);
    isoCalloutGroups[origIndex] = calloutG;
  });

  // 4. Project connector edge labels (.d-label, .d-label-accent) as compact horizontal pills
  // with collision avoidance so edge pills never obscure node callout cards or 3D prisms.
  sourceTexts
    .filter((t) => !t.used && t.isLabel && t.text)
    .forEach((t) => {
      const [baseLx, baseLy] = isoProject(t.x, t.y, 10);
      const shortTxt = t.text.length > 30 ? `${t.text.slice(0, 29)}…` : t.text;
      const pw = Math.max(64 * typeScale, shortTxt.length * 9.2 * typeScale + 26 * typeScale);
      const ph = 26 * typeScale;

      const candidates = [[baseLx, baseLy]];

      // Sample midpoint, 35%/65% and perpendicular offsets along the nearest connector polyline
      let nearestPoly = null;
      let nearestDist = 140 * typeScale;
      for (const poly of connectorPolylines) {
        const d = pointToPolylineDist(poly, baseLx, baseLy);
        if (d < nearestDist) {
          nearestDist = d;
          nearestPoly = poly;
        }
      }
      if (nearestPoly) {
        [0.5, 0.35, 0.65].forEach((frac) => {
          const sample = samplePolylineAt(nearestPoly, frac);
          if (!sample) return;
          candidates.push([sample.x, sample.y]);
          [24, -24, 44, -44, 66, -66].forEach((off) => {
            candidates.push([
              sample.x + sample.nx * off * typeScale,
              sample.y + sample.ny * off * typeScale,
            ]);
          });
        });
      }

      const radii = [24, 42, 62, 84, 108, 134, 162].map((r) => r * typeScale);
      const angles = [
        [0, 1], [0, -1], [1, 0], [-1, 0],
        [0.85, 0.65], [-0.85, 0.65], [0.85, -0.65], [-0.85, -0.65],
      ];
      for (const r of radii) {
        for (const [ax, ay] of angles) {
          candidates.push([baseLx + ax * r, baseLy + ay * r]);
        }
      }

      let lx = baseLx;
      let ly = baseLy;
      let bestScore = Infinity;
      for (const [cx, cy] of candidates) {
        const cand = { x1: cx - pw / 2, y1: cy - ph / 2, x2: cx + pw / 2, y2: cy + ph / 2 };
        let score = Math.hypot(cx - baseLx, cy - baseLy) / (36 * typeScale);
        for (const occ of occupiedLabelBoxes) {
          if (boxOverlaps(cand, occ, 6, 5)) {
            score += 10000 + overlapArea(cand, occ, 6, 5);
          }
        }
        for (const pb of prismBoxes) {
          if (boxOverlaps(cand, pb, 6, 5)) {
            score += 5000 + overlapArea(cand, pb, 6, 5);
          }
        }
        if (score < bestScore) {
          bestScore = score;
          lx = cx;
          ly = cy;
          if (score === 0) break;
        }
      }

      occupiedLabelBoxes.push({
        x1: lx - pw / 2,
        y1: ly - ph / 2,
        x2: lx + pw / 2,
        y2: ly + ph / 2,
      });
      track(lx - pw / 2 - 6, ly - ph / 2 - 6);
      track(lx + pw / 2 + 6, ly + ph / 2 + 6);

      const pill = document.createElementNS(svgNS, 'rect');
      pill.setAttribute('x', (lx - pw / 2).toFixed(1));
      pill.setAttribute('y', (ly - ph / 2).toFixed(1));
      pill.setAttribute('width', pw.toFixed(1));
      pill.setAttribute('height', String(ph));
      pill.setAttribute('rx', (12 * typeScale).toFixed(1));
      pill.setAttribute('class', 'iso-edge-pill');
      labelsLayer.appendChild(pill);

      const lbl = document.createElementNS(svgNS, 'text');
      lbl.setAttribute('x', lx.toFixed(1));
      lbl.setAttribute('y', (ly + 5.5 * typeScale).toFixed(1));
      lbl.setAttribute('text-anchor', 'middle');
      lbl.setAttribute(
        'class',
        t.isAccentLabel ? 'iso-edge-label iso-edge-label-accent' : 'iso-edge-label'
      );
      lbl.textContent = shortTxt;
      labelsLayer.appendChild(lbl);
    });

  // 5. Isometric floor plate: the figure's own footprint, so the model sits on a stage
  //    instead of floating on a grid that fills the whole viewBox.
  if (Number.isFinite(srcMinX)) {
    const margin = 18;
    const corners = [
      isoProject(srcMinX - margin, srcMinY - margin, 0),
      isoProject(srcMaxX + margin, srcMinY - margin, 0),
      isoProject(srcMaxX + margin, srcMaxY + margin, 0),
      isoProject(srcMinX - margin, srcMaxY + margin, 0),
    ];
    trackPts(corners);

    const plateW = Math.abs(corners[1][0] - corners[0][0]);
    const tileW = Math.max(44, Math.min(120, plateW / 9));
    const tileH = tileW * 0.57735;
    isoGridSeq += 1;
    const gridId = `iso-grid-${isoGridSeq}`;
    const defs = document.createElementNS(svgNS, 'defs');
    defs.insertAdjacentHTML(
      'beforeend',
      `<pattern id="${gridId}" width="${tileW.toFixed(2)}" height="${tileH.toFixed(2)}" patternUnits="userSpaceOnUse" patternTransform="translate(${corners[0][0].toFixed(1)} ${corners[0][1].toFixed(1)})"><path d="M${(tileW / 2).toFixed(2)} 0 L${tileW.toFixed(2)} ${(tileH / 2).toFixed(2)} L${(tileW / 2).toFixed(2)} ${tileH.toFixed(2)} L0 ${(tileH / 2).toFixed(2)} Z" fill="none" stroke="rgba(100, 116, 139, 0.2)" stroke-width="0.9"/></pattern>`
    );
    isoSvg.appendChild(defs);

    const plateShadow = document.createElementNS(svgNS, 'polygon');
    plateShadow.setAttribute('points', pointsAttr(corners.map(([px, py]) => [px, py + 9])));
    plateShadow.setAttribute('class', 'iso-floor-shadow');
    const plate = document.createElementNS(svgNS, 'polygon');
    plate.setAttribute('points', pointsAttr(corners));
    plate.setAttribute('class', 'iso-floor-plate');
    const grid = document.createElementNS(svgNS, 'polygon');
    grid.setAttribute('points', pointsAttr(corners));
    grid.setAttribute('class', 'iso-floor-grid');
    grid.setAttribute('fill', `url(#${gridId})`);
    floorLayer.append(plateShadow, plate, grid);
  }

  // 6. Compact legend naming only the treatments this figure actually uses, so the
  //    isometric view never relies on colour alone.
  const legendItems = [];
  if (prismSpecs.some((s) => !s.isAccent && !s.isDecision && !s.isPlanned)) {
    legendItems.push({ kind: 'box', cls: 'iso-legend-swatch-step', label: 'Step' });
  }
  if (prismSpecs.some((s) => s.isAccent)) {
    legendItems.push({ kind: 'box', cls: 'iso-legend-swatch-accent', label: 'Highlighted step' });
  }
  if (prismSpecs.some((s) => s.isDecision)) {
    legendItems.push({ kind: 'box', cls: 'iso-legend-swatch-decision', label: 'Decision gate' });
  }
  if (prismSpecs.some((s) => s.isPlanned)) {
    legendItems.push({ kind: 'box', cls: 'iso-legend-swatch-planned', label: 'Planned step' });
  }
  if (isoLines.some((l) => l.classList.contains('iso-connector-dash'))) {
    legendItems.push({ kind: 'line', cls: 'iso-legend-line-dash', label: 'Dashed route' });
  }

  if (legendItems.length && Number.isFinite(minX)) {
    const swatch = 18;
    const itemGap = 26;
    const padX = 18;
    const padY = 13;
    const rowH = 30;
    const titleW = 50;
    const contentW = Math.max(240, maxX - minX);
    const rows = [[]];
    let rowW = titleW;
    legendItems.forEach((item) => {
      const w = swatch + 12 + item.label.length * 10.6;
      if (rowW + w + itemGap > contentW && rows[rows.length - 1].length) {
        rows.push([]);
        rowW = 0;
      }
      rows[rows.length - 1].push({ ...item, w, x: rowW });
      rowW += w + itemGap;
    });
    const boxW =
      Math.max(...rows.map((r) => (r.length ? r[r.length - 1].x + r[r.length - 1].w : titleW))) + padX * 2;
    const boxH = rows.length * rowH + padY * 2 - 4;
    const boxX = minX;
    const boxY = maxY + 18;

    const legendG = document.createElementNS(svgNS, 'g');
    legendG.setAttribute('class', 'iso-legend');
    const box = document.createElementNS(svgNS, 'rect');
    box.setAttribute('x', boxX.toFixed(1));
    box.setAttribute('y', boxY.toFixed(1));
    box.setAttribute('width', boxW.toFixed(1));
    box.setAttribute('height', boxH.toFixed(1));
    box.setAttribute('rx', '8');
    box.setAttribute('class', 'iso-legend-box');
    legendG.appendChild(box);

    rows.forEach((row, rowIndex) => {
      const baseline = boxY + padY + rowIndex * rowH + 20;
      if (rowIndex === 0) {
        const titleEl = document.createElementNS(svgNS, 'text');
        titleEl.setAttribute('x', (boxX + padX).toFixed(1));
        titleEl.setAttribute('y', baseline.toFixed(1));
        titleEl.setAttribute('class', 'iso-legend-title');
        titleEl.textContent = 'KEY';
        legendG.appendChild(titleEl);
      }
      row.forEach((item) => {
        const x = boxX + padX + item.x;
        if (item.kind === 'line') {
          const line = document.createElementNS(svgNS, 'line');
          line.setAttribute('x1', x.toFixed(1));
          line.setAttribute('y1', (baseline - 5.5).toFixed(1));
          line.setAttribute('x2', (x + swatch).toFixed(1));
          line.setAttribute('y2', (baseline - 5.5).toFixed(1));
          line.setAttribute('class', item.cls);
          legendG.appendChild(line);
        } else {
          const sw = document.createElementNS(svgNS, 'rect');
          sw.setAttribute('x', x.toFixed(1));
          sw.setAttribute('y', (baseline - 15.5).toFixed(1));
          sw.setAttribute('width', String(swatch));
          sw.setAttribute('height', String(swatch));
          sw.setAttribute('rx', '3');
          sw.setAttribute('class', `iso-legend-swatch ${item.cls}`);
          legendG.appendChild(sw);
        }
        const lbl = document.createElementNS(svgNS, 'text');
        lbl.setAttribute('x', (x + swatch + 11).toFixed(1));
        lbl.setAttribute('y', baseline.toFixed(1));
        lbl.setAttribute('class', 'iso-legend-label');
        lbl.textContent = item.label;
        legendG.appendChild(lbl);
      });
    });

    labelsLayer.appendChild(legendG);
    track(boxX, boxY);
    track(boxX + boxW, boxY + boxH);
  }

  // 7. Auto-fit viewBox cleanly around the plate, prisms, callouts, edge pills and legend
  occupiedLabelBoxes.forEach((b) => {
    track(b.x1, b.y1);
    track(b.x2, b.y2);
  });
  if (!Number.isFinite(minX)) {
    minX = 0;
    minY = 0;
    maxX = 640;
    maxY = 360;
  }
  const padX = 56;
  const padY = 40;
  const vbX = minX - padX;
  const vbY = minY - padY;
  const vbW = maxX - minX + padX * 2;
  const vbH = maxY - minY + padY * 2;
  isoSvg.setAttribute('viewBox', `${vbX.toFixed(1)} ${vbY.toFixed(1)} ${vbW.toFixed(1)} ${vbH.toFixed(1)}`);

  // Click- and keyboard-to-focus on isometric nodes & callouts (synced)
  const validPairs = isoNodeGroups
    .map((group, idx) => (group ? { group, callout: isoCalloutGroups[idx] } : null))
    .filter(Boolean);
  validPairs.forEach(({ group, callout }) => {
    const toggleFocus = (event) => {
      event.stopPropagation();
      const already = group.classList.contains('d-node-focused');
      validPairs.forEach((p) => {
        p.group.classList.remove('d-node-focused');
        p.group.setAttribute('aria-pressed', 'false');
        p.callout?.classList.remove('d-node-focused');
      });
      if (already) {
        isoSvg.classList.remove('has-focus-node');
      } else {
        group.classList.add('d-node-focused');
        group.setAttribute('aria-pressed', 'true');
        callout?.classList.add('d-node-focused');
        isoSvg.classList.add('has-focus-node');
      }
    };
    group.addEventListener('click', toggleFocus);
    group.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        toggleFocus(event);
      }
    });
    callout?.addEventListener('click', toggleFocus);
  });
  isoSvg.addEventListener('click', () => {
    validPairs.forEach((p) => {
      p.group.classList.remove('d-node-focused');
      p.group.setAttribute('aria-pressed', 'false');
      p.callout?.classList.remove('d-node-focused');
    });
    isoSvg.classList.remove('has-focus-node');
  });

  return {
    isoSvg,
    isoNodeGroups: validPairs.map((p) => p.group),
    isoCalloutGroups: validPairs.map((p) => p.callout),
    isoLines,
    isoArrows,
  };
}

// Shared Full-Screen Diagram Lightbox (Zoom, Pan, and synced 2D/3D view toggle)
let lightboxApi = null;

function getDiagramLightbox() {
  if (lightboxApi) return lightboxApi;

  const dialog = document.createElement('div');
  dialog.className = 'diagram-lightbox';
  dialog.setAttribute('role', 'dialog');
  dialog.setAttribute('aria-modal', 'true');
  dialog.setAttribute('aria-labelledby', 'diagram-lightbox-title');
  dialog.hidden = true;
  dialog.innerHTML = `
    <div class="diagram-lightbox-bar">
      <p id="diagram-lightbox-title" class="diagram-lightbox-title"></p>
      <div class="diagram-lightbox-controls">
        <button type="button" class="diagram-lightbox-btn" data-lb-mode="2d" aria-label="Show 2D diagram">2D</button>
        <button type="button" class="diagram-lightbox-btn" data-lb-mode="3d" aria-label="Show 3D isometric diagram">3D</button>
        <button type="button" class="diagram-lightbox-btn" data-lb-action="zoom-out" aria-label="Zoom out">−</button>
        <span class="diagram-lightbox-zoom-readout" aria-live="polite">100%</span>
        <button type="button" class="diagram-lightbox-btn" data-lb-action="zoom-in" aria-label="Zoom in">+</button>
        <button type="button" class="diagram-lightbox-btn" data-lb-action="reset" aria-label="Reset zoom and position">Reset</button>
        <button type="button" class="diagram-lightbox-btn diagram-lightbox-btn-close" data-lb-action="close" aria-label="Close full-screen diagram">Close ✕</button>
      </div>
    </div>
    <div class="diagram-lightbox-stage">
      <div class="diagram-lightbox-canvas"></div>
    </div>
    <p class="diagram-lightbox-hint">Scroll to zoom · Drag to pan · Press + / − / 0 to adjust zoom · Esc to close</p>
  `;
  document.body.appendChild(dialog);

  const titleEl = dialog.querySelector('#diagram-lightbox-title');
  const stage = dialog.querySelector('.diagram-lightbox-stage');
  const canvas = dialog.querySelector('.diagram-lightbox-canvas');
  const readout = dialog.querySelector('.diagram-lightbox-zoom-readout');
  const btn2D = dialog.querySelector('[data-lb-mode="2d"]');
  const btn3D = dialog.querySelector('[data-lb-mode="3d"]');
  const closeBtn = dialog.querySelector('[data-lb-action="close"]');

  let zoom = 1;
  let tx = 0;
  let ty = 0;
  let baseW = 960;
  let baseH = 600;
  let activeClone = null;
  let activeContext = null;
  let returnFocusEl = null;

  const computeBaseDimensions = (svgEl) => {
    const stageRect = stage.getBoundingClientRect();
    const maxW = Math.max(320, (stageRect.width || window.innerWidth) - 88);
    const maxH = Math.max(240, (stageRect.height || window.innerHeight - 120) - 88);
    let ratio = 16 / 10;
    const vb = svgEl.getAttribute('viewBox');
    if (vb) {
      const parts = vb.trim().split(/[\s,]+/).map(Number);
      if (parts.length === 4 && parts[2] > 0 && parts[3] > 0) {
        ratio = parts[2] / parts[3];
      }
    }
    if (maxW / maxH > ratio) {
      baseH = maxH;
      baseW = maxH * ratio;
    } else {
      baseW = maxW;
      baseH = maxW / ratio;
    }
  };

  const applyTransform = () => {
    // Re-size the SVG vector dimensions directly (no CSS scale()) so the browser
    // re-rasterizes at full native HiDPI resolution at every zoom level.
    if (activeClone) {
      activeClone.style.width = `${(baseW * zoom).toFixed(1)}px`;
      activeClone.style.height = `${(baseH * zoom).toFixed(1)}px`;
    }
    canvas.style.transform = `translate(${Math.round(tx)}px, ${Math.round(ty)}px)`;
    readout.textContent = `${Math.round(zoom * 100)}%`;
  };

  const resetTransform = () => {
    zoom = 1;
    tx = 0;
    ty = 0;
    applyTransform();
  };

  const setZoom = (nextZoom) => {
    const clamped = Math.min(4, Math.max(0.5, nextZoom));
    if (clamped !== zoom) {
      const factor = clamped / zoom;
      zoom = clamped;
      if (zoom <= 1) {
        tx = 0;
        ty = 0;
      } else {
        tx *= factor;
        ty *= factor;
      }
    }
    applyTransform();
  };

  let lightboxCloneSeq = 0;

  const deduplicateCloneIds = (clone) => {
    const prefix = `lb-${++lightboxCloneSeq}-`;
    const idMap = new Map();
    clone.querySelectorAll('[id]').forEach((el) => {
      const oldId = el.getAttribute('id');
      if (oldId) {
        const nextId = `${prefix}${oldId}`;
        idMap.set(oldId, nextId);
        el.setAttribute('id', nextId);
      }
    });
    if (!idMap.size) return;

    const rewriteUrlRefs = (val) =>
      val.replace(/url\(#([^)]+)\)/g, (match, refId) =>
        idMap.has(refId) ? `url(#${idMap.get(refId)})` : match
      );
    const rewriteTokenList = (val) =>
      val
        .split(/\s+/)
        .map((tok) => (idMap.has(tok) ? idMap.get(tok) : tok))
        .join(' ');

    const urlAttrs = [
      'fill',
      'stroke',
      'clip-path',
      'mask',
      'filter',
      'marker-start',
      'marker-mid',
      'marker-end',
      'style',
    ];
    [clone, ...clone.querySelectorAll('*')].forEach((el) => {
      urlAttrs.forEach((attr) => {
        const v = el.getAttribute(attr);
        if (v && v.includes('url(#')) el.setAttribute(attr, rewriteUrlRefs(v));
      });
      ['href', 'xlink:href'].forEach((attr) => {
        const v = el.getAttribute(attr);
        if (v && v.startsWith('#') && idMap.has(v.slice(1))) {
          el.setAttribute(attr, `#${idMap.get(v.slice(1))}`);
        }
      });
      ['aria-labelledby', 'aria-describedby'].forEach((attr) => {
        const v = el.getAttribute(attr);
        if (v) el.setAttribute(attr, rewriteTokenList(v));
      });
    });
  };

  const getFocusableInDialog = () => {
    const selector = 'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])';
    return [...dialog.querySelectorAll(selector)].filter((el) => {
      if (el.disabled || el.hidden || el.getAttribute('aria-hidden') === 'true') return false;
      const style = window.getComputedStyle(el);
      return style.display !== 'none' && style.visibility !== 'hidden';
    });
  };

  const renderSvgInCanvas = () => {
    if (!activeContext) return;
    const { figure, getActiveSvg, has3D, setMode } = activeContext;
    const is3D = has3D && figure.classList.contains('view-3d');
    btn2D.hidden = !has3D;
    btn3D.hidden = !has3D;
    if (has3D) {
      btn2D.setAttribute('aria-pressed', String(!is3D));
      btn3D.setAttribute('aria-pressed', String(is3D));
    }
    const sourceSvg = getActiveSvg();
    canvas.innerHTML = '';
    activeClone = null;
    if (sourceSvg) {
      const clone = sourceSvg.cloneNode(true);
      clone.removeAttribute('id');
      deduplicateCloneIds(clone);
      clone.style.display = 'block';
      clone.style.minWidth = '0';
      canvas.appendChild(clone);
      activeClone = clone;
      computeBaseDimensions(clone);
      applyTransform();
    }
    activeContext.setMode = setMode;
  };

  window.addEventListener('resize', () => {
    if (!dialog.hidden && activeClone) {
      computeBaseDimensions(activeClone);
      applyTransform();
    }
  });

  const close = () => {
    if (dialog.hidden) return;
    dialog.hidden = true;
    document.body.classList.remove('lightbox-open');
    canvas.innerHTML = '';
    activeClone = null;
    activeContext = null;
    if (returnFocusEl && typeof returnFocusEl.focus === 'function') {
      returnFocusEl.focus();
    }
    returnFocusEl = null;
  };

  const open = (ctx, triggerEl) => {
    activeContext = ctx;
    returnFocusEl = triggerEl || document.activeElement;
    titleEl.textContent = ctx.title || 'Diagram';
    dialog.hidden = false;
    document.body.classList.add('lightbox-open');
    zoom = 1;
    tx = 0;
    ty = 0;
    renderSvgInCanvas();
    closeBtn.focus();
  };

  dialog.addEventListener('click', (event) => {
    const btn = event.target.closest('button');
    if (!btn) return;
    const action = btn.dataset.lbAction;
    const mode = btn.dataset.lbMode;
    if (action === 'zoom-in') setZoom(zoom + 0.25);
    else if (action === 'zoom-out') setZoom(zoom - 0.25);
    else if (action === 'reset') resetTransform();
    else if (action === 'close') close();
    else if (mode && activeContext?.setMode) {
      activeContext.setMode(mode);
      resetTransform();
      renderSvgInCanvas();
    }
  });

  stage.addEventListener(
    'wheel',
    (event) => {
      if (dialog.hidden) return;
      event.preventDefault();
      const delta = event.deltaY < 0 ? 0.16 : -0.16;
      setZoom(zoom + delta);
    },
    { passive: false }
  );

  let dragging = false;
  let startX = 0;
  let startY = 0;
  let originTx = 0;
  let originTy = 0;
  stage.addEventListener('pointerdown', (event) => {
    if (event.button !== 0) return;
    dragging = true;
    startX = event.clientX;
    startY = event.clientY;
    originTx = tx;
    originTy = ty;
    stage.classList.add('is-dragging');
    stage.setPointerCapture(event.pointerId);
  });
  stage.addEventListener('pointermove', (event) => {
    if (!dragging) return;
    tx = originTx + (event.clientX - startX);
    ty = originTy + (event.clientY - startY);
    applyTransform();
  });
  const endDrag = () => {
    dragging = false;
    stage.classList.remove('is-dragging');
  };
  stage.addEventListener('pointerup', endDrag);
  stage.addEventListener('pointercancel', endDrag);

  window.addEventListener('keydown', (event) => {
    if (dialog.hidden) return;
    if (event.key === 'Tab') {
      const focusables = getFocusableInDialog();
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (event.shiftKey) {
        if (document.activeElement === first || !dialog.contains(document.activeElement)) {
          event.preventDefault();
          last.focus();
        }
      } else if (document.activeElement === last || !dialog.contains(document.activeElement)) {
        event.preventDefault();
        first.focus();
      }
      return;
    }
    if (event.key === 'Escape') {
      event.preventDefault();
      close();
      return;
    }
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    if (event.key === '+' || event.key === '=') {
      event.preventDefault();
      setZoom(zoom + 0.25);
    } else if (event.key === '-' || event.key === '_') {
      event.preventDefault();
      setZoom(zoom - 0.25);
    } else if (event.key === '0') {
      event.preventDefault();
      resetTransform();
    }
  });

  lightboxApi = { open, close };
  return lightboxApi;
}

// Keep the untouched 2D SVG readable at any container width. SVG text scales with the
// drawing, so the width that keeps the smallest label legible is a property of the figure,
// not of the viewport: measure once and publish it for the stylesheet.
function applyLegibleWidth(svg) {
  const vb = svg.viewBox && svg.viewBox.baseVal;
  if (!vb || !vb.width) return;
  const texts = svg.querySelectorAll('text');
  if (!texts.length) return;
  let smallest = Infinity;
  texts.forEach((text) => {
    const size = parseFloat(window.getComputedStyle(text).fontSize);
    if (size > 0 && size < smallest) smallest = size;
  });
  if (!Number.isFinite(smallest)) return;
  const scale = Math.min(LEGIBLE_TEXT_PX / smallest, MAX_LEGIBLE_SCALE);
  const maxWidth = Math.max(1280, Math.min(Math.round(vb.width), 1640));
  svg.style.setProperty('--figure-legible-width', Math.min(Math.round(vb.width * scale), maxWidth) + 'px');
  svg.classList.add('has-legible-width');
}

function enhanceDiagrams() {
  ensureSharedDiagramDefs();
  const svgNS = 'http://www.w3.org/2000/svg';

  document.querySelectorAll('.concept-figure, .agent-flow').forEach((figure) => {
    const svg = figure.querySelector('svg');
    if (!svg || svg.dataset.enhanced === 'true') return;
    svg.dataset.enhanced = 'true';

    // Measure before any early return, so worked-example figures get the same legible
    // width as topic figures without changing their static presentation.
    applyLegibleWidth(svg);

    // Worked application diagrams retain their static matte presentation.
    if (figure.matches('.concept-figure--example') || figure.closest('.learning-example, .example, .worked-example')) {
      figure.classList.add('concept-figure--example');
      return;
    }

    const isStatic = figure.dataset.diagram === 'static';
    const isAgentFlow = figure.classList.contains('agent-flow');
    const hasNodes = Boolean(svg.querySelector(DIAGRAM_NODE_SELECTOR));
    if (!hasNodes) return;

    // Pad 2D viewBox slightly on non-static concept figures so borders/shadows never clip
    if (!isStatic) {
      const vbAttr = svg.getAttribute('viewBox');
      if (vbAttr) {
        const parts = vbAttr.trim().split(/[\s,]+/).map(Number);
        if (parts.length === 4 && parts.every((n) => !Number.isNaN(n))) {
          const [minX, minY, width, height] = parts;
          const padX = 8;
          const padY = 6;
          svg.setAttribute(
            'viewBox',
            `${minX - padX} ${minY - padY} ${width + padX * 2} ${height + padY * 2}`
          );
        }
      }
    }

    // Ensure diagram detail is expanded by default so the visual diagram is immediately visible
    const detail = figure.querySelector('.diagram-detail');
    if (detail) detail.open = true;

    // Build the Isoflow-style 3D isometric SVG alongside the untouched 2D SVG
    let isoData = null;
    const ensureIsoSvg = () => {
      if (isoData) return isoData;
      isoData = buildIsometric3DSvg(svg, svgNS, { isStatic });
      svg.insertAdjacentElement('afterend', isoData.isoSvg);
      if (figure.classList.contains('diagram-paused') && typeof isoData.isoSvg.pauseAnimations === 'function') {
        isoData.isoSvg.pauseAnimations();
      }
      return isoData;
    };

    const nodes = [...svg.querySelectorAll(DIAGRAM_NODE_SELECTOR)];
    const lines = [...svg.querySelectorAll('path.d-line, path.route')];

    if (!isStatic) {
      // Upgrade 2D node rectangles & polygons for clean interactive hover (original 2D behaviour)
      nodes.forEach((node) => {
        node.classList.add('d-node-interactive');
        if (node.tagName.toLowerCase() === 'rect') {
          const rx = parseFloat(node.getAttribute('rx') || '0');
          if (rx > 0 && rx < 8) node.setAttribute('rx', '8');
        }
      });

      // Original 2D animated flow overlay pulses along forward connector lines
      lines.forEach((line, index) => {
        if (line.classList.contains('d-dash') || line.hasAttribute('stroke-dasharray')) return;
        if (line.getAttribute('style')?.includes('fill:')) return;

        const pulse = document.createElementNS(svgNS, 'path');
        pulse.setAttribute('d', line.getAttribute('d'));
        pulse.setAttribute('aria-hidden', 'true');
        pulse.setAttribute(
          'class',
          line.classList.contains('d-line-accent')
            ? 'd-flow-pulse d-flow-pulse-accent'
            : 'd-flow-pulse'
        );
        pulse.style.animationDelay = `${(index * 0.22).toFixed(2)}s`;
        line.insertAdjacentElement('afterend', pulse);
      });
    }

    // Add interactive toolbar with 2D | 3D segmented toggle (+ Step through / Pause on animated diagrams)
    const caption = figure.querySelector('figcaption');
    if (caption && !caption.querySelector('.figure-toolbar')) {
      const captionText = document.createElement('span');
      captionText.className = 'figure-caption-text';
      while (caption.firstChild) {
        captionText.appendChild(caption.firstChild);
      }
      const firstNode = captionText.firstChild;
      if (firstNode && firstNode.nodeType === Node.TEXT_NODE) {
        const match = firstNode.textContent.match(/^\s*(Figure\s+\d+)\.\s*(.*)$/s);
        if (match) {
          const figBadge = document.createElement('span');
          figBadge.className = 'figure-number';
          figBadge.textContent = match[1];
          firstNode.textContent = match[2];
          captionText.insertBefore(figBadge, firstNode);
        }
      }
      caption.appendChild(captionText);

      const toolbar = document.createElement('span');
      toolbar.className = 'figure-toolbar';

      // Segmented 2D / 3D View switch (available on ALL topic figures, including static & agent-flow)
      const viewSwitch = document.createElement('span');
      viewSwitch.className = 'figure-view-switch';
      viewSwitch.setAttribute('role', 'group');
      viewSwitch.setAttribute('aria-label', 'Diagram dimension view');

      const btn2D = document.createElement('button');
      btn2D.type = 'button';
      btn2D.className = 'figure-view-btn';
      btn2D.textContent = '2D';
      btn2D.setAttribute('aria-label', 'Switch to 2D diagram view');

      const btn3D = document.createElement('button');
      btn3D.type = 'button';
      btn3D.className = 'figure-view-btn';
      btn3D.textContent = '3D';
      btn3D.setAttribute('aria-label', 'Switch to 3D isometric diagram view');

      let stepTimers = [];
      let stepPillRef = null;
      const stopStepThrough = () => {
        stepTimers.forEach((id) => clearTimeout(id));
        stepTimers = [];
        figure.classList.remove('is-stepping');
        nodes.forEach((n) => n.classList.remove('d-step-active'));
        lines.forEach((l) => l.classList.remove('d-line-active'));
        if (isoData) {
          isoData.isoNodeGroups.forEach((n) => n.classList.remove('d-step-active'));
          isoData.isoCalloutGroups.forEach((c) => c?.classList.remove('d-step-active'));
          isoData.isoLines.forEach((l) => l.classList.remove('d-line-active'));
          isoData.isoArrows.forEach((a) => a?.classList.remove('d-line-active'));
        }
        if (stepPillRef) stepPillRef.hidden = true;
      };

      const setViewMode = (mode) => {
        stopStepThrough();
        const is3D = mode === '3d';
        if (is3D) ensureIsoSvg();
        figure.classList.toggle('view-3d', is3D);
        if (is3D && isoData && !isoData.bboxFitted) {
          try {
            const bbox = isoData.isoSvg.getBBox();
            if (bbox && bbox.width > 0 && bbox.height > 0) {
              isoData.bboxFitted = true;
              const curVb = (isoData.isoSvg.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number);
              if (curVb.length === 4 && curVb.every((n) => !Number.isNaN(n))) {
                const [cx, cy, cw, ch] = curVb;
                const marginX = 36;
                const marginY = 28;
                const nx1 = Math.min(cx, bbox.x - marginX);
                const ny1 = Math.min(cy, bbox.y - marginY);
                const nx2 = Math.max(cx + cw, bbox.x + bbox.width + marginX);
                const ny2 = Math.max(cy + ch, bbox.y + bbox.height + marginY);
                if (nx1 < cx - 0.5 || ny1 < cy - 0.5 || nx2 > cx + cw + 0.5 || ny2 > cy + ch + 0.5) {
                  isoData.isoSvg.setAttribute(
                    'viewBox',
                    `${nx1.toFixed(1)} ${ny1.toFixed(1)} ${(nx2 - nx1).toFixed(1)} ${(ny2 - ny1).toFixed(1)}`
                  );
                }
              }
            }
          } catch {
            // Ignore getBBox errors on hidden or detached SVGs
          }
        }
        btn2D.setAttribute('aria-pressed', String(!is3D));
        btn3D.setAttribute('aria-pressed', String(is3D));
      };

      btn2D.addEventListener('click', () => setViewMode('2d'));
      btn3D.addEventListener('click', () => setViewMode('3d'));
      viewSwitch.append(btn2D, btn3D);

      // Default to 3D isometric (except reduced motion, linked SVG diagrams, or ultra-wide / dense overview matrices)
      const defaultTo2D =
        reducedMotionQuery.matches ||
        svg.classList.contains('fig-ladder-svg') ||
        Boolean(svg.querySelector('a[href]')) ||
        nodes.length >= 16;
      setViewMode(defaultTo2D ? '2d' : '3d');

      const openFullScreen = (triggerEl) => {
        const captionNode = caption.querySelector('.figure-caption-text');
        let title = caption.textContent.trim();
        if (captionNode) {
          const numEl = captionNode.querySelector('.figure-number');
          if (numEl) {
            const numText = numEl.textContent.trim();
            const restText = captionNode.textContent.slice(numEl.textContent.length).trim();
            title = restText ? `${numText}. ${restText}` : numText;
          } else {
            title = captionNode.textContent.trim();
          }
        }
        getDiagramLightbox().open(
          {
            figure,
            title,
            has3D: true,
            setMode: setViewMode,
            getActiveSvg: () => (figure.classList.contains('view-3d') && isoData ? isoData.isoSvg : svg),
          },
          triggerEl
        );
      };

      const expandBtn = document.createElement('button');
      expandBtn.type = 'button';
      expandBtn.className = 'figure-btn figure-btn-expand';
      expandBtn.textContent = 'Full screen';
      expandBtn.setAttribute('aria-label', 'View diagram in full screen with zoom');
      expandBtn.addEventListener('click', () => openFullScreen(expandBtn));

      // Double-click diagram stage to open full screen with zoom
      const stageTarget = figure.querySelector('.figure-scroll') || figure;
      stageTarget.addEventListener('dblclick', () => openFullScreen(expandBtn));

      if (isStatic || isAgentFlow) {
        toolbar.append(viewSwitch, expandBtn);
        caption.appendChild(toolbar);
        return;
      }

      const stepPill = document.createElement('span');
      stepPill.className = 'figure-step-pill';
      stepPill.hidden = true;
      stepPill.setAttribute('aria-live', 'polite');
      stepPillRef = stepPill;

      const badge = document.createElement('span');
      badge.className = 'figure-badge';
      badge.innerHTML = '<span class="figure-badge-dot" aria-hidden="true"></span><span class="figure-badge-text">Animated flow</span>';

      const replayBtn = document.createElement('button');
      replayBtn.type = 'button';
      replayBtn.className = 'figure-btn';
      replayBtn.textContent = 'Step through';
      replayBtn.setAttribute('aria-label', 'Step through diagram sequence');

      const toggleBtn = document.createElement('button');
      toggleBtn.type = 'button';
      toggleBtn.className = 'figure-btn';
      const startPaused = reducedMotionQuery.matches;
      if (startPaused) {
        figure.classList.add('diagram-paused');
        if (isoData && typeof isoData.isoSvg.pauseAnimations === 'function') {
          isoData.isoSvg.pauseAnimations();
        }
      }
      toggleBtn.textContent = startPaused ? 'Play' : 'Pause';
      const badgeLabel = badge.querySelector('.figure-badge-text');
      if (startPaused && badgeLabel) badgeLabel.textContent = 'Flow paused';

      toggleBtn.addEventListener('click', () => {
        const paused = figure.classList.toggle('diagram-paused');
        toggleBtn.textContent = paused ? 'Play' : 'Pause';
        if (badgeLabel) badgeLabel.textContent = paused ? 'Flow paused' : 'Animated flow';
        if (isoData) {
          if (paused && typeof isoData.isoSvg.pauseAnimations === 'function') isoData.isoSvg.pauseAnimations();
          if (!paused && typeof isoData.isoSvg.unpauseAnimations === 'function') isoData.isoSvg.unpauseAnimations();
        }
      });

      replayBtn.addEventListener('click', () => {
        stopStepThrough();
        const is3D = figure.classList.contains('view-3d') && isoData;
        figure.classList.add('is-stepping');
        const activeNodes = is3D ? isoData.isoNodeGroups : nodes;
        const activeLines = is3D ? isoData.isoLines : lines;

        if (isoData) {
          isoData.isoNodeGroups.forEach((n) => {
            n.classList.remove('d-node-focused');
            n.setAttribute('aria-pressed', 'false');
          });
          isoData.isoCalloutGroups.forEach((c) => c?.classList.remove('d-node-focused'));
          isoData.isoSvg.classList.remove('has-focus-node');
        }

        activeNodes.forEach((node, idx) => {
          const t1 = setTimeout(() => {
            activeNodes.forEach((n) => n.classList.remove('d-step-active'));
            if (is3D) isoData.isoCalloutGroups.forEach((c) => c?.classList.remove('d-step-active'));
            activeLines.forEach((l) => l.classList.remove('d-line-active'));
            if (is3D) isoData.isoArrows.forEach((a) => a?.classList.remove('d-line-active'));
            node.classList.add('d-step-active');
            if (is3D) isoData.isoCalloutGroups[idx]?.classList.add('d-step-active');
            if (activeLines[idx]) activeLines[idx].classList.add('d-line-active');
            if (is3D) isoData.isoArrows[idx]?.classList.add('d-line-active');
            const label = is3D
              ? isoData.isoCalloutGroups[idx]?.dataset.stepTitle || ''
              : getNodeLabel(svg, node);
            stepPill.textContent = label
              ? `Step ${idx + 1}/${activeNodes.length} · ${label}`
              : `Step ${idx + 1}/${activeNodes.length}`;
            stepPill.hidden = false;
          }, idx * 520);
          stepTimers.push(t1);
        });

        const clearTimer = setTimeout(() => {
          stopStepThrough();
        }, activeNodes.length * 520 + 750);
        stepTimers.push(clearTimer);
      });

      toolbar.append(stepPill, badge, viewSwitch, replayBtn, toggleBtn, expandBtn);
      caption.appendChild(toolbar);
    }
  });
}

enhanceDiagrams();

// Change the default reading-summary expansion only when a figure crosses the reading-width boundary.
// Keep the visual diagram open on all viewports so readers can always see it.
let printing = false;
const diagramObserver = new ResizeObserver((entries) => {
  if (printing) return;
  requestAnimationFrame(() => {
    for (const { target, contentRect } of entries) {
      if (printing) continue;
      const wide = contentRect.width >= 712;
      if (target.dataset.wide === String(wide)) continue;
      target.dataset.wide = String(wide);
      const detail = target.querySelector('.diagram-detail');
      const reading = target.querySelector('.figure-reading');
      if (detail) detail.open = true;
      if (reading) reading.open = !wide;
    }
  });
});
document.querySelectorAll('.concept-figure').forEach((figure) => diagramObserver.observe(figure));

// Automatically wire up skills catalogue search and status filter if .skills-table exists
const skillsTables = [...document.querySelectorAll('.skills-table')];
if (skillsTables.length && !document.querySelector('.skill-filters')) {
  skillsTables.forEach((table) => {
    table.querySelectorAll('tbody tr').forEach((tr) => {
      if (!tr.hasAttribute('data-skill')) {
        const firstCode = tr.querySelector('td code');
        tr.setAttribute('data-skill', firstCode ? firstCode.textContent.trim() : 'skill');
      }
      if (!tr.hasAttribute('data-status')) {
        const hasPlanned = Boolean(tr.querySelector('.status-planned'));
        tr.setAttribute('data-status', hasPlanned ? 'planned' : 'available');
      }
    });
  });

  const anchorSection = document.querySelector('#skills-by-stage') || skillsTables[0].closest('section');
  if (anchorSection) {
    const filterForm = document.createElement('form');
    filterForm.className = 'skill-filters';
    filterForm.setAttribute('aria-label', 'Filter skills catalogue');
    filterForm.innerHTML = `
      <div>
        <label for="skill-query">Search skills or tasks</label>
        <input id="skill-query" type="search" placeholder="e.g. review, Jira, testing, /do-work" autocomplete="off">
      </div>
      <div>
        <label for="skill-status">Status</label>
        <select id="skill-status">
          <option value="all">All entries</option>
          <option value="available">Available now</option>
          <option value="planned">Planned</option>
        </select>
      </div>
      <button type="reset">Reset</button>
      <p id="skill-results" class="skill-results" aria-live="polite"></p>
    `;
    anchorSection.insertBefore(filterForm, anchorSection.querySelector('h3, .table-scroll, p'));
  }
}

const skillForm = document.querySelector('.skill-filters');
if (skillForm) {
  skillForm.hidden = false;
  const query = document.querySelector('#skill-query');
  const status = document.querySelector('#skill-status');
  const results = document.querySelector('#skill-results');
  const rows = [...document.querySelectorAll('[data-skill]')];
  const groups = [...new Set(rows.map((row) => row.closest('section')).filter(Boolean))];
  const searchable = new Map(rows.map((row) => [row, row.textContent.toLowerCase()]));
  function filterSkills() {
    const terms = query.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    let count = 0;
    for (const row of rows) {
      row.hidden = !(
        terms.every((term) => searchable.get(row).includes(term)) &&
        (status.value === 'all' || row.dataset.status === status.value)
      );
      if (!row.hidden) count++;
    }
    for (const group of groups) {
      // Keep the filters available when their own section has no matching rows.
      group.hidden = !group.contains(skillForm) &&
        !rows.some((row) => row.closest('section') === group && !row.hidden);
      group.querySelectorAll('table').forEach((table) => {
        const skills = [...table.querySelectorAll('[data-skill]')];
        const wrapper = table.closest('.table-scroll');
        if (wrapper) wrapper.hidden = skills.length > 0 && skills.every((row) => row.hidden);
      });
    }
    results.textContent = count
      ? `${count} of ${rows.length} entries shown.`
      : 'No matching entries. Try a task such as testing, or clear the filters.';
  }
  function revealLinkedSkill() {
    if (!location.hash) return;
    const target = document.getElementById(location.hash.slice(1));
    if (!target?.matches('[data-skill], .ai-help')) return;
    query.value = '';
    status.value = 'all';
    filterSkills();
    target.scrollIntoView({ block: 'start' });
  }
  skillForm.addEventListener('submit', (event) => event.preventDefault());
  skillForm.addEventListener('input', filterSkills);
  skillForm.addEventListener('change', filterSkills);
  skillForm.addEventListener('reset', () => {
    setTimeout(() => {
      query.value = '';
      status.value = 'all';
      filterSkills();
    }, 0);
  });
  window.addEventListener('hashchange', revealLinkedSkill);
  filterSkills();
  revealLinkedSkill();
}

// Top reading-progress telemetry bar inside the sticky header.
const siteHeader = document.querySelector('.site-header');
let progressBar = null;
if (siteHeader && !reducedMotionQuery.matches) {
  progressBar = document.createElement('div');
  progressBar.className = 'reading-progress';
  progressBar.setAttribute('aria-hidden', 'true');
  siteHeader.appendChild(progressBar);
}

// Festive theme loader (scoped strictly to .site-header and .landing).
// Resolved automatically from the GMT+8 schedule in `themes/themes.js` and
// updated live across scheduled boundaries without reloading the page.
(function initHeaderThemeSystem() {
  if (!siteHeader) return;
  const headerInner = siteHeader.querySelector('.header-inner');
  if (!headerInner) return;
  const landingEl = document.querySelector('.landing');

  const STYLESHEET_ID = 'header-theme-stylesheet';
  const MAX_TIMEOUT_MS = 2147483647;
  const scriptEl = document.querySelector('script[src*="site.js"]');
  const assetBase = scriptEl ? scriptEl.src : window.location.href;
  const resolveAsset = (relativePath) => new URL(relativePath, assetBase).href;

  const fallbackDeck = {
    activeTheme: 'main',
    themes: [
      {
        id: 'main',
        label: 'Main',
        stylesheet: 'themes/main.css',
        greeting: '',
      },
    ],
  };

  function setupWithDeck(rawDeck) {
    const deck =
      rawDeck && Array.isArray(rawDeck.themes) && rawDeck.themes.length
        ? rawDeck
        : fallbackDeck;
    const themeMap = new Map(deck.themes.map((t) => [t.id, t]));

    function resolveScheduledThemeId(nowMs) {
      const configuredId =
        typeof deck.resolveActiveTheme === 'function'
          ? deck.resolveActiveTheme(nowMs)
          : deck.activeTheme || deck.defaultTheme;
      return themeMap.has(configuredId) ? configuredId : deck.themes[0].id;
    }

    // Decorative backdrop layer confined to .site-header
    let decorEl = siteHeader.querySelector('.header-theme-decor');
    if (!decorEl) {
      decorEl = document.createElement('div');
      decorEl.className = 'header-theme-decor';
      decorEl.setAttribute('aria-hidden', 'true');
      const accentEl = document.createElement('div');
      accentEl.className = 'header-theme-accent';
      accentEl.setAttribute('aria-hidden', 'true');
      decorEl.appendChild(accentEl);
      siteHeader.prepend(decorEl);
    }

    // Group right-side header pills without altering existing HTML files
    let controlsEl = headerInner.querySelector('.header-controls');
    if (!controlsEl) {
      controlsEl = document.createElement('div');
      controlsEl.className = 'header-controls';
      const orgEl = headerInner.querySelector('.organisation');
      if (orgEl) {
        headerInner.insertBefore(controlsEl, orgEl);
        controlsEl.appendChild(orgEl);
      } else {
        headerInner.appendChild(controlsEl);
      }
    }

    let festiveTagEl = controlsEl.querySelector('.header-festive-tag');
    if (!festiveTagEl) {
      festiveTagEl = document.createElement('span');
      festiveTagEl.className = 'header-festive-tag';
      festiveTagEl.setAttribute('aria-hidden', 'true');
      controlsEl.prepend(festiveTagEl);
    }

    let activeThemeCleanup = null;
    let appliedThemeId = null;
    let boundaryTimerId = 0;
    const THEME_SCRIPT_ID = 'header-theme-script';

    function runThemeScript(theme) {
      if (typeof activeThemeCleanup === 'function') {
        activeThemeCleanup();
        activeThemeCleanup = null;
      }
      if (!theme || !theme.script) return;

      const mount = () => {
        if (siteHeader.getAttribute('data-header-theme') !== theme.id) return;
        const registry = window.AISDLC_HEADER_THEME_SCRIPTS;
        const fn = registry && registry[theme.id];
        if (typeof fn === 'function') {
          activeThemeCleanup = fn({
            header: siteHeader,
            festiveTag: festiveTagEl,
            theme,
          });
        }
      };

      if (window.AISDLC_HEADER_THEME_SCRIPTS && typeof window.AISDLC_HEADER_THEME_SCRIPTS[theme.id] === 'function') {
        mount();
        return;
      }

      const src = resolveAsset(theme.script);
      let themeScriptEl = document.getElementById(THEME_SCRIPT_ID);
      if (themeScriptEl && themeScriptEl.src === src) {
        mount();
        return;
      }
      if (themeScriptEl) {
        themeScriptEl.remove();
      }
      themeScriptEl = document.createElement('script');
      themeScriptEl.id = THEME_SCRIPT_ID;
      themeScriptEl.src = src;
      themeScriptEl.onload = mount;
      document.head.appendChild(themeScriptEl);
    }

    function applyTheme(themeId) {
      const theme = themeMap.get(themeId) || themeMap.get(resolveScheduledThemeId());
      if (!theme) return;
      if (appliedThemeId === theme.id) return;
      appliedThemeId = theme.id;

      siteHeader.setAttribute('data-header-theme', theme.id);
      if (landingEl) {
        landingEl.setAttribute('data-festive-theme', theme.id);
      }
      if (festiveTagEl) {
        festiveTagEl.textContent = theme.greeting || '';
      }

      const existingLinkEl = document.getElementById(STYLESHEET_ID);
      if (theme.stylesheet) {
        const href = resolveAsset(theme.stylesheet);
        let linkEl = existingLinkEl;
        if (!linkEl) {
          linkEl = document.createElement('link');
          linkEl.id = STYLESHEET_ID;
          linkEl.rel = 'stylesheet';
          document.head.appendChild(linkEl);
        }
        if (linkEl.href !== href) {
          linkEl.href = href;
        }
      } else if (existingLinkEl) {
        existingLinkEl.remove();
      }

      runThemeScript(theme);
    }

    function clearBoundaryTimer() {
      if (boundaryTimerId) {
        window.clearTimeout(boundaryTimerId);
        boundaryTimerId = 0;
      }
    }

    function scheduleNextBoundaryCheck() {
      clearBoundaryTimer();
      if (typeof deck.nextTransitionAt !== 'function') return;
      const nowMs = Date.now();
      const nextBoundaryMs = deck.nextTransitionAt(nowMs);
      if (typeof nextBoundaryMs !== 'number' || !Number.isFinite(nextBoundaryMs)) return;
      const delayMs = Math.min(MAX_TIMEOUT_MS, Math.max(1, nextBoundaryMs - nowMs));
      boundaryTimerId = window.setTimeout(() => {
        boundaryTimerId = 0;
        syncScheduledTheme();
      }, delayMs);
    }

    function syncScheduledTheme() {
      applyTheme(resolveScheduledThemeId());
      scheduleNextBoundaryCheck();
    }

    // Allow optional `?theme=<id>` query override for admin previewing
    const params = new URLSearchParams(window.location.search);
    const previewTheme = params.get('theme');
    if (previewTheme && themeMap.has(previewTheme)) {
      applyTheme(previewTheme);
      return;
    }

    syncScheduledTheme();

    document.addEventListener('visibilitychange', () => {
      if (!document.hidden) {
        syncScheduledTheme();
      }
    });
    window.addEventListener('focus', syncScheduledTheme);
    window.addEventListener('pageshow', syncScheduledTheme);
    window.addEventListener('pagehide', clearBoundaryTimer);
  }

  if (window.AISDLC_HEADER_THEMES) {
    setupWithDeck(window.AISDLC_HEADER_THEMES);
    return;
  }

  const deckScript = document.createElement('script');
  deckScript.src = resolveAsset('themes/themes.js');
  deckScript.onload = () => setupWithDeck(window.AISDLC_HEADER_THEMES);
  deckScript.onerror = () => setupWithDeck(fallbackDeck);
  document.head.appendChild(deckScript);
})();

function updateReadingProgress() {
  if (!progressBar) return;
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  const ratio = maxScroll > 0 ? Math.min(1, Math.max(0, window.scrollY / maxScroll)) : 0;
  progressBar.style.transform = `scaleX(${ratio.toFixed(4)})`;
}

if (sections.length || progressBar) {
  let scheduled = false;
  window.addEventListener(
    'scroll',
    () => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(() => {
        if (sections.length) updateContents();
        updateReadingProgress();
        scheduled = false;
      });
    },
    { passive: true }
  );
  window.addEventListener('resize', () => {
    if (sections.length) updateContents();
    updateReadingProgress();
  });
  if (sections.length) updateContents();
  updateReadingProgress();
}

// Purposeful progressive-enhancement scroll-reveal using IntersectionObserver.
// Only animate compact leaf cards (never entire <section> containers, so hash jumps
// and long sections like #models-access or #sources are always immediately visible).
if (!reducedMotionQuery.matches && 'IntersectionObserver' in window) {
  const revealTargets = [
    ...document.querySelectorAll(
      '.task-entry li, .callout, .next-step, .discovery-path-card, .implementation-path-card'
    ),
  ];
  const revealPassed = () => {
    const thresholdY = (window.innerHeight || 900) * 1.15;
    revealTargets.forEach((el) => {
      if (!el.classList.contains('reveal-ready') || el.classList.contains('is-visible')) return;
      if (el.getBoundingClientRect().top <= thresholdY) {
        el.classList.add('is-visible');
      }
    });
  };
  const viewportH = window.innerHeight || 900;
  const belowFold = revealTargets.filter((el) => el.getBoundingClientRect().top > viewportH * 0.98);
  belowFold.forEach((el) => el.classList.add('reveal-ready'));

  if (belowFold.length) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting || entry.boundingClientRect.top <= (window.innerHeight || 900)) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '140px 0px 80px 0px', threshold: 0 }
    );
    belowFold.forEach((el) => revealObserver.observe(el));
    window.addEventListener('hashchange', () => requestAnimationFrame(revealPassed));
    window.addEventListener('scroll', revealPassed, { passive: true });
    requestAnimationFrame(revealPassed);
  }
}

// Holographic cursor-tracking light sheen on interactive cards (fine pointers only).
if (!reducedMotionQuery.matches && window.matchMedia('(pointer: fine)').matches) {
  document
    .querySelectorAll('.task-entry li, .discovery-path-card, .implementation-path-card')
    .forEach((card) => {
      let raf = 0;
      card.addEventListener('pointermove', (event) => {
        const rect = card.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const x = event.clientX - rect.left;
        const y = event.clientY - rect.top;
        if (raf) cancelAnimationFrame(raf);
        raf = requestAnimationFrame(() => {
          card.style.setProperty('--mx', `${x.toFixed(1)}px`);
          card.style.setProperty('--my', `${y.toFixed(1)}px`);
        });
      });
      card.addEventListener('pointerleave', () => {
        if (raf) cancelAnimationFrame(raf);
        card.style.removeProperty('--mx');
        card.style.removeProperty('--my');
      });
    });
}

// Keep the complete text equivalent and worked-example disclosures available in printed copies.
let printDetails = [];
window.addEventListener('beforeprint', () => {
  printing = true;
  const targets = new Set(
    document.querySelectorAll(
      'article details, .figure-reading, .concept-reference, .tech-scan-detail, details.worked-example, details.deep-dive, details.case-extra-library, details.case-supplement, details.implementation-case-extras, details.implementation-case-supplement, #delivery-reference details'
    )
  );
  printDetails = [...targets].map((el) => [el, el.open]);
  printDetails.forEach(([el]) => {
    el.open = true;
  });
});
window.addEventListener('afterprint', () => {
  printDetails.forEach(([el, open]) => {
    el.open = open;
  });
  printing = false;
});

/* Primary shortcuts complement the complete guide navigation in the rail. */
const identity = document.querySelector('.header-inner .identity');
if (identity) {
  const shortcuts = document.createElement('nav');
  shortcuts.className = 'shortcuts';
  shortcuts.setAttribute('aria-label', 'Handbook');
  const current = location.pathname.split('/').pop() || 'index.html';
  for (const [title, href] of [
    ['Home', 'index.html'],
    ['Guide', navigation?.id === 'guide-navigation' ? '#guide-navigation' : 'index.html#guide-navigation'],
    ['Tech Radar', 'tech-radar.html'],
    ['Training', 'training-maintenance.html'],
    ['About', 'about.html'],
  ]) {
    const link = document.createElement('a');
    link.href = href;
    link.textContent = title;
    if (current === href) link.setAttribute('aria-current', 'page');
    shortcuts.append(link);
  }
  identity.after(shortcuts);
}

function showGuide() {
  if (navigation && location.hash === '#guide-navigation') navigation.open = true;
}
showGuide();
window.addEventListener('hashchange', showGuide);
document.querySelectorAll('a[href$="#guide-navigation"]').forEach(link => {
  link.addEventListener('click', () => {
    if (navigation?.id === 'guide-navigation') navigation.open = true;
  });
});
