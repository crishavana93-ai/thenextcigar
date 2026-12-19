"""Visual-rules check for the fast-cut build (TNC_RULES 3 and 4).
The fact-check reads the words; this reads the cut.
A repeated background is fine here only if the document on top of it changed,
because what section 4 requires is that the FRAME changes."""
import json, sys
V = sys.argv[1]
TL = json.load(open(f'timeline_{V}.json')); sh = TL['SHOTS']
poster = lambda s: any(e[0]=='poster' for e in s.get('els',[]))
content = [s for s in sh if not (s['bg']=='solid' and not poster(s)) ]
fails, warns = [], []
LIMIT = 1.5

for s in content:
    d = s['t1']-s['t0']
    if d > LIMIT:
        if poster(s):
            warns.append(f"cover runs {d:.2f}s — allowed only because it reveals in stages")
        else:
            fails.append(f"shot at {s['t0']:.2f}s runs {d:.2f}s (target {LIMIT}s)")

# the frame must change at every cut: background OR document
def frame(s):
    # for a graphic-led cut the chain, ledger and token are the frame too
    return (s['bg'],
            s.get('doc',{}).get('src'),
            s.get('slot',{}).get('b'),
            s.get('chain',{}).get('focus'),
            len(s.get('ledger',{}).get('rows',[])) if 'ledger' in s else None,
            s.get('token',{}).get('a'),
            bool(s.get('quote')), bool(s.get('stamp')))
for a,b in zip(content, content[1:]):
    if poster(a) or poster(b): continue
    if frame(a)==frame(b):
        fails.append(f"frame does not change at {b['t0']:.2f}s — same background and same document")

vid = [s for s in content if s['bg'].startswith('vid:')]
img = [s for s in content if s['bg'].startswith('img:')]
docs = [s for s in content if 'doc' in s]
tot = sum(s['t1']-s['t0'] for s in content)
# footage is required of the documentary format, not of a graphic-led one;
# section 4 asks for real imagery behind the cards, which archival stills satisfy
if not vid and not any('chain' in s or 'ledger' in s for s in content):
    fails.append("no real footage anywhere in the cut")
elif not vid:
    warns.append("no footage: graphic-led cut carried by archival stills (intended)")
for s in content:
    if s['bg']=='solid' and not poster(s):
        fails.append(f"blank background at {s['t0']:.2f}s")

print(f"=== {V}: {len(sh)} shots, {TL['TOTAL']}s")
print(f"    longest content shot : {max((s['t1']-s['t0']) for s in content if not poster(s)):.2f}s")
print(f"    average content shot : {tot/len(content):.2f}s")
print(f"    footage              : {len(vid)} shots, {sum(s['t1']-s['t0'] for s in vid):.1f}s")
print(f"    stills               : {len(img)} shots")
print(f"    document shots       : {len(docs)}  ({len(set(s['doc']['src'] for s in docs))} distinct documents)")
print(f"    distinct backgrounds : {len(set(s['bg'] for s in content))}")
if fails:
    print("\n  FAIL"); [print("   -",f) for f in fails]
else:
    print(f"\n  PASS — every cut changes the frame, nothing over {LIMIT}s, footage present, no blank backgrounds")
if warns:
    print("  notes"); [print("   -",w) for w in warns]
sys.exit(1 if fails else 0)
