#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段 5 · 灯谜 50 条（自产 CC BY 4.0）。

产物：lamp/<类别>/<编号>-<标题>.md + data/lamps.json + data/lamps-checksums.json。
与字谜仓分开：lamp/ 是灯谜专题，validate.py 仍只管 riddles/。
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'lamp'
DATA = ROOT / 'data' / 'lamps.json'
SUMS = ROOT / 'data' / 'lamps-checksums.json'


def die(msg):
    print('[lamps] ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


# (类别, 谜面, 谜底, 难度, 解析)
L = [
    ('字谜', '人有他大，天没他大', '一', 1, '「人」添上一横成「大」；「天」去掉一横也成「大」：人有它变「大」，天没它也变「大」，所以谜底为「一」。'),
    ('字谜', '一百减一', '白', 1, '「百」字去掉最上面的一横，剩下「白」。'),
    ('字谜', '十日谈', '询', 2, '「十日」为「旬」，「谈」为言字旁「讠」，言加旬即「询」。'),
    ('字谜', '半真半假', '值', 2, '取「真」的一半「直」，取「假」的一半单人旁「亻」，合为「值」。'),
    ('字谜', '匠心独运', '斤', 2, '「匠」字去掉外框「匚」，只剩「斤」。'),
    ('字谜', '开源节流', '原', 1, '「源」字去掉三点水（节流），剩下「原」（开其源）。'),
    ('字谜', '有水可养鱼，有土可种田，有人不是你，有马跑得欢', '也', 1, '「也」加三点水为池，加土为地，加人为他，加马为驰。'),
    ('字谜', '一口吃掉多半截', '名', 2, '「多」字去掉一半成「夕」，再添一张「口」，合为「名」。'),
    ('字谜', '八字头，刀字底', '分', 1, '上面「八」，下面「刀」，合为「分」。'),
    ('字谜', '牛角上边来一刀', '解', 3, '左边「角」，右边上「刀」下「牛」，合为「解」。'),
    ('字谜', '一阴一阳，一短一长，一昼一夜，一热一凉', '明', 1, '日、月同辉，一阴一阳相合为「明」。'),
    ('字谜', '天上无二，合去一口，家家都有', '人', 2, '「天」去掉「二」是「人」；「合」去掉「口」也是「人」；家家都有人。'),
    ('字谜', '画时圆，写时方，冬时短，夏时长', '日', 1, '太阳画出来是圆，写成字是方形「日」；冬天日照短，夏天日照长。'),
    ('字谜', '十字下面一张口', '古', 1, '上面「十」，下面「口」，合为「古」。'),
    ('字谜', '一横一竖，一撇一捺，中间藏个十字架', '木', 2, '「木」由横、竖、撇、捺组成，竖穿横如十字。'),
    ('成语', '十五个吊桶打水', '七上八下', 2, '七个桶上、八个桶下，形容心里慌乱不安。'),
    ('成语', '泥菩萨过河', '自身难保', 2, '泥塑的菩萨遇水就化，连自己都保不住。'),
    ('成语', '哑巴吃黄连', '有苦说不出', 2, '黄连味苦，哑巴不能说，比喻有苦处无法诉说。'),
    ('成语', '八仙过海', '各显神通', 1, '八位神仙过海时各施本领，比喻各自拿出本领。'),
    ('成语', '猫哭老鼠', '假慈悲', 2, '猫捉老鼠却假装哀悼，比喻假装同情。'),
    ('成语', '竹篮打水', '一场空', 1, '竹篮有孔，盛不住水，比喻白费力气。'),
    ('成语', '黄鼠狼给鸡拜年', '没安好心', 1, '黄鼠狼本性吃鸡，拜年只是幌子。'),
    ('成语', '瞎子点灯', '白费蜡', 2, '盲人点灯照不见路，白白耗费蜡烛。'),
    ('成语', '芝麻开花', '节节高', 1, '芝麻自下而上开花，一节比一节高，比喻越来越好。'),
    ('成语', '姜太公钓鱼', '愿者上钩', 2, '姜太公直钩垂钓，愿者自来，比喻心甘情愿。'),
    ('成语', '徐庶进曹营', '一言不发', 2, '徐庶身在曹营却心向刘备，故不献一计。'),
    ('成语', '狗咬吕洞宾', '不识好人心', 2, '传说吕洞宾好意相助却被狗咬，比喻不识好意。'),
    ('地名', '日近黄昏', '洛阳', 2, '太阳将落，「落阳」谐音「洛阳」。'),
    ('地名', '风平浪静', '宁波', 2, '江海平静安宁，「宁」静之「波」。'),
    ('地名', '久雨初晴', '贵阳', 2, '贵州多雨，太阳难得而珍贵，「贵」重的太「阳」。'),
    ('地名', '船出长江口', '上海', 2, '船从长江口驶向大海，即「上海」。'),
    ('地名', '金银铜铁', '无锡', 1, '五金之中独缺「锡」，故名「无锡」。'),
    ('地名', '四季温暖', '长春', 1, '一年四季温暖如春，故名「长春」。'),
    ('地名', '双喜临门', '重庆', 1, '两件喜事一同到来，值得「重庆」。'),
    ('地名', '遍地是黄金', '金华', 2, '金灿灿的物产遍地，故称「金华」。'),
    ('物品', '一个小胖娃，穿件红衣裳，噼啪一声响，吓得大家慌', '爆竹', 1, '红衣包裹、点燃后噼啪作响，正是爆竹。'),
    ('物品', '有时落在山腰，有时挂在树梢，有时像面圆镜，有时像把镰刀', '月亮', 1, '月有形有圆缺，时如圆镜，时如弯镰。'),
    ('物品', '一座小房子，有门没有窗，里面冷冰冰，外面热烘烘', '冰箱', 1, '放食物的箱子，里面制冷、外面散热。'),
    ('物品', '红公鸡，绿尾巴，身体钻到地底下，又甜又脆营养大', '萝卜', 1, '红根绿叶，长在土里，可生吃也可入菜。'),
    ('物品', '兄弟七八个，围着柱子坐，大家一分家，衣服就扯破', '蒜', 2, '蒜瓣围着蒜薹排列，掰开时外皮破裂。'),
    ('物品', '有位好朋友，天天来握手，晴天不见它，雨天满街走', '雨伞', 1, '雨天撑开遮雨，用时手中握住伞柄。'),
    ('物品', '有风不动无风动，不动无风动有风', '扇子', 2, '手摇风扇空气流动生风；不摇则无风。'),
    ('物品', '红红圆肚皮，里面亮晶晶，夜里挂门前，喜气满门庭', '灯笼', 1, '圆肚纸糊，内置灯烛，节庆挂于门前。'),
    ('诗词', '举头望明月', '仰光', 2, '抬头仰望月光，取缅甸城市名「仰光」。'),
    ('诗词', '粒粒皆辛苦', '来之不易', 2, '每一粒粮食都来自辛苦劳动，得来不容易。'),
    ('诗词', '孤帆远影碧空尽', '水天一色', 2, '帆影消失在碧空尽头，水与天连成一片。'),
    ('诗词', '两个黄鹂鸣翠柳', '有声有色', 2, '黄鹂鸣叫是声，翠柳是色，声色俱全。'),
    ('节令', '正月十五闹花灯', '元宵节', 1, '农历正月十五张灯结彩、赏灯猜谜，即元宵节。'),
    ('节令', '农历五月初五赛龙舟', '端午节', 1, '五月初五包粽子、赛龙舟，纪念屈原。'),
    ('节令', '八月十五赏明月', '中秋节', 1, '农历八月十五月圆人团圆，为中秋节。'),
]


def load_items():
    if len(L) != 50:
        die('需正好 50 条灯谜，当前 %d' % len(L))
    cats = {}
    items, seen = [], set()
    for i, (cat, title, ans, diff, expl) in enumerate(L, 1):
        cats[cat] = cats.get(cat, 0) + 1
        if title in seen:
            die('灯谜谜面重复：' + title)
        seen.add(title)
        items.append({
            'id': 'ld-%03d' % i, 'title': title, 'answer': ans, 'answer_len': len(ans),
            'category': cat, 'difficulty': diff, 'explanation': expl,
            'author': '丢词大作战', 'license': 'cc-by-4.0',
        })
    return items


def file_name(it):
    return '%s-%s.md' % (it['id'], re.sub(r'[\\/:*?"<>|，。！？]', '', it['title'])[:18] or it['id'])


def md_text(it):
    return ('---\nid: {id}\ntitle: {title}\nanswer: {ans}\nanswer_len: {n}\n'
            'category: {cat}\ndifficulty: {d}\nauthor: {a}\nlicense: {lic}\n---\n\n'
            '# {title}\n\n> 灯谜 · {cat} · 难度 {stars}\n\n'
            '**谜面**：{title}\n**谜底**：{ans}\n\n## 解析\n{expl}\n\n'
            '## 出处\n自产灯谜，由「丢词大作战」原创撰写，CC BY 4.0 授权。\n').format(
        id=it['id'], title=it['title'], ans=it['answer'], n=it['answer_len'],
        cat=it['category'], d=it['difficulty'], a=it['author'], lic=it['license'],
        stars='★' * it['difficulty'], expl=it['explanation'])


def payload(items):
    return json.dumps({'count': len(items), 'items': items}, ensure_ascii=False, indent=1)


def sums(items):
    return json.dumps({x['id']: hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:16]
                       for x in items}, ensure_ascii=False, indent=1)


