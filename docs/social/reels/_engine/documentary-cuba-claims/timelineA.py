import json, sys, math
V = sys.argv[1]
T = json.load(open(f'vo/timing_{V}.json')); LEAD = 0.7
W = [[a + LEAD, b + LEAD, w, l] for (a, b, w, l) in T['words']]
S = {int(k): v[0] + LEAD for k, v in T['starts'].items()}
VO_END = T['vo_end'] + LEAD
ENDT = round(VO_END + 0.12, 3)
TOTAL = round(ENDT + 2.8, 2)
NL = max(S) + 1

sh = []
def add(t0, t1, bg, els=None, **kw):
    sh.append(dict(t0=round(t0, 3), t1=round(t1, 3), bg=bg, els=els or [], **kw))

# rule §4: nothing static, a new visual at least every 3 seconds.
MAXSHOT = 3.0

# background rota per spoken line — real footage first, then real photographs of
# the places the line names. 'vid:' entries are frame sequences cut from real video.
BG = {
 1:  ['vid:dc:101', 'img:photos/capitol.jpg', 'vid:dc2:101'],
 2:  ['img:photos/sugar_mill.jpg', 'img:photos/sugar_ref.jpg'],
 3:  ['img:photos/doj.jpg', 'img:photos/capitol.jpg', 'img:photos/archives.jpg'],
 4:  ['img:photos/archives.jpg', 'img:photos/capitol.jpg', 'img:photos/doj.jpg'],
 5:  ['img:photos/capitol.jpg', 'img:photos/doj.jpg', 'img:photos/archives.jpg'],
 6:  ['img:photos/archives.jpg', 'img:photos/doj.jpg', 'img:photos/capitol.jpg'],
 7:  ['img:photos/doj.jpg', 'img:photos/capitol.jpg', 'img:photos/archives.jpg'],
 8:  ['img:photos/archives.jpg', 'img:photos/capitol.jpg', 'img:photos/doj.jpg'],
 9:  ['img:photos/doj.jpg', 'img:photos/archives.jpg'],
 10: ['vid:orroom:104', 'vid:orraul1:104', 'vid:orwide:104', 'vid:orraul2:104'],
 11: ['img:photos/capitol.jpg', 'img:photos/scotus.jpg'],
 12: ['img:photos/scotus.jpg', 'img:photos/archives.jpg', 'img:photos/doj.jpg'],
}
# the card carried through each line, and when it arrives
CARD = {
 1:  ('q_afp', 0.35), 2:  ('slot_took', 0.45), 3:  ('slot_comm', 0.30),
 4:  ('c_funds', 0.0), 5:  ('c_negot', 0.0),   6:  ('c_1972', 0.0),
 7:  ('slot_second', 0.20), 8: ('c_table', 0.0), 9: ('c_table', 0.0),
 10: ('k_65', 0.15),  11: ('slot_hb', 0.30),   12: ('rec_court', 0.55),
}
SLAM = {10: 'slam'}
Z = [1.04, 1.10, 1.16, 1.07]

# 0 — the front page, revealed element by element (never static)
add(0, S[1] - 0.05, 'solid', [['poster', -1, 'poster']])

for ln in range(1, NL):
    t0 = S[ln] - 0.05
    t1 = (S[ln + 1] - 0.05) if (ln + 1) in S else ENDT
    dur = t1 - t0
    n = max(1, math.ceil(dur / MAXSHOT))
    bgs = BG.get(ln, ['img:photos/archives.jpg'])
    cid, coff = CARD.get(ln, (None, 0))
    for k in range(n):
        a = t0 + dur * k / n
        b = t0 + dur * (k + 1) / n
        # never cut to the background we are already on: the frame must change
        pick = bgs[k % len(bgs)]
        if sh and pick == sh[-1]['bg']:
            for alt in bgs[k % len(bgs):] + bgs[:k % len(bgs)]:
                if alt != sh[-1]['bg']:
                    pick = alt; break
        els = []
        if cid:
            # the card appears on the first sub-shot and stays; its highlight keeps
            # sweeping from the line's own start, so the sweep is not restarted by a cut
            els.append([cid, S[ln] + coff, SLAM.get(ln, '')])
        if ln == 9:
            els.append(['st_notsettled', S[9] + 1.0, 'stamp'])
        kw = dict(z=Z[k % len(Z)])
        if k == 0: kw['win'] = True
        add(a, b, pick, els, **kw)

