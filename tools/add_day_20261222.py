#!/usr/bin/env python3
"""2026-12-22(화) 하루치 — videos.json 끝에 한국사(우리나라의 경제 발전)·위인(양만춘)·
   시사상식(올바른 젓가락질)을 덧붙인다.

   영상 3편은 브라우저로 watch?v=... 페이지를 직접 열어 길이·채널·내용을 확인했고,
   세 편 모두 oembed HTTP 200.
   - 우리나라의 경제 발전: 최태성 초등TV 초등★하루한장 한국사 8주 3일 — 246초=4:06
   - 안시성을 지킨 양만춘: 지니스쿨 역사 GeniSchool History — 460초=7:40
   - 올바른 젓가락질: KBSKids 위기 탈출 방귀 히어로 7회 '젓가락 권법' — 522초=8:41
   실행: python3 tools/add_day_20261222.py
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEOS = os.path.join(ROOT, 'videos.json')

HIST_ESSAY = (
    "6·25 전쟁이 끝난 뒤 우리나라는 먹을 것도, 일할 곳도 부족한 아주 가난한 나라였어요.\n\n"
    "하지만 1960년대에는 옷과 신발, 가발을 만드는 공장을 세우고, 1970년대에는 경부고속국도를 "
    "뚫고 철과 배를 만들며 빠르게 자라났어요. 사람들이 힘을 모아 일구어 낸 이 성장을 '한강의 "
    "기적'이라고 불러요.\n\n"
    "1990년대에는 컴퓨터와 반도체, 문화 산업으로 발전했고 1997년 외환위기 때는 국민들이 금 "
    "모으기 운동을 하며 함께 이겨 냈답니다."
)
HIST_VOCAB = [
    {'w': '한강의 기적', 'm': '전쟁 뒤 가난했던 우리나라가 짧은 시간에 눈부신 경제 성장을 이룬 일'},
    {'w': '외환위기', 'm': '나라에 쓸 수 있는 외국 돈이 크게 부족해졌던 어려운 때'},
]

HERO_ESSAY = (
    "고구려에 용감한 장군 양만춘이 있었어요. 당나라 황제 당태종이 큰 군사를 이끌고 고구려의 "
    "안시성을 공격해 왔어요.\n\n"
    "안시성은 높은 언덕 위에 있어서 공격하기가 아주 어려운 곳이었어요. 당나라 군사는 흙산을 "
    "쌓고 포차로 돌을 날리며 성을 무너뜨리려 했지만, 양만춘과 성안의 백성들은 밤낮으로 성을 "
    "고치며 꿋꿋이 버텼어요.\n\n"
    "결국 당나라 군사는 안시성을 넘지 못하고 물러났어요. 끝까지 포기하지 않은 양만춘 덕분에 "
    "고구려가 승리를 지켰답니다."
)
HERO_VOCAB = [
    {'w': '안시성', 'm': '양만춘 장군이 당나라 군사를 막아 낸 고구려의 성'},
    {'w': '포차', 'm': '큰 돌을 멀리 날려 성을 공격하던 옛날 무기'},
]

NEWS_ESSAY = (
    "밥을 먹을 때 젓가락질을 바르게 하면 음식을 흘리지 않고 깔끔하게 먹을 수 있어요. 반대로 "
    "젓가락 끝이 엑스자로 엇갈리면 음식을 집기 어려워요.\n\n"
    "먼저 젓가락 한 개는 엄지와 검지, 중지로 연필 잡듯이 쥐고 위아래로 움직여요. 나머지 한 개는 "
    "엄지 아래쪽과 약지 위에 올려두고 움직이지 않게 받쳐 주어요.\n\n"
    "처음에는 두부나 젤리처럼 네모난 음식을 집으며 연습해 보세요. 손가락 힘이 길러지면 콩이나 "
    "반찬도 척척 집을 수 있답니다."
)
NEWS_VOCAB = [
    {'w': '약지', 'm': '네 번째 손가락'},
    {'w': '엇갈리다', 'm': '서로 마주 교차하여 어긋나다'},
]

HIST = dict(
    vid='1wB5BA-aGCc',
    title='[3권] 8주 3일 : 우리나라의 경제는 어떻게 발전하였을까? ｜ 초등★하루한장 한국사',
    channel='최태성 초등TV', dur_s=246, dur_label='4:06', caption='ko(자동생성)',
    summary='6·25 전쟁 이후 1960년대 경공업, 1970년대 경부고속국도와 중화학공업, '
            '1990년대 첨단·문화 산업 성장과 1997년 외환위기 금 모으기 극복까지를 짚는다.',
    evidence=(
        '자막(자동) 0:00~4:01 확인: 6·25 전쟁 직후 가난했던 우리나라가 1960년대 옷·신발·가발 등 '
        '경공업, 1970년대 경부고속국도 개통과 철·배 등 중화학공업을 거치며 "한강의 기적"을 이루고, '
        '1990년대 컴퓨터·반도체·문화 산업으로 도약했으며 1997년 외환위기를 금 모으기 운동으로 극복한 '
        '흐름을 설명한다. lengthSeconds 246(화면 표시 4:06), captionTracks ko/asr, oembed 200.'
    ),
    topic='우리나라의 경제 발전',
)

HERO = dict(
    vid='5Sn-YACdiDs',
    title='안시성을 지킨 양만춘 | 안시성 전투: 고구려 vs 당나라 | 어린이 삼국유사 삼국사기 | 초등 이야기 한국사 삼국시대 ★ 지니스쿨 역사',
    channel='지니스쿨 역사 GeniSchool History', dur_s=460, dur_label='7:40', caption='ko(자동생성)',
    summary='당나라 황제 당태종의 공격에 맞서 높은 언덕의 안시성을 끝까지 지켜 낸 고구려 양만춘 장군과 백성들의 이야기.',
    evidence=(
        '브라우저 재생 화면(2:33·5:23) 및 lengthSeconds 460(화면 표시 7:40), captionTracks ko/asr, oembed 200 확인: '
        '"당나라 황제 당태종", "망가진 포차", "언덕에 있는 안시성" 등 화면 내장 자막과 고구려-당나라 안시성 전투 '
        '전개를 확인했다.'
    ),
    topic='안시성을 지킨 양만춘',
)

NEWS = dict(
    vid='XEJCDUXNsMI',
    title='젓가락질 잘하는 방법? 이렇게 하세요!ㅣ위기 탈출 방귀 히어로ㅣKBS 261103 방송',
    channel='KBSKids', dur_s=522, dur_label='8:41', caption='ko(자동생성)',
    summary='엑스자로 엇갈리는 잘못된 젓가락질을 고쳐, 위쪽 젓가락은 연필 잡듯 쥐고 아래쪽은 약지에 받쳐 네모난 음식을 집는 연습을 하는 이야기.',
    evidence=(
        '브라우저 재생 화면(1:47·3:47·5:34·6:23·6:47) 및 lengthSeconds 522(화면 표시 8:41), captionTracks ko/asr, '
        'oembed 200 확인: 1:47 X자로 엇갈린 잘못된 젓가락질, 5:34 엄지·검지·중지·약지를 이용한 올바른 손가락 위치 '
        '시범, 6:23 네모난 음식 집기 연습 장면을 직접 확인했다.'
    ),
    topic='올바른 젓가락질',
)

HIST_Q = [
    {'q': '읽기 글에서 사람들이 힘을 모아 일구어 낸 빠른 경제 성장을 무엇이라고 부르나요?',
     'opts': ['한강의 기적', '낙동강의 기적', '백두산의 기적'], 'ans': 0,
     'why': "읽기 글에 '한강의 기적'이라고 부른다고 나와요.",
     'key': '한강의 기적이에요.'},
    {'q': '읽기 글에서 1970년대에 뚫은 도로는 무엇인가요?',
     'opts': ['경부고속국도', '호남고속국도', '영동고속국도'], 'ans': 0,
     'why': '읽기 글에 1970년대에는 경부고속국도를 뚫었다고 나와요.',
     'key': '경부고속국도예요.'},
    {'q': '읽기 글에서 1997년 외환위기 때 국민들이 함께 한 운동은 무엇인가요?',
     'opts': ['금 모으기 운동', '나무 심기 운동', '책 읽기 운동'], 'ans': 0,
     'why': '읽기 글에 국민들이 금 모으기 운동을 하며 함께 이겨 냈다고 나와요.',
     'key': '금 모으기 운동이에요.'},
]

HERO_Q = [
    {'q': '읽기 글에서 양만춘 장군이 지켜 낸 고구려의 성은 어디인가요?',
     'opts': ['안시성', '평양성', '수원화성'], 'ans': 0,
     'why': '읽기 글에 양만춘이 안시성을 지켰다고 나와요.',
     'key': '안시성이에요.'},
    {'q': '읽기 글에서 고구려의 안시성을 공격해 온 당나라 황제는 누구인가요?',
     'opts': ['당태종', '진시황', '칭기즈 칸'], 'ans': 0,
     'why': '읽기 글에 당나라 황제 당태종이 공격해 왔다고 나와요.',
     'key': '당태종이에요.'},
    {'q': '읽기 글에서 당나라 군사가 돌을 날려 성을 무너뜨리려 사용한 무기는 무엇인가요?',
     'opts': ['포차', '잠수함', '비행기'], 'ans': 0,
     'why': '읽기 글에 포차로 돌을 날리며 성을 무너뜨리려 했다고 나와요.',
     'key': '포차예요.'},
]

NEWS_Q = [
    {'q': '읽기 글에서 젓가락질할 때 움직이지 않게 받쳐 주는 아래쪽 젓가락은 어느 손가락 위에 올려두나요?',
     'opts': ['약지', '새끼손가락', '검지'], 'ans': 0,
     'why': '읽기 글에 엄지 아래쪽과 약지 위에 올려두고 받쳐 준다고 나와요.',
     'key': '약지예요.'},
]


def items(spec, quizzes):
    out = []
    for i, z in enumerate(quizzes, 1):
        out.append({
            'id': '%s-q%d' % (spec['vid'], i),
            'url': 'https://www.youtube.com/watch?v=' + spec['vid'],
            'title': spec['title'],
            'channel': spec['channel'],
            'dur_s': spec['dur_s'],
            'dur_label': spec['dur_label'],
            'caption': spec['caption'],
            'verified_on': '2026-12-22',
            'summary': spec['summary'],
            'evidence': spec['evidence'],
            'quiz': z,
            'topic': spec['topic'],
            'essay': spec['essay'],
            'vocab': spec['vocab'],
        })
    return out


def main():
    data = json.load(open(VIDEOS, encoding='utf-8'))
    subj = data['subjects']
    hist = dict(HIST, essay=HIST_ESSAY, vocab=HIST_VOCAB)
    hero = dict(HERO, essay=HERO_ESSAY, vocab=HERO_VOCAB)
    news = dict(NEWS, essay=NEWS_ESSAY, vocab=NEWS_VOCAB)
    added = 0
    for key, spec, quizzes in (('history', hist, HIST_Q), ('hero', hero, HERO_Q), ('news', news, NEWS_Q)):
        ids = {x['id'] for x in subj[key]}
        for it in items(spec, quizzes):
            if it['id'] in ids:
                continue
            subj[key].append(it)
            added += 1
    json.dump(data, open(VIDEOS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('추가', added, '항목 / history', len(subj['history']), 'hero', len(subj['hero']), 'news', len(subj['news']))
    for name, essay in (('한국사', HIST_ESSAY), ('위인', HERO_ESSAY), ('시사', NEWS_ESSAY)):
        paras = [p for p in essay.split('\n\n') if p.strip()]
        print(name, len(essay), '자', len(paras), '문단', 'OK' if 220 <= len(essay) <= 350 else '!!분량')
        if '영상' in essay:
            print('  !! 금지어 영상 포함', file=sys.stderr)


main()
