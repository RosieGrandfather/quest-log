"""生成 gre-pw「GRE 常见词僻义」课程：python3 tools/course/grepw/build.py
数据在 words.py。第 1 组是做题时遇到的词，持续追加；第 2 组是高频补充。"""
import json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from words import FROM_QUESTIONS, HIGH_FREQ

REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(REPO, 'courses', 'gre-pw')
MARK = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]')

UNITS = [
    dict(id='u01', title='做题时遇到的', en='Familiar words, unfamiliar meanings · from practice questions', words=FROM_QUESTIONS, seed=1),
    dict(id='u02', title='高频补充', en='Familiar words, unfamiliar meanings · high-frequency extras', words=HIGH_FREQ, seed=2),
]

OBJECTIVES = ['分清每个词的**常见意思**和 GRE 里考的**不常见意思**',
              '读例句，体会这个意思在句子里怎么用，遇到时能马上反应过来',
              '做完 5 道小测验：选项里会故意放常见意思，别被它带走']

def card(w):
    return dict(w=w['w'], pos=w['pos'], common=w['common'], zh=w['zh'], en=w['en'],
                ex=[dict(en=e, zh=z, src=s) for e, z, s in w['ex']])

def plain(s): return MARK.sub(lambda m: m.group(1), s)

def quiz(words, rng, n=5):
    picks = rng.sample(words, min(n, len(words)))
    out = []
    for i, w in enumerate(picks):
        others = [x['zh'] for x in words if x is not w]
        opts = [w['zh'], w['common']] + rng.sample(others, 2)
        order = list(range(4)); rng.shuffle(order)
        # 答案位置轮换，避免总在同一个位置
        target = i % 4
        k = order.index(0); order[k], order[target] = order[target], order[k]
        sent = w['ex'][0][0]
        hl = MARK.sub(lambda m: f"**{m.group(1)}**", sent)
        out.append(dict(q=f"下面句子里 **{w['w']}** 的意思最接近：\n\n> {hl}",
                        options=[opts[j] for j in order], answer=order.index(0),
                        explain=f"{w['w']} 在这里是「{w['zh']}」，不是常见意思「{w['common']}」。"))
    return out

def main():
    os.makedirs(OUT, exist_ok=True)
    metas = []
    for u in UNITS:
        n = len(u['words'])
        minutes = max(10, min(50, round(n * 1.2)))
        title = f"{u['title']}（{n} 词）"
        unit = dict(id=u['id'], title=title, en=u['en'], minutes=minutes, objectives=OBJECTIVES,
                    blocks=[dict(type='vocab', items=[card(w) for w in u['words']])],
                    references=[], quiz=dict(questions=quiz(u['words'], random.Random(u['seed']))))
        fn = f"{u['id']}.json"
        with open(os.path.join(OUT, fn), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(unit, f, ensure_ascii=False, indent=1)
        metas.append(dict(id=u['id'], title=title, en=u['en'], minutes=minutes, file=fn, direct=True))
        print(u['id'], n, '词', minutes, '分钟')
    course = dict(id='gre-pw', title='GRE 常见词僻义：熟词的考试意思', order=15,
                  order_note='选修，申请准备：常见词在 GRE 里考的不常见意思，第 1 组随做题持续追加',
                  tier='elective', tags=['GRE'], units=metas)
    with open(os.path.join(OUT, 'course.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(course, f, ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
