"""Issue 207: verify the physical SVG routes, not just edge metadata."""
import copy
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / 'site/dist/agentic-development.html'
EXPECTED = {
 'delivery': 'goal:develop develop:checks checks:correction correction:checks checks:product develop:evidence checks:evidence product:evidence evidence:triage triage:candidate candidate:evaluate evaluate:owner evaluate:rejected owner:approved owner:rejected approved:future future:evidence',
 'workflow': 'session:evidence evidence:triage triage:none triage:product triage:unknown triage:candidate candidate:eval eval:stop eval:review review:reject review:publish publish:monitor monitor:rollback rollback:investigate',
 'evaluation': 'baseline:candidate baseline:base_run candidate:cand_run cases:base_run cases:cand_run base_run:compare cand_run:compare oracle:compare compare:criteria criteria:stop criteria:owner',
}

class Figures(HTMLParser):
 def __init__(self):
  super().__init__(); self.figures={}; self.figure=None; self.node=None
 def handle_starttag(self, tag, attrs):
  a=dict(attrs)
  if tag=='figure' and a.get('id','').startswith('fig-learning-'):
   self.figure=a['id'].removeprefix('fig-learning-'); self.figures[self.figure]={'attrs':a,'nodes':{},'edges':{},'tags':set()}
  if self.figure is None: return
  f=self.figures[self.figure]; f['tags'].add((tag,a.get('class','')))
  if tag=='g' and 'data-node' in a: self.node=a['data-node']
  if tag=='rect' and self.node: f['nodes'][self.node]=tuple(float(a[k]) for k in ('x','y','width','height'))
  if tag=='marker': f.setdefault('markers',set()).add(a.get('id'))
  if tag=='svg': f['svg']=a
  if tag=='path' and 'data-edge' in a:
   f['edges'][a['data-edge']]=(a.get('d',''),a.get('marker-end',''))
 def handle_endtag(self, tag):
  if tag=='g': self.node=None
  if tag=='figure': self.figure=None

def parse(s):
 p=Figures(); p.feed(s); return p.figures

def errors(name, fig):
 result=[]; expected=set(EXPECTED[name].split())
 if set(fig['edges']) != expected: result.append('edge set')
 if fig['attrs'].get('data-diagram') != 'static': result.append('static')
 if ('details','figure-reading') not in fig['tags'] or ('details','diagram-detail') not in fig['tags']: result.append('alternatives')
 svg=fig.get('svg',{})
 if svg.get('role')!='img' or not svg.get('aria-labelledby') or not svg.get('aria-describedby'): result.append('svg accessibility')
 if ('title','') not in fig['tags'] or ('desc','') not in fig['tags']: result.append('svg description')
 if 'issue207-arrow-'+name not in fig.get('markers',set()): result.append('inline marker')
 for edge,(path,marker) in fig['edges'].items():
  if edge not in expected: continue
  points=re.findall(r'[ML]\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)',path)
  if len(points)<2 or marker != 'url(#issue207-arrow-'+name+')' or 'issue207-arrow-'+name not in fig.get('markers',set()):
   result.append(edge+' path'); continue
  points=[tuple(map(float,p)) for p in points]
  def boundary(p, box):
   x,y,w,h=box; px,py=p
   return (x-1<=px<=x+w+1 and y-1<=py<=y+h+1 and min(abs(px-x),abs(px-x-w),abs(py-y),abs(py-y-h))<=1)
  a,b=edge.split(':')
  if a not in fig['nodes'] or b not in fig['nodes'] or not boundary(points[0],fig['nodes'][a]) or not boundary(points[-1],fig['nodes'][b]):
   result.append(edge+' endpoints'); continue
  x,y,w,h=fig['nodes'][b]; (px,py),(ex,ey)=points[-2:]
  inward = ((ex==x and px<x and py==ey) or (ex==x+w and px>x+w and py==ey) or (ey==y and py<y and px==ex) or (ey==y+h and py>y+h and px==ex))
  if not inward: result.append(edge+' direction')
  for p,q in zip(points,points[1:]):
   if p[0]!=q[0] and p[1]!=q[1]: result.append(edge+' non-orthogonal')
   for node,(nx,ny,nw,nh) in fig['nodes'].items():
    if node in (a,b): continue
    if ((p[0]==q[0] and nx<p[0]<nx+nw and max(min(p[1],q[1]),ny)<min(max(p[1],q[1]),ny+nh)) or
        (p[1]==q[1] and ny<p[1]<ny+nh and max(min(p[0],q[0]),nx)<min(max(p[0],q[0]),nx+nw))): result.append(edge+' crosses '+node)
 # Opposite-direction collinear segments obscure the direction of both edges.
 segments=[]
 for edge,(path,_) in fig['edges'].items():
  pts=[tuple(map(float,p)) for p in re.findall(r'[ML]\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)',path)]
  segments.extend((edge,p,q) for p,q in zip(pts,pts[1:]))
 for i,(a,p,q) in enumerate(segments):
  for b,r,s in segments[i+1:]:
   if a==b: continue
   for axis in (0,1):
    other=1-axis
    if (p[other]==q[other]==r[other]==s[other] and
        (q[axis]-p[axis])*(s[axis]-r[axis])<0 and
        max(min(p[axis],q[axis]),min(r[axis],s[axis])) < min(max(p[axis],q[axis]),max(r[axis],s[axis]))):
     result.append(a+' opposes '+b)
 return result