def build():
    items = load_items()
    if OUT.exists():
        shutil.rmtree(OUT)
    for it in items:
        d = OUT / it['category']
        d.mkdir(parents=True, exist_ok=True)
        (d / file_name(it)).write_text(md_text(it), encoding='utf-8')
    DATA.write_text(payload(items), encoding='utf-8')
    SUMS.write_text(sums(items), encoding='utf-8')
    print('[lamps] %d 条 → %s + %s' % (len(items), OUT.relative_to(ROOT), DATA.relative_to(ROOT)))


def check():
    items = load_items()
    probs = []
    if not DATA.exists() or DATA.read_text(encoding='utf-8') != payload(items):
        probs.append('data/lamps.json 与当场构建不一致')
    if not SUMS.exists() or SUMS.read_text(encoding='utf-8') != sums(items):
        probs.append('data/lamps-checksums.json 与当场构建不一致')
    files = sorted(OUT.rglob('*.md')) if OUT.exists() else []
    if len(files) != len(items):
        probs.append('文件数 %d ≠ 灯谜 %d' % (len(files), len(items)))
    for it in items:
        f = OUT / it['category'] / file_name(it)
        if not f.exists() or f.read_text(encoding='utf-8') != md_text(it):
            probs.append('%s 文件缺失或与当场生成不一致' % it['id'])
        if not it['explanation'] or not it['answer'] or len(it['answer']) != it['answer_len']:
            probs.append('%s 解析或谜底异常' % it['id'])
    if probs:
        for p in probs[:12]:
            print('[lamps] CHECK FAIL: ' + p)
        die('灯谜校验失败 %d 处' % len(probs))
    print('[lamps] --check 通过：50 条，谜面/谜底/解析齐备，产物一致')


def selftest():
    ok = [len(L) == 50, len({x[1] for x in L}) == 50,
          all(len(x) == 5 and x[1] and x[2] and x[4] for x in L)]
    if not all(ok):
        die('selftest 失败: %r' % ok)
    print('[lamps] selftest 通过：50 条配额、唯一性及解析非空都试到了')
    return 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    elif '--check' in sys.argv:
        check()
    else:
        build()