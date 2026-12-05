#!/usr/bin/env python3
"""캐릭터별 영어 만화(영상방) 데이터를 index.html 의 CHAR_VIDEOS 블록에 넣는다.

   원본: data/char_videos.json (공식 영어 채널의 영상만 · 마이피/페파피그/아서/파자마특공대)
   - 매일 07:00 업데이트(build.py)가 이 생성기를 다시 부르므로, 데이터 파일만 고치면 화면이 따라온다.
   - 기존 항목은 지우지 말고 뒤에 덧붙인다(요청: "기존꺼 없애지 말고 추가인거 알지?").

   실행: python3 tools/gen_char_videos.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, 'index.html')
DATA = os.path.join(ROOT, 'data', 'char_videos.json')
FAIL = []

NEED_CHARS = ['miffy', 'peppa', 'arthur', 'pjmasks']
MIN_S, MAX_S = 240, 960          # 5~15분 내외 (짧은 에피소드)


def err(msg):
    FAIL.append(msg)


def main():
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)

    chars = data.get('characters') or []
    ids = [c.get('id') for c in chars]
    for need in NEED_CHARS:
        if need not in ids:
            err('캐릭터 빠짐: %s' % need)
    if len(ids) != len(set(ids)):
        err('캐릭터 id 중복: %s' % ids)

    seen_video = {}
    total = 0
    for c in chars:
        tag = '캐릭터 %s(%s)' % (c.get('name'), c.get('id'))
        for k in ('id', 'name', 'en', 'emoji', 'color', 'deep', 'soft', 'channel', 'channel_url'):
            if not c.get(k):
                err('%s: %s 없음' % (tag, k))
        vids = c.get('videos') or []
        if not (3 <= len(vids) <= 5):
            err('%s: 영상 %d편(3~5편)' % (tag, len(vids)))
        total += len(vids)
        for v in vids:
            vtag = '%s/%s' % (tag, v.get('id'))
            for k in ('id', 'title', 'dur', 'dur_s'):
                if not v.get(k):
                    err('%s: %s 없음' % (vtag, k))
            if v.get('id') in seen_video:
                err('%s: 영상 id 중복 (%s)' % (vtag, seen_video[v['id']]))
            seen_video[v.get('id')] = tag
            s = v.get('dur_s') or 0
            if not (MIN_S <= s <= MAX_S):
                err('%s: 길이 %s초(%s) — %d~%d초(5~15분) 안으로' % (vtag, s, v.get('dur'), MIN_S, MAX_S))
            # dur_s 와 dur(분:초) 표기가 같은지
            if v.get('dur') and v.get('dur_s'):
                m = re.match(r'^(\d+):(\d\d)$', v['dur'])
                if not m:
                    err('%s: dur 표기 "%s" 는 분:초 형식이 아님' % (vtag, v['dur']))
                elif int(m.group(1)) * 60 + int(m.group(2)) != int(v['dur_s']):
                    err('%s: dur %s 와 dur_s %s 가 다름' % (vtag, v['dur'], v['dur_s']))
            if not v.get('summary'):
                err('%s: summary 없음' % vtag)
            if 'youtube.com' in (v.get('title') or '') or 'youtube.com' in (v.get('summary') or ''):
                err('%s: 제목·설명에 유튜브 주소를 넣지 마세요' % vtag)

    if FAIL:
        print('\n'.join('❌ ' + m for m in FAIL))
        print('\n데이터 오류 %d건 — index.html 을 쓰지 않았어요.' % len(FAIL))
        sys.exit(1)

    html = open(HTML, encoding='utf-8').read()
    if '/*__CHAR_VIDEOS_START__*/' not in html or '/*__CHAR_VIDEOS_END__*/' not in html:
        print('!! CHAR_VIDEOS 마커가 없습니다.', file=sys.stderr)
        sys.exit(1)

    # 화면에 쓰는 필드만 넣는다(주석·검증 메타는 제외)
    out = {'updated': data.get('updated', ''), 'characters': []}
    for c in chars:
        out['characters'].append({
            'id': c['id'], 'name': c['name'], 'en': c['en'], 'emoji': c['emoji'],
            'color': c['color'], 'deep': c['deep'], 'soft': c['soft'],
            'channel': c['channel'], 'channel_url': c['channel_url'],
            'videos': [{'id': v['id'], 'title': v['title'], 'dur': v['dur'], 'dur_s': v['dur_s'],
                        'summary': v.get('summary', '')} for v in c['videos']],
        })
    body = 'const CHAR_VIDEOS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';'
    new = re.sub(r'/\*__CHAR_VIDEOS_START__\*/.*?/\*__CHAR_VIDEOS_END__\*/',
                 lambda m: '/*__CHAR_VIDEOS_START__*/\n' + body + '\n/*__CHAR_VIDEOS_END__*/', html, flags=re.S)
    if new == html:
        print('(이미 최신) CHAR_VIDEOS')
    open(HTML, 'w', encoding='utf-8', newline='').write(new)
    print('CHAR_VIDEOS', {c['name']: len(c['videos']) for c in out['characters']}, 'total', total)


main()