class LearningFiguresTest(unittest.TestCase):
 def test_figures_and_routes_on_page(self):
  figures=parse(PAGE.read_text())
  self.assertEqual(set(EXPECTED), set(figures))
  for name in EXPECTED:
   with self.subTest(name=name): self.assertEqual([],errors(name,figures[name]))
 def test_evaluation_inputs_have_distinct_entry_points(self):
  f=parse(PAGE.read_text())['evaluation']
  for case,version in [('cases:base_run','baseline:base_run'),('cases:cand_run','candidate:cand_run')]:
   def end(edge):
    return re.findall(r'[ML]\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)',f['edges'][edge][0])[-1]
   self.assertNotEqual(end(case),end(version),case)
 def test_nonexistent_marker_mutation_is_rejected(self):
  f=copy.deepcopy(parse(PAGE.read_text())['delivery'])
  path,_=f['edges']['goal:develop']
  f['edges']['goal:develop']=(path,'url(#issue207-arrow-nonexistent)')
  self.assertTrue(errors('delivery',f))
 def test_opposing_segment_mutation_is_rejected(self):
  f=copy.deepcopy(parse(PAGE.read_text())['delivery'])
  path,marker=f['edges']['develop:evidence']
  f['edges']['develop:evidence']=('M255 45 L235 45 L235 190 L190 190 L190 210',marker)
  self.assertTrue(any('opposes' in e for e in errors('delivery',f)))
 def test_mutated_geometry_and_missing_routes_are_rejected(self):
  figures=parse(PAGE.read_text())
  if set(figures)!=set(EXPECTED): self.skipTest('figures not yet integrated')
  for name,edge,mutation in [('evaluation','cases:cand_run','remove'),('delivery','goal:develop','reverse'),('workflow','review:publish','move'),('workflow','eval:review','bypass')]:
   f=copy.deepcopy(figures[name]); path,marker=f['edges'][edge]
   if mutation=='remove': del f['edges'][edge]
   elif mutation=='reverse':
    p=re.findall(r'[ML]\s*[-\d.]+\s+[-\d.]+',path); f['edges'][edge]=('M'+p[-1][1:]+' L'+p[0][1:],marker)
   elif mutation=='move': f['edges'][edge]=(path+' L5 5',marker)
   else: f['edges'][edge]=(path.replace('360 590','360 685'),marker)
   self.assertTrue(errors(name,f),mutation)


def wait_for_scroll_settle(page, scroll, before=None):
 # Focus can start a long, smooth document scroll. Keyboard scrolling can also
 # animate. Sample actual positions, not a fixed delay or a synthetic scroll.
 import time
 deadline=time.monotonic()+10; previous=None; stable_since=None
 while time.monotonic()<deadline:
  state=scroll.evaluate('''e => {
   const r=e.getBoundingClientRect();
   return {focused:document.activeElement===e, visible:r.bottom>0 && r.top<innerHeight,
           x:e.scrollLeft, y:window.scrollY, top:r.top, bottom:r.bottom};
  }''')
  now=time.monotonic()
  ready=state['focused'] and state['visible'] and (before is None or state['x']>before)
  position=(state['x'],state['y'],state['top'],state['bottom'])
  if ready and position==previous:
   if stable_since is None: stable_since=now
   if now-stable_since>=0.15: return state
  else: stable_since=None
  previous=position
  page.wait_for_timeout(50)
 raise AssertionError(f'scroll did not settle (before={before}, last={state})')

