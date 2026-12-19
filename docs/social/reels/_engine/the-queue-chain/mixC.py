import json, subprocess, sys
V = sys.argv[1]
TL = json.load(open(f'timeline_{V}.json'))
TOTAL = TL['TOTAL']

# a hit on each new spoken line only, not on every sub-shot cut
drops = [s['t0'] for s in TL['SHOTS'][1:] if s['t0'] > 0.2 and s.get('win')]
hits = []
for s in TL['SHOTS']:
    for (eid, at, mode) in s.get('els', []):
        if mode in ('slam', 'stamp') and at > 0.2:
            hits.append(at)
    st = s.get('stamp')
    if st and st.get('at', 0) > 0.2:
        hits.append(st['at'])
    sl = s.get('slot')
    if sl and sl.get('mode') == 'slam' and sl.get('at', 0) > 0.2:
        hits.append(sl['at'])
drops = sorted(set(round(x, 2) for x in drops))
hits = sorted(set(round(x, 2) for x in hits))
print(V, 'scene changes', len(drops), 'hits', len(hits))

inputs = ['-i', f'vo/vo_full_{V}.wav']
for _ in drops: inputs += ['-i', 'drop.mp3']
for _ in hits:  inputs += ['-i', 'stamp.mp3']

fl = ['[0:a]adelay=700|700,volume=1.0[vo]']
labels = ['[vo]']
idx = 1
for t in drops:
    fl.append(f'[{idx}:a]adelay={int(t*1000)}|{int(t*1000)},volume=0.38[d{idx}]')
    labels.append(f'[d{idx}]'); idx += 1
for t in hits:
    fl.append(f'[{idx}:a]adelay={int(t*1000)}|{int(t*1000)},volume=0.5[s{idx}]')
    labels.append(f'[s{idx}]'); idx += 1
fl.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0:duration=longest[mx]')
fl.append('[mx]loudnorm=I=-14:TP=-1.5:LRA=11,apad[out]')

cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + \
      ['-filter_complex', ';'.join(fl), '-map', '[out]', '-t', str(TOTAL),
       '-ar', '48000', '-ac', '2', f'mix_{V}.wav']
subprocess.run(cmd, check=True)
print('wrote', f'mix_{V}.wav')
