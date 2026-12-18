import cv2, json, os
os.makedirs('shots', exist_ok=True)
S = 2  # deviceScaleFactor

def cut(src, name, box, hls):
    """box = (x0,y0,x1,y1) in CSS px; hls = list of (label, x,y,w,h) in CSS px."""
    img = cv2.imread('shots/%s.png' % src)
    x0, y0, x1, y1 = [v * S for v in box]
    x1 = min(x1, img.shape[1]); y1 = min(y1, img.shape[0])
    crop = img[y0:y1, x0:x1]
    cv2.imwrite('shots/%s.png' % name, crop)
    W = x1 - x0; H = y1 - y0
    out = []
    for label, hx, hy, hw, hh in hls:
        l = (hx * S - x0) / W * 100.0
        t = (hy * S - y0) / H * 100.0
        w = (hw * S) / W * 100.0
        h = (hh * S) / H * 100.0
        out.append({'label': label, 'l': round(l, 1), 't': round(t, 1),
                    'w': round(w, 1), 'h': round(h, 1)})
    print('%-12s %dx%d' % (name, W, H))
    for o in out:
        print('    %-22s l%-6s t%-6s w%-6s h%s' % (o['label'], o['l'], o['t'], o['w'], o['h']))
    return {'file': name, 'w': W, 'h': H, 'hl': out}

res = {}

# 1. The programme overview table: awards, principal, fund $0, not settled
res['fc_table'] = cut('fcsc_overview', 'fc_table', (40, 165, 950, 552), [
    ('awards_5913',   524, 286, 395, 55),
    ('principal',     524, 342, 395, 55),
    ('fund_zero',     524, 398, 395, 55),
    ('not_settled',   524, 454, 395, 88),
])

# 2. The statute precluded Congress from appropriating funds
res['fc_funds'] = cut('fcsc_firstprog', 'fc_funds', (28, 132, 1056, 370), [
    ('precluded', 46, 157, 908, 204),
])

# 3. Kept only for a future negotiation
res['fc_negot'] = cut('fcsc_firstprog', 'fc_negot', (28, 414, 1056, 645), [
    ('future_negotiation', 46, 472, 908, 151),
])

# 4. Completed 6 July 1972, 5,911 compensable
res['fc_1972'] = cut('fcsc_firstprog', 'fc_1972', (28, 628, 1056, 935), [
    ('completed_1972', 46, 652, 890, 46),
    ('compensable',    200, 757, 691, 46),
])

json.dump(res, open('shots/crops.json', 'w'), indent=1)
print('\nwritten shots/crops.json')
