import json, sys
V = sys.argv[1]                       # A1 or A2
T = json.load(open(f'vo/timing_{V}.json')); LEAD = 0.7
W = [[a + LEAD, b + LEAD, w, l] for (a, b, w, l) in T['words']]
S = {int(k): v[0] + LEAD for k, v in T['starts'].items()}
VO_END = T['vo_end'] + LEAD
ENDT = round(VO_END + 0.12, 3)
TOTAL = round(ENDT + 2.8, 2)

sh = []
def add(t0, t1, bg, els=None, **kw):
    sh.append(dict(t0=round(t0, 3), t1=round(t1, 3), bg=bg, els=els or [], **kw))

# every scene sits on a real photograph of a place the script names
add(0, S[1] - 0.05, 'solid', [['poster', -1, 'push']])
add(S[1] - 0.05, S[2] - 0.05, 'img:photos/capitol.jpg', [['q_afp', S[1] + 0.35, '']], win=True, z=1.05)
add(S[2] - 0.05, S[3] - 0.05, 'img:photos/havana_vedado.jpg', [['slot_took', S[2] + 0.45, '']], win=True, z=1.06)
add(S[3] - 0.05, S[4] - 0.05, 'img:photos/doj.jpg', [['slot_comm', S[3] + 0.30, '']], win=True, z=1.04, dy=-40)
add(S[4] - 0.05, S[5] - 0.05, 'img:photos/archives.jpg', [['c_funds', S[4], '']], win=True, z=1.08, dy=-30)
add(S[5] - 0.05, S[6] - 0.05, 'img:photos/capitol.jpg', [['c_negot', S[5], '']], win=True, z=1.14, dy=-60)
add(S[6] - 0.05, S[7] - 0.05, 'img:photos/archives.jpg', [['c_1972', S[6], '']], win=True, z=1.16, dy=40)
add(S[7] - 0.05, S[8] - 0.05, 'img:photos/doj.jpg', [['slot_second', S[7] + 0.2, '']], win=True, z=1.12, dy=30)
add(S[8] - 0.05, S[9] - 0.05, 'img:photos/archives.jpg', [['c_table', S[8], '']], win=True, z=1.04)
add(S[9] - 0.05, S[10] - 0.05, 'img:photos/archives.jpg', [['c_table', S[8], ''], ['st_notsettled', S[9] + 1.0, 'stamp']], z=1.04)
add(S[10] - 0.05, S[11] - 0.05, 'img:photos/havana_puerto.jpg', [['k_65', S[10] + 0.15, 'slam']], wipe=True, z=1.10)
add(S[11] - 0.05, S[12] - 0.05, 'img:photos/havana_rampa.jpg', [['slot_hb', S[11] + 0.30, '']], win=True, z=1.06)
add(S[12] - 0.05, ENDT, 'img:photos/scotus.jpg', [['rec_court', S[12] + 0.55, '']], win=True, z=1.08)
add(ENDT, TOTAL + 1, 'solid')

# kinetic captions
CH = []; cur = []
KEY = ['safe', 'passage', 'ledger', 'property', 'mills', 'telephone', 'factories', 'tobacco',
       'Congress', 'commission', 'losses', 'funds', 'precluded', 'appropriation', 'evidence',
       'negotiation', 'Government', 'compensable', 'denied', 'certified', 'awards', 'billion',
       'zero', 'settled', 'talks', 'settled', 'Helms-Burton', 'certified', 'court', 'heirs', 'Havana', 'nineteen',
       'thousand', 'hundred', 'payment', 'unsettled', 'paid', 'entries', 'list']
for i, x in enumerate(W):
    k = any(x[2].strip('.,:?—%“”"\'').lower().startswith(kw.lower()) for kw in KEY)
    cur.append([x[0], x[1], x[2], k])
    endp = x[2][-1] in '.,?:'
    ng = (W[i + 1][0] - x[1]) if i + 1 < len(W) else 9
    if len(cur) >= 4 or endp or ng > 0.3:
        CH.append(cur); cur = []
if cur: CH.append(cur)

SRC = [
 [0, S[1] - 0.05, 'Sources: Foreign Claims Settlement Commission, justice.gov · AFP, 17 Dec 2026 · Photo: Lula Oficial, Wikimedia Commons, CC BY-SA 4.0'],
 [S[1] - 0.05, S[2] - 0.05, 'Sources: The New York Times, 11 Dec 2026; AFP, 17 Dec 2026 · Photo: U.S. Capitol — Ron Cogswell, CC BY 2.0'],
 [S[2] - 0.05, S[3] - 0.05, 'Source: FCSC, Claims Against Cuba — losses on or after 1 Jan 1959 · Photo: Havana — Antonio Schubert, CC BY-SA 2.0'],
 [S[3] - 0.05, S[4] - 0.05, 'Source: Title V, International Claims Settlement Act of 1949, as amended · Photo: Gunnar Klack, CC BY-SA 4.0'],
 [S[4] - 0.05, S[5] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — First Program · Photo: U.S. National Archives — Gunnar Klack, CC BY-SA 4.0'],
 [S[5] - 0.05, S[6] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — First Program, opened 18 Dec 2026'],
 [S[6] - 0.05, S[7] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — programme completed 6 July 1972'],
 [S[7] - 0.05, S[8] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — Second Program, 2005–2006'],
 [S[8] - 0.05, S[10] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — Program Overview, opened 18 Dec 2026'],
 [S[10] - 0.05, S[11] - 0.05, 'Talks in Havana 8 Dec 2015, second round July 2016 — no settlement · Photo: Havana — Aniol, Wikimedia Commons, CC BY-SA 4.0'],
 [S[11] - 0.05, S[12] - 0.05, 'Source: 22 U.S.C. § 6082 (Helms-Burton, Title III) · Photo: Havana — Tacorontey, Wikimedia Commons, CC BY-SA 4.0'],
 [S[12] - 0.05, ENDT, 'Sources: U.S. Supreme Court No. 26-416, denied 7 Dec 2026; 11th Cir. No. 24-11487, 23 July 2026 · Photo: Beyond My Ken, CC BY-SA 4.0'],
 [ENDT, TOTAL + 1, 'Sources in the caption'],
]

json.dump(dict(SHOTS=sh, CH=CH, SRC=SRC, TOTAL=TOTAL, ENDT=ENDT),
          open(f'timeline_{V}.json', 'w'), ensure_ascii=False)
print(V, 'TOTAL', TOTAL, 'ENDT', ENDT, 'frames', int(TOTAL * 30))
for s in sh:
    print('  %6.2f  %5.2f  %-32s %s' % (s['t0'], s['t1'] - s['t0'], s['bg'], [e[0] for e in s['els']]))
