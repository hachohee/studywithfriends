#!/usr/bin/env python3
"""hanzi-writer medians(1024, y-up) → 앱 획좌표(0~100, y-down). 점을 줄여 폴리라인으로."""
import json, sys

CHARS = ['前', '後', '間']


def simplify(pts, max_pts=4):
    """median 점열에서 시작·끝 + 방향이 꺾이는 점만 남긴다."""
    if len(pts) <= 2:
        return [pts[0], pts[-1]]
    keep = [pts[0]]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        v1 = (x1 - x0, y1 - y0)
        v2 = (x2 - x1, y2 - y1)
        n1 = (v1[0] ** 2 + v1[1] ** 2) ** .5 or 1
        n2 = (v2[0] ** 2 + v2[1] ** 2) ** .5 or 1
        cos = (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)
        if cos < 0.965:      # 15도 이상 꺾이면 남긴다
            keep.append(pts[i])
    keep.append(pts[-1])
    if len(keep) > max_pts:
        step = (len(keep) - 1) / (max_pts - 1)
        keep = [keep[round(i * step)] for i in range(max_pts)]
    return keep


def conv(ch):
    d = json.load(open(f'/workspace/work/kids-study-app/dev/hanja/hz_{ch}.json'))
    out = []
    for med in d['medians']:
        pts = [(p[0] / 10.24, (1024 - p[1]) / 10.24) for p in med]
        pts = simplify(pts)
        flat = []
        for x, y in pts:
            flat += [round(x), round(y)]
        out.append(flat)
    return out


if __name__ == '__main__':
    res = {}
    for ch in CHARS:
        res[ch] = conv(ch)
        print(ch, len(res[ch]), '획')
        for i, s in enumerate(res[ch]):
            print('  ', i + 1, s)
    json.dump(res, open('/workspace/work/kids-study-app/dev/hanja/strokes.json', 'w'), ensure_ascii=False)
