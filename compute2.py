import csv, json, collections

MERGE = {'STL': 'LA', 'SD': 'LAC', 'OAK': 'LV'}
def T(t): return MERGE.get(t, t)

rows = list(csv.DictReader(open('games.csv')))
rows = [r for r in rows if 2000 <= int(r['season']) <= 2025 and r['home_score'] != '']
teams = sorted({T(r['home_team']) for r in rows} | {T(r['away_team']) for r in rows})
assert len(teams) == 32, teams

def winner(r):
    hs, as_ = int(r['home_score']), int(r['away_score'])
    return T(r['home_team']) if hs > as_ else (T(r['away_team']) if as_ > hs else None)

M = {t: collections.Counter() for t in teams}
season_wins = collections.Counter(); season_losses = collections.Counter()
playoff_teams = collections.defaultdict(set); playoff_wins = collections.Counter()
conf_final = collections.defaultdict(set); sb_win = {}; last_conf = {}; last_sb = {}
dal_seasons = {}

for r in rows:
    s = int(r['season']); h, a = T(r['home_team']), T(r['away_team'])
    hs, as_ = int(r['home_score']), int(r['away_score'])
    w = winner(r); l = a if w == h else (h if w == a else None)
    margin = abs(hs - as_); gt = r['game_type']
    if gt == 'REG':
        if w: season_wins[(w, s)] += 1
        if l: season_losses[(l, s)] += 1
    if gt in ('WC', 'DIV', 'CON', 'SB'):
        playoff_teams[s].update([h, a])
        if w: playoff_wins[(w, s)] += 1
    if gt == 'CON':
        conf_final[s].update([h, a]); last_conf[h] = s; last_conf[a] = s
    if gt == 'SB' and w:
        sb_win[s] = w; last_sb[w] = s
    if l:
        M[l]['losses'] += 1
        if margin <= 3: M[l]['close_losses'] += 1
        if margin >= 21: M[l]['blowout_losses'] += 1
        if r['overtime'] == '1': M[l]['ot_losses'] += 1
        if r['gametime'] and r['gametime'] >= '19:00': M[l]['primetime_losses'] += 1
        gd = r['gameday']
        if r['weekday'] == 'Thursday' and gd[5:7] == '11' and int(gd[8:10]) >= 22:
            M[l]['thanksgiving_losses'] += 1
        if gt == 'REG' and gd[5:7] in ('12', '01'): M[l]['december_losses'] += 1
        if r['spread_line']:
            sp = float(r['spread_line'])
            if (sp if l == h else -sp) >= 7: M[l]['upset_losses'] += 1
        if gt in ('WC', 'DIV', 'CON', 'SB'): M[l]['playoff_losses'] += 1
    if w:
        M[w]['wins'] += 1
        if gt in ('WC', 'DIV', 'CON', 'SB'): M[w]['playoff_wins'] += 1

# known pre-2000 last conference-final / SB-win seasons (public record)
PRE_CONF = {'DAL': 1995, 'MIA': 1992, 'WAS': 1991, 'CLE': 1989, 'HOU': None}
PRE_SB = {'DAL': 1995, 'MIA': 1973, 'WAS': 1991, 'CLE': None, 'HOU': None,
          'DET': None, 'MIN': None, 'BUF': None, 'CIN': None, 'ATL': None,
          'CAR': None, 'JAX': None, 'TEN': None, 'ARI': None, 'LAC': None, 'LV': 1983, 'CHI': 1985, 'NYJ': 1968}

out = {}
for t in teams:
    apps = sum(1 for s in range(2000, 2026) if t in playoff_teams[s])
    one_done = sum(1 for s in range(2000, 2026) if t in playoff_teams[s] and playoff_wins[(t, s)] == 0)
    false_hope = sum(1 for s in range(2000, 2026) if season_wins[(t, s)] >= 10 and t not in conf_final[s])
    reg_wins = sum(season_wins[(t, s)] for s in range(2000, 2026))
    lc = last_conf.get(t, PRE_CONF.get(t))
    ls = last_sb.get(t, PRE_SB.get(t))
    d = dict(M[t])
    d.update(playoff_apps=apps, one_and_done=one_done, false_hope=false_hope,
             reg_wins=reg_wins, sb_wins=sum(1 for s in sb_win if sb_win[s] == t),
             last_conf=lc, last_sb=ls,
             drought_conf=(2025 - lc) if lc else 26,
             hope_tax=round(reg_wins / max(1, M[t]['playoff_wins']), 1))
    out[t] = d

for s in range(2000, 2026):
    dal_seasons[s] = dict(w=season_wins[('DAL', s)], l=season_losses[('DAL', s)],
                          playoffs='DAL' in playoff_teams[s],
                          pw=playoff_wins[('DAL', s)])

ranked = sorted(teams, key=lambda t: -out[t]['hope_tax'])
print('Hope tax (reg wins per playoff win):')
for t in ranked[:10]: print(' ', t, out[t]['hope_tax'], out[t]['reg_wins'], out[t]['playoff_wins'])
print('DAL rank', ranked.index('DAL') + 1)
ranked2 = sorted(teams, key=lambda t: -out[t]['drought_conf'])
print('Conf drought:', [(t, out[t]['drought_conf'], out[t]['last_conf']) for t in ranked2[:8]])
print('DAL', out['DAL'])
json.dump({'teams': out, 'dal_seasons': dal_seasons}, open('data.json', 'w'), indent=1)
