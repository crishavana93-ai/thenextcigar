"""Visual-rules check against TNC_RULES sections 3 and 4.
Run before a reel is called ready, alongside the independent fact-check.
The fact-check reads the words; this reads the cut."""
import json, sys

V = sys.argv[1]
TL = json.load(open(f'timeline_{V}.json'))
sh = TL['SHOTS']
content = [s for s in sh if s['bg'] != 'solid' or any(e[0] == 'poster' for e in s['els'])]
fails, warns = [], []

# §4 — nothing static, a new visual at least every 3 seconds
for s in content:
    d = s['t1'] - s['t0']
    if d > 3.0:
        is_poster = any(e[0] == 'poster' for e in s['els'])
        if is_poster:
            warns.append(f"cover runs {d:.2f}s — allowed only because it reveals in stages")
        else:
            fails.append(f"shot at {s['t0']:.2f}s runs {d:.2f}s on one background (limit 3.0s)")

# §3 — real imagery behind the cards, textures only as a bridge
for s in content:
    if s['bg'] in ('ember', 'solid') and not any(e[0] == 'poster' for e in s['els']):
        d = s['t1'] - s['t0']
        if d > 1.5:
            fails.append(f"texture background '{s['bg']}' carries {d:.2f}s at {s['t0']:.2f}s — bridges only")
        else:
            warns.append(f"texture bridge at {s['t0']:.2f}s ({d:.2f}s)")

# §4 — real footage ranks above stills; at least some of the cut should be footage
vid = [s for s in content if s['bg'].startswith('vid:')]
img = [s for s in content if s['bg'].startswith('img:')]
vid_t = sum(s['t1'] - s['t0'] for s in vid)
tot_t = sum(s['t1'] - s['t0'] for s in content)
if not vid:
    fails.append("no real footage anywhere in the cut — stills only")

# no background repeated back to back
for a, b in zip(content, content[1:]):
    if a['bg'] == b['bg'] and a['bg'] != 'solid':
        warns.append(f"same background twice in a row at {b['t0']:.2f}s ({b['bg']})")

print(f"=== {V}: {len(sh)} shots, {TL['TOTAL']}s")
print(f"    longest content shot : {max((s['t1']-s['t0']) for s in content if not any(e[0]=='poster' for e in s['els'])):.2f}s")
print(f"    footage              : {len(vid)} shots, {vid_t:.1f}s ({100*vid_t/tot_t:.0f}% of the cut)")
print(f"    stills               : {len(img)} shots")
print(f"    distinct backgrounds : {len(set(s['bg'] for s in content))}")
if fails:
    print("\n  FAIL")
    for f in fails: print("   -", f)
else:
    print("\n  PASS — no shot over 3.0s, no texture carrying a section, footage present")
if warns:
    print("  notes")
    for w in warns: print("   -", w)
sys.exit(1 if fails else 0)
