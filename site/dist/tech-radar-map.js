/**
 * Tech Radar Visual Wave Map
 *
 * Reads every product table on `tech-radar.html` directly from the DOM,
 * attaches a "Visual map" button to each table, and opens a 3-band concentric
 * wave-arc SVG popup (Hold / Do not use -> Emerging -> Available) with zoom,
 * pan, product inspection, and keyboard-accessible close controls.
 */
(function initTechRadarVisualMap() {
  const article = document.querySelector('.tech-radar-article');
  if (!article) return;

  const SVG_NS = 'http://www.w3.org/2000/svg';
  const VIEW_W = 880;
  const VIEW_H = 650;
  const PLOT = { x: 100, y: 74, w: 720, h: 500 };
  const ORIGIN = { cx: PLOT.x + PLOT.w, cy: PLOT.y };
  // Concentric radii from top-right corner (ORIGIN)
  const R_AVAILABLE = 345; // Innermost top-right band: Available
  const R_EMERGING = 540;  // Middle band: Emerging
  // Everything outside R_EMERGING within PLOT is Band 0: Hold / Do not use

  function cleanCellText(cell) {
    if (!cell) return '';
    const clone = cell.cloneNode(true);
    clone.querySelectorAll('.cell-label').forEach((el) => el.remove());
    return clone.textContent.replace(/\s+/g, ' ').trim();
  }

  function parseTableDatasets() {
    const datasets = [];
    const sections = [...article.querySelectorAll('section[id]')];

    sections.forEach((section) => {
      if (section.id === 'how-to-read' || section.id === 'sources') return;
      const h2 = section.querySelector('h2');
      const categoryTitle = h2 ? h2.textContent.trim() : section.id;
      const wrappers = [...section.querySelectorAll('.table-scroll')];

      wrappers.forEach((wrapper, idx) => {
        const table = wrapper.querySelector('table');
        if (!table) return;

        // Find nearest preceding <h3> inside the same section for sub-group title
        let subTitle = '';
        let prev = wrapper.previousElementSibling;
        while (prev) {
          if (prev.tagName === 'H3') {
            subTitle = prev.textContent.trim();
            break;
          }
          if (prev.tagName === 'H2') break;
          prev = prev.previousElementSibling;
        }

        const title = subTitle ? `${categoryTitle} — ${subTitle}` : categoryTitle;
        const shortTitle = subTitle || categoryTitle;
        const rows = [...table.querySelectorAll('tbody tr')];
        if (!rows.length) return;

        const products = rows.map((row, rowIdx) => {
          const th = row.querySelector('th');
          const tds = [...row.querySelectorAll('td')];
          const name = cleanCellText(th);
          const summary = cleanCellText(tds[0]);
          const type = cleanCellText(tds[1]);
          const statusCell = tds[2];
          const version = cleanCellText(tds[3]);

          const badgeTexts = statusCell
            ? [...statusCell.querySelectorAll('.status, .badge')].map((el) =>
                el.textContent.replace(/\s+/g, ' ').trim()
              )
            : [];
          const lower = badgeTexts.map((b) => b.toLowerCase());
          const conditions = lower.some((b) => b.includes('conditions'));
          const isDoNotUse = lower.some((b) => b.includes('do not use'));
          const isHold = lower.some((b) => b === 'hold');
          const isEmerging = lower.some((b) => b.includes('emerging'));
          const isAvailable = lower.some((b) => b.includes('available'));

          let band = 'outer'; // Hold / Do not use
          let statusKind = 'hold';
          if (isDoNotUse) {
            band = 'outer';
            statusKind = 'do-not-use';
          } else if (isHold) {
            band = 'outer';
            statusKind = 'hold';
          } else if (isAvailable) {
            band = 'available';
            statusKind = 'available';
          } else if (isEmerging) {
            band = 'emerging';
            statusKind = 'emerging';
          }

          return {
            id: `${section.id}-${idx}-${rowIdx}`,
            name,
            summary,
            type,
            version,
            badges: badgeTexts,
            band,
            statusKind,
            conditions,
            rowEl: row,
          };
        });

        datasets.push({
          id: `${section.id}-${idx}`,
          sectionId: section.id,
          categoryTitle,
          shortTitle,
          title,
          wrapper,
          products,
        });
      });
    });

    return datasets;
  }

  function svgEl(tag, attrs = {}, text) {
    const el = document.createElementNS(SVG_NS, tag);
    for (const [k, v] of Object.entries(attrs)) {
      el.setAttribute(k, String(v));
    }
    if (text !== undefined) el.textContent = text;
    return el;
  }

  function angleBoundsForRadius(r, padX = 42, padY = 34) {
    const minX = PLOT.x + padX;
    const maxX = PLOT.x + PLOT.w - padX;
    const minY = PLOT.y + padY;
    const maxY = PLOT.y + PLOT.h - padY;

    // Point on circle centered at ORIGIN: x = cx + r*cos(t), y = cy + r*sin(t)
    // Quadrant is bottom-left: t in [pi/2, pi]
    const cosMin = Math.max(-1, Math.min(1, (minX - ORIGIN.cx) / r));
    const cosMax = Math.max(-1, Math.min(1, (maxX - ORIGIN.cx) / r));
    const sinMin = Math.max(-1, Math.min(1, (minY - ORIGIN.cy) / r));
    const sinMax = Math.max(-1, Math.min(1, (maxY - ORIGIN.cy) / r));

    // As t goes from pi/2 -> pi: cos(t) decreases from 0 -> -1, sin(t) decreases from 1 -> 0
    let tStart = Math.max(Math.PI / 2 + 0.08, Math.acos(cosMax));
    let tEnd = Math.min(Math.PI - 0.08, Math.acos(cosMin));

    // Also satisfy y <= maxY (sin(t) <= sinMax) and y >= minY (sin(t) >= sinMin)
    if (sinMax < 1) {
      tStart = Math.max(tStart, Math.PI - Math.asin(sinMax));
    }
    if (sinMin > 0) {
      tEnd = Math.min(tEnd, Math.PI - Math.asin(sinMin));
    }
    if (tEnd <= tStart + 0.05) {
      const mid = (tStart + tEnd) / 2;
      return [mid, mid];
    }
    return [tStart, tEnd];
  }

  function distributeOnRings(items, radii) {
    const placed = [];
    if (!items.length) return placed;

    // Assign items across sub-rings proportionally to ring radius
    const totalWeight = radii.reduce((acc, r) => acc + r, 0);
    const buckets = radii.map(() => []);
    let remaining = items.length;
    radii.forEach((r, idx) => {
      if (idx === radii.length - 1) {
        buckets[idx] = items.slice(items.length - remaining);
      } else {
        const share = Math.max(1, Math.round((items.length * r) / totalWeight));
        const take = Math.min(remaining, share);
        buckets[idx] = items.slice(items.length - remaining, items.length - remaining + take);
        remaining -= take;
      }
    });

    buckets.forEach((bucket, ringIdx) => {
      if (!bucket.length) return;
      const r = radii[ringIdx];
      const [tStart, tEnd] = angleBoundsForRadius(r);
      const count = bucket.length;
      const span = tEnd - tStart;
      bucket.forEach((item, i) => {
        // Slightly stagger alternating sub-rings so dots sit in diagonal pockets
        const baseFrac = count === 1 ? 0.5 : (i + 0.5) / count;
        const stagger = count > 2 && ringIdx % 2 === 1 ? (0.12 / count) * (i % 2 === 0 ? 1 : -1) : 0;
        const frac = Math.max(0.04, Math.min(0.96, baseFrac + stagger));
        // Larger deterministic radial stagger on dense arcs so adjacent labels clear each other
        const rJitter = count > 5 ? (i % 2 === 0 ? -13 : 13) : count > 3 ? (i % 2 === 0 ? -9 : 9) : 0;
        const rr = r + rJitter;
        const t = tStart + frac * span;
        const x = ORIGIN.cx + rr * Math.cos(t);
        const y = ORIGIN.cy + rr * Math.sin(t);
        placed.push({ item, x, y, r: rr, t });
      });
    });

    return placed;
  }

  function computeLayout(products) {
    const available = products.filter((p) => p.band === 'available');
    const emerging = products.filter((p) => p.band === 'emerging');
    const outer = products.filter((p) => p.band === 'outer');

    // Keep unconditional Available deeper inside the Available arc and conditional
    // Available slightly closer to the Emerging boundary for natural visual grouping.
    const availUncond = available.filter((p) => !p.conditions);
    const availCond = available.filter((p) => p.conditions);

    let availPlaced = [];
    if (availUncond.length && availCond.length) {
      const innerRadii = availUncond.length > 8
        ? [92, 148, 202]
        : availUncond.length > 4
          ? [108, 182]
          : [148];
      const outerRadii = availCond.length > 8
        ? [242, 282, 318]
        : availCond.length > 5
          ? [244, 304]
          : [276];
      availPlaced = [
        ...distributeOnRings(availUncond, innerRadii),
        ...distributeOnRings(availCond, outerRadii),
      ];
    } else if (available.length > 12) {
      availPlaced = distributeOnRings(available, [96, 162, 232, 302]);
    } else if (available.length > 8) {
      availPlaced = distributeOnRings(available, [112, 204, 294]);
    } else if (available.length > 4) {
      availPlaced = distributeOnRings(available, [156, 272]);
    } else {
      availPlaced = distributeOnRings(available, [215]);
    }

    let emergingPlaced = [];
    if (emerging.length > 10) {
      emergingPlaced = distributeOnRings(emerging, [384, 442, 502]);
    } else if (emerging.length > 5) {
      emergingPlaced = distributeOnRings(emerging, [396, 486]);
    } else {
      emergingPlaced = distributeOnRings(emerging, [442]);
    }

    let outerPlaced = [];
    if (outer.length > 5) {
      outerPlaced = distributeOnRings(outer, [595, 670]);
    } else {
      outerPlaced = distributeOnRings(outer, [620]);
    }

    const all = [...availPlaced, ...emergingPlaced, ...outerPlaced];

    // Separate dot footprints from placed labels for weighted collision scoring
    const dotBoxes = all.map((p) => ({
      x1: p.x - 12,
      y1: p.y - 12,
      x2: p.x + 12,
      y2: p.y + 12,
    }));
    const labelBoxes = [];

    function intersects(a, b, pad = 2) {
      return !(a.x2 + pad < b.x1 || a.x1 - pad > b.x2 || a.y2 + pad < b.y1 || a.y1 - pad > b.y2);
    }

    function insidePlot(box) {
      return (
        box.x1 >= PLOT.x + 6 &&
        box.x2 <= PLOT.x + PLOT.w - 6 &&
        box.y1 >= PLOT.y + 8 &&
        box.y2 <= PLOT.y + PLOT.h - 6
      );
    }

    all.forEach((node) => {
      const label = node.item.name.length > 30
        ? `${node.item.name.slice(0, 28)}…`
        : node.item.name;
      node.displayName = label;
      const w = Math.max(44, label.length * 7.2 + 16);

      const candidates = [
        { anchor: 'start', lx: node.x + 14, ly: node.y + 4, box: { x1: node.x + 11, y1: node.y - 10, x2: node.x + 11 + w, y2: node.y + 10 } },
        { anchor: 'end', lx: node.x - 14, ly: node.y + 4, box: { x1: node.x - 11 - w, y1: node.y - 10, x2: node.x - 11, y2: node.y + 10 } },
        { anchor: 'middle', lx: node.x, ly: node.y - 15, box: { x1: node.x - w / 2, y1: node.y - 29, x2: node.x + w / 2, y2: node.y - 9 } },
        { anchor: 'middle', lx: node.x, ly: node.y + 24, box: { x1: node.x - w / 2, y1: node.y + 10, x2: node.x + w / 2, y2: node.y + 30 } },
        { anchor: 'start', lx: node.x + 14, ly: node.y - 14, box: { x1: node.x + 11, y1: node.y - 28, x2: node.x + 11 + w, y2: node.y - 8 } },
        { anchor: 'start', lx: node.x + 14, ly: node.y + 21, box: { x1: node.x + 11, y1: node.y + 7, x2: node.x + 11 + w, y2: node.y + 27 } },
        { anchor: 'end', lx: node.x - 14, ly: node.y - 14, box: { x1: node.x - 11 - w, y1: node.y - 28, x2: node.x - 11, y2: node.y - 8 } },
        { anchor: 'end', lx: node.x - 14, ly: node.y + 21, box: { x1: node.x - 11 - w, y1: node.y + 7, x2: node.x - 11, y2: node.y + 27 } },
        { anchor: 'start', lx: node.x + 18, ly: node.y - 24, box: { x1: node.x + 15, y1: node.y - 38, x2: node.x + 15 + w, y2: node.y - 18 } },
        { anchor: 'end', lx: node.x - 18, ly: node.y - 24, box: { x1: node.x - 15 - w, y1: node.y - 38, x2: node.x - 15, y2: node.y - 18 } },
        { anchor: 'start', lx: node.x + 18, ly: node.y + 30, box: { x1: node.x + 15, y1: node.y + 16, x2: node.x + 15 + w, y2: node.y + 36 } },
        { anchor: 'end', lx: node.x - 18, ly: node.y + 30, box: { x1: node.x - 15 - w, y1: node.y + 16, x2: node.x - 15, y2: node.y + 36 } },
      ];

      let best = candidates[0];
      let bestPenalty = Infinity;

      candidates.forEach((cand, candIdx) => {
        let penalty = (insidePlot(cand.box) ? 0 : 1200) + candIdx * 2;
        dotBoxes.forEach((dot) => {
          if (intersects(cand.box, dot, 2)) penalty += 420;
        });
        labelBoxes.forEach((lbl) => {
          if (intersects(cand.box, lbl, 3)) penalty += 260;
        });
        if (penalty < bestPenalty) {
          bestPenalty = penalty;
          best = cand;
        }
      });

      node.anchor = best.anchor;
      node.lx = best.lx;
      node.ly = best.ly;
      node.box = { ...best.box };
      labelBoxes.push(node.box);
    });

    // Iterative label-vs-label and label-vs-dot de-collision pass
    for (let iter = 0; iter < 18; iter++) {
      let moved = false;
      for (let i = 0; i < all.length; i++) {
        const a = all[i];
        // Push away from other labels
        for (let j = i + 1; j < all.length; j++) {
          const b = all[j];
          if (intersects(a.box, b.box, 2)) {
            const overlapY = Math.min(a.box.y2, b.box.y2) - Math.max(a.box.y1, b.box.y1);
            const push = Math.max(3, overlapY / 2 + 2.5);
            const dir = a.ly <= b.ly ? -1 : 1;
            const nextAy = Math.max(PLOT.y + 18, Math.min(PLOT.y + PLOT.h - 10, a.ly + dir * push));
            const nextBy = Math.max(PLOT.y + 18, Math.min(PLOT.y + PLOT.h - 10, b.ly - dir * push));
            const dyA = nextAy - a.ly;
            const dyB = nextBy - b.ly;
            a.ly = nextAy;
            a.box.y1 += dyA;
            a.box.y2 += dyA;
            b.ly = nextBy;
            b.box.y1 += dyB;
            b.box.y2 += dyB;
            moved = true;
          }
        }
        // Push away from any dot footprint it overlaps
        for (let k = 0; k < dotBoxes.length; k++) {
          const dot = dotBoxes[k];
          if (intersects(a.box, dot, 1)) {
            const dotCy = (dot.y1 + dot.y2) / 2;
            const lblCy = (a.box.y1 + a.box.y2) / 2;
            const dir = lblCy <= dotCy ? -1 : 1;
            const nextAy = Math.max(PLOT.y + 18, Math.min(PLOT.y + PLOT.h - 10, a.ly + dir * 5));
            const dyA = nextAy - a.ly;
            if (Math.abs(dyA) > 0.1) {
              a.ly = nextAy;
              a.box.y1 += dyA;
              a.box.y2 += dyA;
              moved = true;
            }
          }
        }
      }
      if (!moved) break;
    }

    return all;
  }

  function buildWaveSvg(dataset, handlers) {
    const { onHoverProduct, onLockProduct } = handlers;
    const svg = svgEl('svg', {
      class: 'radar-wave-svg',
      viewBox: `0 0 ${VIEW_W} ${VIEW_H}`,
      width: VIEW_W,
      height: VIEW_H,
      role: 'img',
      'aria-label': `${dataset.title} status wave map (${dataset.products.length} products)`,
    });

    svg.appendChild(svgEl('title', {}, `${dataset.title} — status wave map`));

    const defs = svgEl('defs');
    const clip = svgEl('clipPath', { id: 'radar-wave-clip' });
    clip.appendChild(svgEl('rect', { x: PLOT.x, y: PLOT.y, width: PLOT.w, height: PLOT.h, rx: 6 }));
    defs.appendChild(clip);

    // Outer band gradient (Hold / Do not use) — handbook --surface-subtle to --surface-selected
    const gOuter = svgEl('linearGradient', { id: 'rw-outer', x1: '0%', y1: '100%', x2: '100%', y2: '0%' });
    gOuter.appendChild(svgEl('stop', { offset: '0%', 'stop-color': '#f3f6fb' }));
    gOuter.appendChild(svgEl('stop', { offset: '100%', 'stop-color': '#e8f0ff' }));
    defs.appendChild(gOuter);

    // Middle band gradient (Emerging) — handbook --accent-soft cobalt-ice
    const gMid = svgEl('radialGradient', { id: 'rw-mid', cx: '100%', cy: '0%', r: '100%' });
    gMid.appendChild(svgEl('stop', { offset: '0%', 'stop-color': '#bfdbfe' }));
    gMid.appendChild(svgEl('stop', { offset: '65%', 'stop-color': '#cfe5fe' }));
    gMid.appendChild(svgEl('stop', { offset: '100%', 'stop-color': '#dbeafe' }));
    defs.appendChild(gMid);

    // Inner band gradient (Available) — restrained precision cobalt-to-sky ramp
    const gInner = svgEl('radialGradient', { id: 'rw-inner', cx: '88%', cy: '12%', r: '95%' });
    gInner.appendChild(svgEl('stop', { offset: '0%', 'stop-color': '#2563eb', 'stop-opacity': '0.88' }));
    gInner.appendChild(svgEl('stop', { offset: '48%', 'stop-color': '#60a5fa', 'stop-opacity': '0.86' }));
    gInner.appendChild(svgEl('stop', { offset: '100%', 'stop-color': '#93c5fd', 'stop-opacity': '0.92' }));
    defs.appendChild(gInner);

    // Subtle architectural micro-grid pattern matching the handbook's 2D diagram canvas
    const gridPat = svgEl('pattern', { id: 'rw-grid', width: 28, height: 28, patternUnits: 'userSpaceOnUse' });
    gridPat.appendChild(svgEl('circle', { cx: 14, cy: 14, r: 0.9, fill: 'rgba(15, 35, 75, 0.08)' }));
    defs.appendChild(gridPat);

    // Axis arrowhead marker (--border-control)
    const arrow = svgEl('marker', {
      id: 'rw-arrow',
      viewBox: '0 0 10 10',
      refX: 8,
      refY: 5,
      markerWidth: 7,
      markerHeight: 7,
      orient: 'auto-start-reverse',
    });
    arrow.appendChild(svgEl('path', { d: 'M0 1 L9 5 L0 9 Z', fill: '#4a5c7c' }));
    defs.appendChild(arrow);

    svg.appendChild(defs);

    // Clipped 3-band wave backdrop
    const waveGroup = svgEl('g', { 'clip-path': 'url(#radar-wave-clip)' });
    waveGroup.appendChild(svgEl('rect', {
      x: PLOT.x,
      y: PLOT.y,
      width: PLOT.w,
      height: PLOT.h,
      fill: 'url(#rw-outer)',
    }));
    waveGroup.appendChild(svgEl('circle', {
      cx: ORIGIN.cx,
      cy: ORIGIN.cy,
      r: R_EMERGING,
      fill: 'url(#rw-mid)',
      stroke: 'rgba(255, 255, 255, 0.82)',
      'stroke-width': 1.75,
    }));
    waveGroup.appendChild(svgEl('circle', {
      cx: ORIGIN.cx,
      cy: ORIGIN.cy,
      r: R_AVAILABLE,
      fill: 'url(#rw-inner)',
      stroke: 'rgba(255, 255, 255, 0.85)',
      'stroke-width': 1.75,
    }));
    waveGroup.appendChild(svgEl('rect', {
      x: PLOT.x,
      y: PLOT.y,
      width: PLOT.w,
      height: PLOT.h,
      fill: 'url(#rw-grid)',
      'pointer-events': 'none',
    }));
    svg.appendChild(waveGroup);

    // Crisp outer frame
    svg.appendChild(svgEl('rect', {
      x: PLOT.x,
      y: PLOT.y,
      width: PLOT.w,
      height: PLOT.h,
      rx: 6,
      fill: 'none',
      stroke: 'rgba(15, 35, 75, 0.22)',
      'stroke-width': 1.25,
    }));

    // Top band labels + tick marks (matching the Forrester Wave header layout)
    const xOuterEnd = ORIGIN.cx - R_EMERGING;
    const xMidEnd = ORIGIN.cx - R_AVAILABLE;
    const bandHeaders = [
      { label: 'Hold / Do not use', x: (PLOT.x + xOuterEnd) / 2, count: dataset.products.filter((p) => p.band === 'outer').length },
      { label: 'Emerging', x: (xOuterEnd + xMidEnd) / 2, count: dataset.products.filter((p) => p.band === 'emerging').length },
      { label: 'Available', x: (xMidEnd + PLOT.x + PLOT.w) / 2, count: dataset.products.filter((p) => p.band === 'available').length },
    ];

    bandHeaders.forEach((hdr) => {
      svg.appendChild(svgEl('line', {
        x1: hdr.x,
        y1: PLOT.y - 12,
        x2: hdr.x,
        y2: PLOT.y,
        stroke: '#64748b',
        'stroke-width': 1.2,
      }));
      svg.appendChild(svgEl('text', {
        x: hdr.x,
        y: PLOT.y - 22,
        'text-anchor': 'middle',
        class: 'radar-wave-band-label',
      }, `${hdr.label} (${hdr.count})`));
    });

    // Left vertical axis arrow & label
    svg.appendChild(svgEl('line', {
      x1: PLOT.x - 18,
      y1: PLOT.y + PLOT.h,
      x2: PLOT.x - 18,
      y2: PLOT.y + 4,
      stroke: '#4a5c7c',
      'stroke-width': 1.5,
      'marker-end': 'url(#rw-arrow)',
    }));
    const leftLabel = svgEl('text', {
      x: 34,
      y: PLOT.y + PLOT.h / 2,
      'text-anchor': 'middle',
      class: 'radar-wave-axis-label',
      transform: `rotate(-90 34 ${PLOT.y + PLOT.h / 2})`,
    }, 'Adoption readiness');
    svg.appendChild(leftLabel);

    // Bottom horizontal axis arrow & label
    svg.appendChild(svgEl('line', {
      x1: PLOT.x,
      y1: PLOT.y + PLOT.h + 18,
      x2: PLOT.x + PLOT.w - 4,
      y2: PLOT.y + PLOT.h + 18,
      stroke: '#4a5c7c',
      'stroke-width': 1.5,
      'marker-end': 'url(#rw-arrow)',
    }));
    svg.appendChild(svgEl('text', {
      x: PLOT.x + PLOT.w / 2,
      y: PLOT.y + PLOT.h + 40,
      'text-anchor': 'middle',
      class: 'radar-wave-axis-label',
    }, 'Maturity & availability'));

    svg.appendChild(svgEl('text', {
      x: PLOT.x + PLOT.w,
      y: VIEW_H - 12,
      'text-anchor': 'end',
      class: 'radar-wave-footnote',
    }, 'Grouped by status band · position within each band is spaced for legibility, not a numerical ranking'));

    // Product dots & labels
    const nodes = computeLayout(dataset.products);
    const nodeGroups = [];

    nodes.forEach((node) => {
      const g = svgEl('g', {
        class: 'radar-wave-node',
        tabindex: '0',
        role: 'button',
        'aria-label': `${node.item.name}: ${node.item.badges.join(', ') || node.item.statusKind}`,
        'data-product-id': node.item.id,
      });

      // Invisible touch-friendly hit circle so dots stay tappable on coarse pointers
      g.appendChild(svgEl('circle', {
        cx: node.x,
        cy: node.y,
        r: 16,
        fill: 'transparent',
        class: 'radar-node-hit',
      }));

      // Optional warm-amber halo with clean white separation for Conditions apply
      if (node.item.conditions) {
        g.appendChild(svgEl('circle', {
          cx: node.x,
          cy: node.y,
          r: 10.6,
          fill: '#ffffff',
          stroke: '#b45309',
          'stroke-width': 2.1,
        }));
      }

      const dotAttrs = {
        class: 'radar-node-dot',
        cx: node.x,
        cy: node.y,
        r: 7.4,
        fill: '#ffffff',
        stroke: '#0a1630',
        'stroke-width': 1.85,
      };
      if (node.item.statusKind === 'hold') {
        dotAttrs.fill = '#f3f6fb';
        dotAttrs.stroke = '#4a5c7c';
        dotAttrs['stroke-dasharray'] = '3 2';
      } else if (node.item.statusKind === 'do-not-use') {
        dotAttrs.stroke = '#991b1b';
        dotAttrs['stroke-width'] = 2.2;
      }
      g.appendChild(svgEl('circle', dotAttrs));

      if (node.item.statusKind === 'do-not-use') {
        g.appendChild(svgEl('circle', {
          cx: node.x,
          cy: node.y,
          r: 2.6,
          fill: '#991b1b',
          'pointer-events': 'none',
        }));
      }

      g.appendChild(svgEl('text', {
        class: 'radar-node-label',
        x: node.lx,
        y: node.ly,
        'text-anchor': node.anchor,
      }, node.displayName));

      const select = (event) => {
        if (event.type === 'click' && performance.now() < suppressClickUntil) return;
        event.stopPropagation();
        nodeGroups.forEach((el) => el.classList.remove('is-selected'));
        g.classList.add('is-selected');
        onLockProduct(node.item);
      };

      g.addEventListener('click', select);
      g.addEventListener('mouseenter', () => {
        if (activePointers.size > 0 || performance.now() < suppressClickUntil) return;
        onHoverProduct(node.item);
      });
      g.addEventListener('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          select(event);
        }
      });

      nodeGroups.push(g);
      svg.appendChild(g);
    });

    return svg;
  }

  const datasets = parseTableDatasets();
  if (!datasets.length) return;

  // Build reusable modal dialog
  const modal = document.createElement('div');
  modal.className = 'radar-map-modal';
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');
  modal.setAttribute('aria-labelledby', 'radar-map-title');
  modal.hidden = true;
  modal.innerHTML = `
    <div class="radar-map-bar">
      <div class="radar-map-heading-group">
        <p id="radar-map-title" class="radar-map-title"></p>
        <select class="radar-map-switcher" aria-label="Switch Tech Radar table"></select>
      </div>
      <div class="radar-map-controls">
        <button type="button" class="radar-map-btn" data-rm-action="zoom-out" aria-label="Zoom out">−</button>
        <span class="radar-map-zoom-readout" aria-live="polite">100%</span>
        <button type="button" class="radar-map-btn" data-rm-action="zoom-in" aria-label="Zoom in">+</button>
        <button type="button" class="radar-map-btn" data-rm-action="reset" aria-label="Reset zoom and position">Reset</button>
        <button type="button" class="radar-map-btn radar-map-btn-close" data-rm-action="close" aria-label="Close visual map">Close ✕</button>
      </div>
    </div>
    <div class="radar-map-stage">
      <div class="radar-map-canvas"></div>
    </div>
    <div class="radar-map-footer">
      <div class="radar-map-inspector">
        <div class="radar-map-inspector-main">Hover or click any product dot to inspect details.</div>
      </div>
      <div class="radar-map-meta-row">
        <div class="radar-map-legend">
          <span class="radar-legend-item"><span class="radar-legend-swatch" aria-hidden="true"></span>Product</span>
          <span class="radar-legend-item"><span class="radar-legend-swatch radar-legend-swatch--conditions" aria-hidden="true"></span>Conditions apply</span>
          <span class="radar-legend-item"><span class="radar-legend-swatch radar-legend-swatch--hold" aria-hidden="true"></span>Hold</span>
          <span class="radar-legend-item"><span class="radar-legend-swatch radar-legend-swatch--dnu" aria-hidden="true"></span>Do not use</span>
        </div>
        <span class="radar-map-hint">Pinch or scroll to zoom · Drag to pan · Double-tap · + / − / 0 · Esc to close</span>
      </div>
    </div>
  `;
  document.body.appendChild(modal);

  const titleEl = modal.querySelector('#radar-map-title');
  const switcherEl = modal.querySelector('.radar-map-switcher');
  const stage = modal.querySelector('.radar-map-stage');
  const canvas = modal.querySelector('.radar-map-canvas');
  const readout = modal.querySelector('.radar-map-zoom-readout');
  const inspector = modal.querySelector('.radar-map-inspector');
  const closeBtn = modal.querySelector('[data-rm-action="close"]');

  datasets.forEach((ds) => {
    const opt = document.createElement('option');
    opt.value = ds.id;
    opt.textContent = `${ds.shortTitle} (${ds.products.length})`;
    switcherEl.appendChild(opt);
  });

  const MIN_SCALE = 0.5;
  const MAX_SCALE = 4;
  const DRAG_SLOP_PX = 6;
  const DOUBLE_TAP_WINDOW_MS = 300;
  const DOUBLE_TAP_MAX_DIST = 28;

  let currentDataset = null;
  let activeSvg = null;
  let selectedProduct = null;
  let baseWidth = VIEW_W;
  let baseHeight = VIEW_H;
  let scale = 1;
  let panX = 0;
  let panY = 0;
  let rafId = 0;
  let cachedStageRect = null;
  let lastStageWidth = 0;
  let lastTrigger = null;

  const activePointers = new Map();
  let downTargetNode = null;
  let downX = 0;
  let downY = 0;
  let movedBeyondSlop = false;
  let wasMultiTouch = false;
  let panStartX = 0;
  let panStartY = 0;
  let pinchPrevDist = 0;
  let pinchPrevOx = 0;
  let pinchPrevOy = 0;
  let suppressClickUntil = 0;
  let lastTap = { t: 0, x: 0, y: 0 };

  function clampScale(s) {
    return Math.min(MAX_SCALE, Math.max(MIN_SCALE, s));
  }

  function getStageRect(useCache = false) {
    if (useCache && cachedStageRect) return cachedStageRect;
    cachedStageRect = stage.getBoundingClientRect();
    return cachedStageRect;
  }

  function clampPan(rect) {
    const r = rect || getStageRect(true);
    const maxPanX = Math.max(0, (baseWidth * scale) / 2 + r.width / 2 - 48);
    const maxPanY = Math.max(0, (baseHeight * scale) / 2 + r.height / 2 - 48);
    panX = Math.max(-maxPanX, Math.min(maxPanX, panX));
    panY = Math.max(-maxPanY, Math.min(maxPanY, panY));
  }

  function clearSelection() {
    selectedProduct = null;
    if (activeSvg) {
      activeSvg.querySelectorAll('.radar-wave-node.is-selected').forEach((el) => {
        el.classList.remove('is-selected');
      });
    }
    renderInspector(null);
  }

  function getFocusableInModal() {
    const selector = 'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])';
    return [...modal.querySelectorAll(selector)].filter((el) => {
      if (el.disabled || el.hidden || el.getAttribute('aria-hidden') === 'true') return false;
      const style = window.getComputedStyle(el);
      return style.display !== 'none' && style.visibility !== 'hidden';
    });
  }

  function applyTransform() {
    canvas.style.transform = `translate3d(${panX.toFixed(2)}px, ${panY.toFixed(2)}px, 0) scale(${scale.toFixed(4)})`;
    readout.textContent = `${Math.round(scale * 100)}%`;
  }

  function flushTransform() {
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = 0;
    }
    applyTransform();
  }

  function scheduleTransform() {
    if (rafId) return;
    rafId = requestAnimationFrame(() => {
      rafId = 0;
      applyTransform();
    });
  }

  function clearPointers() {
    for (const id of activePointers.keys()) {
      try {
        if (stage.hasPointerCapture(id)) {
          stage.releasePointerCapture(id);
        }
      } catch {
        // Ignore if pointer is no longer active
      }
    }
    activePointers.clear();
    downTargetNode = null;
    movedBeyondSlop = false;
    wasMultiTouch = false;
    pinchPrevDist = 0;
    stage.classList.remove('is-dragging', 'is-gesturing');
  }

  function captureActivePointers() {
    for (const id of activePointers.keys()) {
      try {
        if (!stage.hasPointerCapture(id)) {
          stage.setPointerCapture(id);
        }
      } catch {
        // Ignore synthetic or non-capturable pointers
      }
    }
  }

  function seedPinch(rect) {
    const pts = [...activePointers.values()];
    if (pts.length < 2) return;
    const p1 = pts[0];
    const p2 = pts[1];
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const mx = (p1.x + p2.x) / 2;
    const my = (p1.y + p2.y) / 2;
    pinchPrevDist = Math.hypot(p2.x - p1.x, p2.y - p1.y);
    pinchPrevOx = mx - cx;
    pinchPrevOy = my - cy;
  }

  function resetView() {
    clearPointers();
    cachedStageRect = null;
    const stageRect = getStageRect(false);
    lastStageWidth = stage.clientWidth;
    const pad = stageRect.width < 520 ? 16 : 48;
    const fitW = Math.max(240, stageRect.width - pad);
    const fitH = Math.max(200, stageRect.height - pad);
    const ratio = Math.min(fitW / VIEW_W, fitH / VIEW_H, 1.15);
    baseWidth = Math.round(VIEW_W * Math.max(0.28, ratio));
    baseHeight = Math.round(baseWidth * (VIEW_H / VIEW_W));
    if (activeSvg) {
      activeSvg.style.width = `${baseWidth}px`;
    }
    scale = 1;
    panX = 0;
    panY = 0;
    flushTransform();
  }

  function zoomAt(nextScale, clientX, clientY) {
    const clamped = clampScale(nextScale);
    const rect = getStageRect(false);
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const ox = (clientX ?? cx) - cx;
    const oy = (clientY ?? cy) - cy;
    const ratio = clamped / scale;
    panX = ox - (ox - panX) * ratio;
    panY = oy - (oy - panY) * ratio;
    scale = clamped;
    clampPan(rect);
    flushTransform();
  }

  function renderInspector(product) {
    if (!product) {
      inspector.innerHTML =
        '<div class="radar-map-inspector-main">Hover or click any product dot to inspect details.</div>';
      return;
    }
    inspector.innerHTML = '';
    const main = document.createElement('div');
    main.className = 'radar-map-inspector-main';

    const strong = document.createElement('strong');
    strong.textContent = product.name;
    main.appendChild(strong);

    product.badges.forEach((badge) => {
      const span = document.createElement('span');
      const lower = badge.toLowerCase();
      if (lower.includes('do not use')) span.className = 'status status-do-not-use';
      else if (lower.includes('emerging')) span.className = 'status status-planned';
      else if (lower.includes('available')) span.className = 'status';
      else span.className = 'badge';
      span.textContent = badge;
      main.appendChild(span);
    });

    if (product.summary) {
      const summary = document.createElement('span');
      summary.className = 'radar-map-inspector-summary';
      summary.textContent = product.summary.length > 140
        ? `${product.summary.slice(0, 138)}…`
        : product.summary;
      main.appendChild(summary);
    }

    const jumpBtn = document.createElement('button');
    jumpBtn.type = 'button';
    jumpBtn.className = 'radar-map-jump-btn';
    jumpBtn.textContent = 'Jump to row →';
    jumpBtn.addEventListener('click', () => {
      closeModal();
      const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      product.rowEl.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'center' });
      product.rowEl.classList.remove('radar-row-highlight');
      void product.rowEl.offsetWidth;
      product.rowEl.classList.add('radar-row-highlight');
    });

    inspector.appendChild(main);
    inspector.appendChild(jumpBtn);
  }

  function loadDataset(dataset) {
    clearPointers();
    lastTap.t = 0;
    currentDataset = dataset;
    selectedProduct = null;
    titleEl.textContent = dataset.title;
    switcherEl.value = dataset.id;
    renderInspector(null);
    canvas.innerHTML = '';
    activeSvg = buildWaveSvg(dataset, {
      onHoverProduct: (item) => {
        if (!selectedProduct) renderInspector(item);
      },
      onLockProduct: (item) => {
        selectedProduct = item;
        renderInspector(item);
      },
    });
    canvas.appendChild(activeSvg);
    resetView();
  }

  function openModal(dataset, triggerEl) {
    lastTrigger = triggerEl || document.activeElement;
    modal.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    loadDataset(dataset);
    closeBtn.focus();
  }

  function closeModal() {
    if (modal.hidden) return;
    clearPointers();
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = 0;
    }
    lastTap.t = 0;
    modal.hidden = true;
    document.documentElement.style.overflow = '';
    if (lastTrigger && typeof lastTrigger.focus === 'function') {
      lastTrigger.focus();
    }
  }

  switcherEl.addEventListener('change', (event) => {
    const next = datasets.find((ds) => ds.id === event.target.value);
    if (next) loadDataset(next);
  });

  modal.addEventListener('click', (event) => {
    const btn = event.target.closest('[data-rm-action]');
    if (!btn) return;
    const action = btn.getAttribute('data-rm-action');
    if (action === 'zoom-in') {
      clearPointers();
      zoomAt(scale * 1.25);
    } else if (action === 'zoom-out') {
      clearPointers();
      zoomAt(scale / 1.25);
    } else if (action === 'reset') {
      clearSelection();
      resetView();
    } else if (action === 'close') {
      closeModal();
    }
  });

  stage.addEventListener('wheel', (event) => {
    event.preventDefault();
    const factor = event.deltaY < 0 ? 1.15 : 1 / 1.15;
    zoomAt(scale * factor, event.clientX, event.clientY);
  }, { passive: false });

  // Thin Safari / browser-gesture guard (does not mutate zoom/pan state)
  const preventBrowserGesture = (event) => {
    event.preventDefault();
  };
  stage.addEventListener('gesturestart', preventBrowserGesture, { passive: false });
  stage.addEventListener('gesturechange', preventBrowserGesture, { passive: false });
  stage.addEventListener('gestureend', preventBrowserGesture, { passive: false });
  stage.addEventListener('touchmove', (event) => {
    if (event.touches.length > 1 || activePointers.size > 0) {
      event.preventDefault();
    }
  }, { passive: false });

  stage.addEventListener('pointerdown', (event) => {
    if (event.pointerType === 'mouse' && event.button !== 0) return;

    activePointers.set(event.pointerId, {
      x: event.clientX,
      y: event.clientY,
      type: event.pointerType,
    });
    const rect = getStageRect(false);

    if (activePointers.size === 1) {
      downTargetNode = event.target.closest('.radar-wave-node');
      downX = event.clientX;
      downY = event.clientY;
      movedBeyondSlop = false;
      wasMultiTouch = false;
      panStartX = event.clientX - panX;
      panStartY = event.clientY - panY;
    } else if (activePointers.size === 2) {
      wasMultiTouch = true;
      movedBeyondSlop = true;
      suppressClickUntil = performance.now() + 250;
      stage.classList.add('is-dragging', 'is-gesturing');
      captureActivePointers();
      seedPinch(rect);
    } else {
      wasMultiTouch = true;
      suppressClickUntil = performance.now() + 250;
      captureActivePointers();
    }
  });

  stage.addEventListener('pointermove', (event) => {
    const entry = activePointers.get(event.pointerId);
    if (!entry) return;
    entry.x = event.clientX;
    entry.y = event.clientY;

    if (activePointers.size === 1) {
      if (!movedBeyondSlop) {
        if (Math.hypot(event.clientX - downX, event.clientY - downY) <= DRAG_SLOP_PX) {
          return;
        }
        movedBeyondSlop = true;
        suppressClickUntil = performance.now() + 250;
        stage.classList.add('is-dragging', 'is-gesturing');
        captureActivePointers();
      }
      panX = event.clientX - panStartX;
      panY = event.clientY - panStartY;
      clampPan(getStageRect(true));
      scheduleTransform();
      return;
    }

    if (activePointers.size >= 2) {
      const pts = [...activePointers.values()];
      const p1 = pts[0];
      const p2 = pts[1];
      const dist = Math.hypot(p2.x - p1.x, p2.y - p1.y);
      const rect = getStageRect(true);
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const mx = (p1.x + p2.x) / 2;
      const my = (p1.y + p2.y) / 2;
      const ox = mx - cx;
      const oy = my - cy;

      if (pinchPrevDist < 8 || dist < 8) {
        if (pinchPrevDist >= 8) {
          panX += ox - pinchPrevOx;
          panY += oy - pinchPrevOy;
          clampPan(rect);
          scheduleTransform();
        }
        pinchPrevDist = dist;
        pinchPrevOx = ox;
        pinchPrevOy = oy;
        return;
      }

      const rawRatio = dist / pinchPrevDist;
      const nextScale = clampScale(scale * rawRatio);
      const effectiveRatio = nextScale / scale;

      panX = ox - (pinchPrevOx - panX) * effectiveRatio;
      panY = oy - (pinchPrevOy - panY) * effectiveRatio;
      scale = nextScale;

      pinchPrevDist = dist;
      pinchPrevOx = ox;
      pinchPrevOy = oy;

      clampPan(rect);
      scheduleTransform();
    }
  });

  function endPointer(event) {
    if (!activePointers.has(event.pointerId)) return;
    const prevSize = activePointers.size;
    activePointers.delete(event.pointerId);
    try {
      if (stage.hasPointerCapture(event.pointerId)) {
        stage.releasePointerCapture(event.pointerId);
      }
    } catch {
      // Ignore if pointer is already released
    }

    if (activePointers.size === 0) {
      flushTransform();
      stage.classList.remove('is-dragging', 'is-gesturing');

      if (wasMultiTouch || movedBeyondSlop) {
        suppressClickUntil = performance.now() + 250;
      }

      if (
        event.type === 'pointerup' &&
        event.pointerType === 'touch' &&
        !wasMultiTouch &&
        !movedBeyondSlop &&
        !downTargetNode
      ) {
        const now = performance.now();
        const tapX = event.clientX;
        const tapY = event.clientY;
        if (
          lastTap.t > 0 &&
          now - lastTap.t <= DOUBLE_TAP_WINDOW_MS &&
          Math.hypot(tapX - lastTap.x, tapY - lastTap.y) <= DOUBLE_TAP_MAX_DIST
        ) {
          lastTap.t = 0;
          if (scale > 1.15) {
            resetView();
          } else {
            zoomAt(2, tapX, tapY);
          }
        } else {
          lastTap = { t: now, x: tapX, y: tapY };
        }
      } else if (wasMultiTouch || movedBeyondSlop) {
        lastTap.t = 0;
      }

      if (
        event.type === 'pointerup' &&
        !wasMultiTouch &&
        !movedBeyondSlop &&
        !downTargetNode &&
        selectedProduct
      ) {
        clearSelection();
      }

      downTargetNode = null;
      movedBeyondSlop = false;
      wasMultiTouch = false;
      pinchPrevDist = 0;
    } else if (activePointers.size === 1) {
      flushTransform();
      const remaining = activePointers.values().next().value;
      panStartX = remaining.x - panX;
      panStartY = remaining.y - panY;
      movedBeyondSlop = true;
      pinchPrevDist = 0;
      suppressClickUntil = performance.now() + 250;
    } else if (prevSize > 2 && activePointers.size >= 2) {
      flushTransform();
      seedPinch(getStageRect(true));
    }
  }

  stage.addEventListener('pointerup', endPointer);
  stage.addEventListener('pointercancel', endPointer);
  stage.addEventListener('lostpointercapture', endPointer);

  window.addEventListener('blur', clearPointers);

  window.addEventListener('keydown', (event) => {
    if (modal.hidden) return;
    if (event.key === 'Tab') {
      const focusables = getFocusableInModal();
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (event.shiftKey) {
        if (document.activeElement === first || !modal.contains(document.activeElement)) {
          event.preventDefault();
          last.focus();
        }
      } else if (document.activeElement === last || !modal.contains(document.activeElement)) {
        event.preventDefault();
        first.focus();
      }
      return;
    }
    if (event.key === 'Escape') {
      event.preventDefault();
      closeModal();
      return;
    }
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    if (event.key === '+' || event.key === '=') {
      event.preventDefault();
      clearPointers();
      zoomAt(scale * 1.25);
    } else if (event.key === '-' || event.key === '_') {
      event.preventDefault();
      clearPointers();
      zoomAt(scale / 1.25);
    } else if (event.key === '0') {
      if (event.target && event.target.tagName === 'SELECT') return;
      event.preventDefault();
      clearSelection();
      resetView();
    }
  });

  window.addEventListener('resize', () => {
    if (modal.hidden) return;
    cachedStageRect = null;
    if (activePointers.size > 0) return;
    if (Math.abs(stage.clientWidth - lastStageWidth) > 24) {
      resetView();
    }
  });

  // Inject one "Visual map" trigger bar directly above each Tech Radar table
  datasets.forEach((ds) => {
    const bar = document.createElement('div');
    bar.className = 'radar-map-trigger-bar';

    const availCount = ds.products.filter((p) => p.band === 'available').length;
    const emergingCount = ds.products.filter((p) => p.band === 'emerging').length;
    const outerCount = ds.products.filter((p) => p.band === 'outer').length;

    const meta = document.createElement('p');
    meta.className = 'radar-map-trigger-meta';
    const parts = [];
    if (availCount) parts.push(`${availCount} Available`);
    if (emergingCount) parts.push(`${emergingCount} Emerging`);
    if (outerCount) parts.push(`${outerCount} Hold / Do not use`);
    meta.textContent = `${ds.products.length} products · ${parts.join(' · ')}`;

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'radar-map-open-btn';
    btn.setAttribute('data-radar-map-id', ds.id);
    btn.setAttribute('aria-label', `Open visual status map for ${ds.title}`);
    btn.innerHTML =
      '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true">' +
      '<rect x="2.5" y="2.5" width="15" height="15" rx="2.5" stroke="currentColor" stroke-width="1.4"/>' +
      '<path d="M17.5 11.5A9 9 0 0 1 8.5 2.5M17.5 15.5A13 13 0 0 1 4.5 2.5" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>' +
      '<circle cx="13" cy="7" r="1.5" fill="currentColor"/>' +
      '<circle cx="9.5" cy="10.5" r="1.5" fill="currentColor"/>' +
      '</svg>' +
      '<span>Visual map</span>';

    btn.addEventListener('click', () => openModal(ds, btn));

    bar.appendChild(meta);
    bar.appendChild(btn);
    ds.wrapper.parentNode.insertBefore(bar, ds.wrapper);
  });
})();