add(ENDT, TOTAL + 1, 'solid')

# kinetic captions
CH = []; cur = []
KEY = ['safe', 'passage', 'ledger', 'property', 'mills', 'telephone', 'factories', 'tobacco',
       'Congress', 'commission', 'losses', 'funds', 'precluded', 'appropriation', 'evidence',
       'negotiation', 'Government', 'compensable', 'denied', 'certified', 'awards', 'billion',
       'zero', 'settled', 'talks', 'Helms-Burton', 'court', 'heirs', 'Havana', 'nineteen',
       'thousand', 'hundred', 'payment', 'unsettled', 'paid', 'refused', 'Turkey', 'exile']
for i, x in enumerate(W):
    k = any(x[2].strip('.,:?—%“”"\'').lower().startswith(kw.lower()) for kw in KEY)
    cur.append([x[0], x[1], x[2], k])
    endp = x[2][-1] in '.,?:'
    ng = (W[i + 1][0] - x[1]) if i + 1 < len(W) else 9
    if len(cur) >= 4 or endp or ng > 0.3:
        CH.append(cur); cur = []
if cur: CH.append(cur)

def span(a, b, txt): return [a, b, txt]
SRC = [
 span(0, S[1] - 0.05, 'Sources: Foreign Claims Settlement Commission, justice.gov · The New York Times, 11 Dec 2026 · Photos: The White House (PD); Lula Oficial, CC BY-SA 4.0'),
 span(S[1] - 0.05, S[2] - 0.05, 'Sources: The New York Times, 11 Dec 2026; AFP, 17 Dec 2026 · Footage: Díaz-Canel press conference, teleSUR (public domain)'),
 span(S[2] - 0.05, S[3] - 0.05, 'Source: FCSC — losses on or after 1 Jan 1959 · Archive: Cuban sugar mill, Matanzas, c.1898, and refinery, Cárdenas, 1909 — public domain'),
 span(S[3] - 0.05, S[4] - 0.05, 'Source: Title V, International Claims Settlement Act of 1949, as amended · Photos: Gunnar Klack, CC BY-SA 4.0'),
 span(S[4] - 0.05, S[6] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — First Program, opened 18 Dec 2026'),
 span(S[6] - 0.05, S[7] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — programme completed 6 July 1972'),
 span(S[7] - 0.05, S[8] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — Second Program, 2005–2006'),
 span(S[8] - 0.05, S[10] - 0.05, 'Source: justice.gov/fcsc/claims-against-cuba — Program Overview, opened 18 Dec 2026'),
 span(S[10] - 0.05, S[11] - 0.05, 'Claims talks: Havana 8 Dec 2015, second round July 2016, no settlement · Footage: Obama–Castro joint press conference, Havana, 22 Mar 2016, The White House (PD)'),
 span(S[11] - 0.05, S[12] - 0.05, 'Source: 22 U.S.C. § 6082 (Helms-Burton, Title III), enacted by Congress 1996'),
 span(S[12] - 0.05, ENDT, 'Sources: U.S. Supreme Court No. 26-416, denied 7 Dec 2026; 11th Cir. No. 24-11487, 23 July 2026 · Photo: Beyond My Ken, CC BY-SA 4.0'),
 span(ENDT, TOTAL + 1, 'Sources in the caption'),
]

json.dump(dict(SHOTS=sh, CH=CH, SRC=SRC, TOTAL=TOTAL, ENDT=ENDT),
          open(f'timeline_{V}.json', 'w'), ensure_ascii=False)
longest = max(s['t1'] - s['t0'] for s in sh[:-1])
print(f'{V}  TOTAL {TOTAL}  frames {int(TOTAL*30)}  shots {len(sh)}  longest {longest:.2f}s')
vid = sum(1 for s in sh if s['bg'].startswith('vid:'))
print(f'   video shots {vid} / {len(sh)-2} content shots')
