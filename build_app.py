import json

data = json.load(open('data.json'))
teams, seasons = data['teams'], data['dal_seasons']

NAMES = {'ARI':'Arizona Cardinals','ATL':'Atlanta Falcons','BAL':'Baltimore Ravens','BUF':'Buffalo Bills',
'CAR':'Carolina Panthers','CHI':'Chicago Bears','CIN':'Cincinnati Bengals','CLE':'Cleveland Browns',
'DAL':'Dallas Cowboys','DEN':'Denver Broncos','DET':'Detroit Lions','GB':'Green Bay Packers',
'HOU':'Houston Texans','IND':'Indianapolis Colts','JAX':'Jacksonville Jaguars','KC':'Kansas City Chiefs',
'LA':'Los Angeles Rams','LAC':'Los Angeles Chargers','LV':'Las Vegas Raiders','MIA':'Miami Dolphins',
'MIN':'Minnesota Vikings','NE':'New England Patriots','NO':'New Orleans Saints','NYG':'New York Giants',
'NYJ':'New York Jets','PHI':'Philadelphia Eagles','PIT':'Pittsburgh Steelers','SEA':'Seattle Seahawks',
'SF':'San Francisco 49ers','TB':'Tampa Bay Buccaneers','TEN':'Tennessee Titans','WAS':'Washington Commanders'}

payload = json.dumps({'teams': teams, 'seasons': seasons, 'names': NAMES})