class BrowserFiguresTest(unittest.TestCase):
 def test_integrated_page_breakpoints(self):
  # Optional browser dependencies: install Playwright + Chromium in browser CI.
  try:
   from playwright.sync_api import sync_playwright
  except ImportError:
   self.skipTest('Playwright not installed')
  import os
  from glob import glob
  browser_path = os.environ.get('CHROMIUM_PATH')
  if not browser_path:
   candidates=glob(str(Path.home()/'.cache/ms-playwright/chromium-*/chrome-linux*/chrome'))
   browser_path=sorted(candidates)[-1] if candidates else None
  with sync_playwright() as pw:
   try: browser=pw.chromium.launch(headless=True, executable_path=browser_path, args=['--no-sandbox'])
   except Exception as exc: self.skipTest('Chromium unavailable: '+str(exc)[:150])
   try:
    for enabled in (False, True):
     for width in (320,375,768,1440):
      context=browser.new_context(viewport={'width':width,'height':900},java_script_enabled=enabled)
      page=context.new_page(); page.goto(PAGE.as_uri(),wait_until='load')
      page.evaluate('document.fonts.ready')
      for fallback in (False,True):
       if fallback: page.evaluate('''() => {let s=document.createElement('style'); s.textContent='figure[id^="fig-learning-"] svg text { font-family: Arial, sans-serif !important; }'; document.head.appendChild(s)}''')
       problems=page.evaluate(r"""() => {
        let errors=[], figures=document.querySelectorAll('figure[id^="fig-learning-"]');
        if(figures.length!==3) errors.push('figure count');
        if(document.documentElement.scrollWidth>innerWidth+1) errors.push('page horizontal clipping');
        for(const f of figures){
         const svg=f.querySelector('svg'), scroll=f.querySelector('.figure-scroll');
         const vb=svg.viewBox.baseVal, scale=svg.getBoundingClientRect().width/vb.width;
         if(scroll.scrollWidth+1<svg.getBoundingClientRect().width) errors.push(f.id+': clipped SVG');
         const labels=[];
         for(const g of f.querySelectorAll('[data-node]')){
          let r=g.querySelector('rect').getBBox();
          for(const t of g.querySelectorAll('text')){
           let b=t.getBBox(); labels.push([g.dataset.node,t.textContent,b]);
           if(b.x<r.x || b.x+b.width>r.x+r.width || b.y<r.y || b.y+b.height>r.y+r.height) errors.push(f.id+': text outside '+g.dataset.node+' '+t.textContent);
           if(b.x<vb.x || b.y<vb.y || b.x+b.width>vb.x+vb.width || b.y+b.height>vb.y+vb.height) errors.push(f.id+': text outside viewBox');
           if(parseFloat(getComputedStyle(t).fontSize)*scale < 11.5) errors.push(f.id+': text too small '+t.textContent);
          }
         }
         for(const path of f.querySelectorAll('path[data-edge]')){
          let len=path.getTotalLength();
          // Sample the painted stroke; the final 10 SVG units include the arrowhead.
          for(let d=0;d<=len;d+=2){
           let pt=path.getPointAtLength(Math.min(d,len)); let pad=d>=len-10?5:1;
           for(const [node,text,b] of labels){
            if(pt.x>=b.x-pad && pt.x<=b.x+b.width+pad && pt.y>=b.y-pad && pt.y<=b.y+b.height+pad){errors.push(f.id+': '+path.dataset.edge+' hits '+node+' '+text);break;}
           }
          }
         }
        } return [...new Set(errors)];
       }""")
       self.assertEqual([],problems, f'width={width} JS={enabled} fallback={fallback}')
      for figure in page.locator('figure[id^="fig-learning-"]').all():
       scroll=figure.locator('.figure-scroll'); scroll.focus()
       if scroll.evaluate('(e) => e.scrollWidth > e.clientWidth+1'):
        before=wait_for_scroll_settle(page,scroll)['x']
        page.keyboard.press('ArrowRight')
        after=wait_for_scroll_settle(page,scroll,before)['x']
        self.assertGreater(after,before, f'keyboard scroll width={width} JS={enabled}')
       out=os.environ.get('ISSUE207_SCREENSHOTS')
       if out and not enabled:
        figure.screenshot(path=str(Path(out)/(figure.get_attribute('id')+f'-{width}.png')))
      context.close()
   finally: browser.close()