html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Hope Tax — Quantifying Dallas Cowboys Fan Misery Since 2000</title>
<style>
:root{--navy:#0a1628;--panel:#101f38;--silver:#c7d2e0;--dim:#8fa3bd;--accent:#ffb454;--red:#ff6b6b;--line:#22365a}
*{box-sizing:border-box;margin:0}
body{background:var(--navy);color:var(--silver);font-family:Georgia,'Times New Roman',serif;line-height:1.55}
.wrap{max-width:980px;margin:0 auto;padding:28px 20px 60px}
.kicker{font-family:Helvetica,Arial,sans-serif;letter-spacing:.25em;font-size:12px;color:var(--accent);text-transform:uppercase}
h1{font-size:clamp(34px,6vw,58px);line-height:1.05;color:#fff;margin:10px 0 14px}
h2{font-size:26px;color:#fff;margin:44px 0 10px}
p{margin:10px 0;font-size:17px}
.big{font-size:clamp(44px,9vw,84px);color:var(--accent);font-weight:bold;line-height:1;font-variant-numeric:tabular-nums}
.sub{color:var(--dim);font-family:Helvetica,Arial,sans-serif;font-size:14px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:26px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.card .n{font-size:40px;color:#fff;font-weight:bold;line-height:1.1}
.card .l{font-family:Helvetica,Arial,sans-serif;font-size:13px;color:var(--dim)}
.card.hl{border-color:var(--accent)}
table{width:100%;border-collapse:collapse;font-family:Helvetica,Arial,sans-serif;font-size:14px;margin:14px 0}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:right}
th:first-child,td:first-child{text-align:left}
tr.dal td{color:var(--accent);font-weight:bold;background:rgba(255,180,84,.07)}
.bar{height:10px;background:#1b2c4c;border-radius:5px;overflow:hidden;min-width:90px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#5b84c4,var(--accent))}
tr.dal .bar i{background:linear-gradient(90deg,var(--red),var(--accent))}
.sliders{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:16px 0}
.sliders label{font-family:Helvetica,Arial,sans-serif;font-size:13px;color:var(--dim);display:block}
input[type=range]{width:100%;accent-color:var(--accent)}
canvas{width:100%;height:auto;background:var(--panel);border:1px solid var(--line);border-radius:14px}
.note{font-size:14px;color:var(--dim)}
a{color:#9fc2ff}
.verdict{background:var(--panel);border-left:5px solid var(--accent);border-radius:0 14px 14px 0;padding:18px 22px;margin:26px 0;font-size:19px}
</style></head><body><div class="wrap">
<div class="kicker">Fan misery, measured &middot; 2000&ndash;2025 &middot; 7,017 real NFL games</div>
<h1>The Hope Tax</h1>
<p>Bad teams don't break your heart. They never raise it. Real misery needs <em>hope</em> &mdash; wins, primetime slots, 12&ndash;5 seasons &mdash; taxed, year after year, by January. So we measured the tax: <strong>how many regular-season wins did each fanbase pay for every single playoff win?</strong></p>

<div class="cards">
<div class="card hl"><div class="n">224</div><div class="l">Cowboys regular-season wins since 2000 &mdash; 11th most in the NFL</div></div>
<div class="card hl"><div class="n">0</div><div class="l">conference championship appearances in those 26 seasons</div></div>
<div class="card hl"><div class="n">56.0</div><div class="l">regular-season wins paid per playoff win (224 &divide; 4) &mdash; the Hope Tax</div></div>
<div class="card hl"><div class="n">9</div><div class="l">seasons of 10+ wins that never reached a conference final</div></div>
</div>

<p>Only four franchises have failed to reach a conference championship game since 2000: Cleveland, Miami, Houston &mdash; and Dallas. The other three were mostly bad. Dallas won <strong>224 games</strong> in that span, more than any of them, more than 21 of the 32 teams in football. The Cowboys are, by the numbers, <strong>the winningest team that never arrives</strong>.</p>

<h2>Seconds since the last parade</h2>
<div class="big" id="counter">&mdash;</div>
<p class="sub">seconds since Dallas last won a Super Bowl (January 28, 1996) &mdash; and counting, live. A child born that night is now old enough to have a child who has also never seen it.</p>

<h2>The Hope Tax leaderboard</h2>
<p>Regular-season wins per playoff win, 2000&ndash;2025. Miami and Cleveland fans pay more per January win &mdash; but they were rarely sold a contender. Dallas paid contender prices: 10 playoff trips, 6 one-and-done exits, 56 primetime losses (2nd most in the league), 12 Thanksgiving losses in front of the whole country.</p>
<table id="tax"></table>

<h2>Build your own misery index</h2>
<p>Disagree with our weights? Drag them. The index normalizes each ingredient across all 32 teams (0&ndash;100) and re-ranks every fanbase live.</p>
<div class="sliders" id="sliders"></div>
<table id="index"></table>
<p class="note" id="verdict-line"></p>

<h2>26 seasons of almost</h2>
<p>Each bar is a Cowboys season: regular-season wins, with playoff seasons marked. The pattern is the pain &mdash; 13&ndash;3, 12&ndash;4, 12&ndash;5, 12&ndash;5, 12&ndash;5&hellip; and never once past the divisional round.</p>
<canvas id="seasons" width="940" height="340"></canvas>

<div class="verdict">Verdict: Cowboys misery is not losing. It is <strong>winning just enough, on national television, forever</strong> &mdash; 224 wins of hope, taxed at 56 wins per January victory, with the conference-final drought now at 30 seasons and counting.</div>

<h2>Method &amp; sources</h2>
<p class="note">Every figure is computed from the nflverse games dataset (7,017 games, seasons 2000&ndash;2025; relocated franchises merged: Rams, Chargers, Raiders). Primetime = kickoff at/after 19:00 as listed. Thanksgiving = Thursday games in late November. Upset loss = lost as a favorite of 7+ points (closing spread). False-hope season = 10+ regular-season wins without reaching the conference final. Pre-2000 last-appearance years (Dallas 1995, Miami 1992, Cleveland 1989) are public record. Data: <a href="https://github.com/nflverse/nfldata">nflverse/nfldata</a> (games.csv). Recompute script and dataset ship with the source repository. Pain is subjective; the arithmetic is not.</p>
</div>
<script>
const D = __PAYLOAD__;
const T = D.teams, NAMES = D.names;
const fmt = n => n.toLocaleString('en-US');
function tick(){
  const s = Math.floor((Date.now() - Date.UTC(1996,0,29,3,0,0)) / 1000);
  document.getElementById('counter').textContent = fmt(s);
}
tick(); setInterval(tick, 1000);

const rows = Object.keys(T).map(k => [k, T[k]]).sort((a,b)=>b[1].hope_tax-a[1].hope_tax).slice(0,10);
document.getElementById('tax').innerHTML =
 '<tr><th>Fanbase</th><th>Reg. wins</th><th>Playoff wins</th><th>Hope Tax</th><th></th></tr>' +
 rows.map(([k,v])=>`<tr class="${k==='DAL'?'dal':''}"><td>${NAMES[k]}</td><td>${v.reg_wins}</td><td>${v.playoff_wins}</td><td>${v.hope_tax.toFixed(1)}</td><td><div class="bar"><i style="width:${v.hope_tax/rows[0][1].hope_tax*100}%"></i></div></td></tr>`).join('');

const ING = [
 ['drought_conf','Conference-final drought (seasons)',3],
 ['false_hope','False-hope seasons (10+ wins, no final)',2],
 ['one_and_done','One-and-done playoff exits',2],
 ['primetime_losses','Primetime losses',1],
 ['thanksgiving_losses','Thanksgiving losses',1],
 ['upset_losses','Upset losses (favored by 7+)',1],
 ['hope_tax','Hope Tax (wins per playoff win)',2],
];
const maxes = {}; ING.forEach(([k])=>maxes[k]=Math.max(...Object.values(T).map(v=>v[k])));
const sl = document.getElementById('sliders');
ING.forEach(([k,label,w],i)=>{
  sl.innerHTML += `<div><label>${label}: <span id="wv${i}">${w}</span></label><input type="range" min="0" max="5" step="0.5" value="${w}" id="w${i}"></div>`;
});
function renderIndex(){
  const w = ING.map((_,i)=>parseFloat(document.getElementById('w'+i).value));
  ING.forEach((_,i)=>document.getElementById('wv'+i).textContent=w[i]);
  const tot = w.reduce((a,b)=>a+b,0) || 1;
  const scored = Object.keys(T).map(k=>{
    let s=0; ING.forEach(([key],i)=>{ s += w[i]*(T[k][key]/maxes[key]); });
    return [k, s/tot*100];
  }).sort((a,b)=>b[1]-a[1]);
  const rank = scored.findIndex(([k])=>k==='DAL')+1;
  document.getElementById('index').innerHTML =
   '<tr><th>#</th><th>Fanbase</th><th>Misery Index</th><th></th></tr>' +
   scored.slice(0,10).map(([k,s],i)=>`<tr class="${k==='DAL'?'dal':''}"><td>${i+1}</td><td>${NAMES[k]}</td><td>${s.toFixed(1)}</td><td><div class="bar"><i style="width:${s}%"></i></div></td></tr>`).join('');
  document.getElementById('verdict-line').textContent =
   `With these weights, Dallas ranks #${rank} of 32 in fan misery. Slide the drought and false-hope weights up — the things Cowboys fans actually feel — and watch America's Team climb.`;
}
ING.forEach((_,i)=>document.getElementById('w'+i).addEventListener('input', renderIndex));
renderIndex();

const c = document.getElementById('seasons'), ctx = c.getContext('2d');
const yrs = Object.keys(D.seasons).sort();
const bw = c.width / yrs.length;
ctx.font = '11px Helvetica, Arial, sans-serif';
yrs.forEach((y,i)=>{
  const s = D.seasons[y], h = s.w/14*(c.height-70);
  ctx.fillStyle = s.playoffs ? '#ffb454' : '#3d5a8a';
  ctx.fillRect(i*bw+4, c.height-40-h, bw-8, h);
  if (s.pw>0){ ctx.fillStyle='#ff6b6b'; ctx.beginPath(); ctx.arc(i*bw+bw/2, c.height-52-h, 5, 0, 7); ctx.fill(); }
  ctx.fillStyle = '#8fa3bd';
  if (i%2===0) ctx.fillText(y.slice(2), i*bw+4, c.height-22);
  ctx.fillStyle = '#fff';
  ctx.fillText(s.w, i*bw+bw/2-4, c.height-46-h);
});
ctx.fillStyle='#8fa3bd';
ctx.fillText('orange = playoff season   red dot = playoff win (only 4 in 26 years)', 8, 20);
</script></body></html>
"""

open('index.html', 'w').write(html.replace('__PAYLOAD__', payload))
print('index.html bytes', len(html))
