#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/riddles.json 与 data/lamps.json 生成 PROVENANCE.md 汇总台账。"""

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RIDDLES = json.loads((ROOT / 'data' / 'riddles.json').read_text(encoding='utf-8'))['riddles']
LAMPS = json.loads((ROOT / 'data' / 'lamps.json').read_text(encoding='utf-8'))['items']

src_counts = Counter(x['source'] for x in RIDDLES)
lic_counts = Counter(x['license'] for x in RIDDLES)


def cnt(code):
    return sum(1 for x in RIDDLES if code in str(x['source']).split('+'))


def esc(s):
    return str(s).replace('|', '\\|').replace('\n', ' ').strip()


lines = []
a = lines.append
a('# 来源与版权台账')
a('')
a('> 最后核对：2026-12-17。逐条来源同时保存在 `riddles/**/*.md`、`lamp/**/*.md` 的 frontmatter')
a('> 与 `data/riddles.json`、`data/lamps.json` 中；本文件是按机读数据生成的汇总台账，')
a('> 可用 `python tools/gen-provenance.py` 重新生成本表。')
a('')
a('## 版权状态总览')
a('')
a(f'- **字谜 {len(RIDDLES)} 篇**：原文公有领域 {lic_counts.get("public-domain", 0)} 篇；')
a(f'  我方原创当代谜 {lic_counts.get("cc-by-4.0", 0)} 篇（CC BY 4.0）。')
a(f'- **灯谜 {len(LAMPS)} 条**：全部为我方原创（CC BY 4.0），不依赖外部灯谜文本。')
a('- 无论原文是否已进入公有领域，本站自撰的注释、解析、选篇与分类编排均采用 **CC BY 4.0**；')
a('  引用时要署名「来源：chinese-character-riddle / 丢词大作战」，并注明是否修改、附许可链接。')
a('- 仍在著作权保护期内、来源未确认的当代作品一律不收录原文。')
a('')
a('### 来源代号')
a('')
a('| 代号 | 来源 | 本仓用途 | 许可 | 涉及篇数 |')
a('|---|---|---|---|---:|')
a(f'| S1 | 古典谜书（《文虎联珠集》《文虎偶存》《玉荷隐语》《字謎大全》等）与古典灯谜古籍 | 古典谜面、谜底与典故依据 | 公有领域（逐篇核验；含徐枕亚《文虎偶存》1 篇，1889–1937） | {cnt("S1")} |')
a(f'| S2 | 开放收藏（daizhige 集藏·谜语/文虎等） | 交叉比对、补漏 | 公版整理 | {cnt("S2")} |')
a(f'| S3 | CC-Riddle 汉字谜语数据集（HuggingFace） | 校验谜底一致性、补公版整理谜 | 公版整理 | {cnt("S3")} |')
a(f'| S4 | 我方原创当代字谜（s5 批 `s5-001`–`s5-202` 及早期 1 条，共 203 条） | 直接收录 | CC BY 4.0 | {cnt("S4")} |')
a('| S5 | 商业站点 | 仅比对用字，不复制 | 版权 | 0 |')
a(f'| S6 | 我方原创当代字谜（s6 批 `s6-001`–`s6-200`，共 200 条） | 直接收录 | CC BY 4.0 | {cnt("S6")} |')
a(f'| S7 | 我方原创拆字谜（s7 批 `s7-001`–`s7-500`，按 cjkvi-ids 部件拆分整理） | 直接收录 | CC BY 4.0 | {cnt("S7")} |')
a(f'| 自产 | 灯谜 {len(LAMPS)} 条（`tools/lamps.py` + `lamp_extra.py`） | 灯谜专题 | CC BY 4.0 | {len(LAMPS)} |')
a('')
a('说明：`source` 字段中的 `S1+S3`、`S1+S2` 表示两份来源交叉核对；公有领域判定逐篇记在')
a('每条 frontmatter 的 `author`、`era`、`license`、`copyright` 字段，`tools/validate.py` 第 8 项强制校验。')
a('')
a('## 字谜逐篇台账（%d 篇）' % len(RIDDLES) + '')
a('')
a('| id | 谜面 | 谜底 | 谜种 | 来源 | 作者 / 年代 | 原文版权 |')
a('|---|---|---|---|---|---|---|')
for x in RIDDLES:
    a(f'| {esc(x["id"])} | {esc(x["title"])} | {esc(x["answer"])} | {esc(x["type"])} | {esc(x["source"])} | {esc(x.get("author", "佚名"))} / {esc(x.get("era", ""))} | {esc(x["license"])} |')
a('')
a('## 灯谜逐条台账（%d 条）' % len(LAMPS) + '')
a('')
a('| id | 谜面 | 谜底 | 类别 | 难度 | 作者 | 许可 |')
a('|---|---|---|---|---:|---|---|')
for x in LAMPS:
    a(f'| {esc(x["id"])} | {esc(x["title"])} | {esc(x["answer"])} | {esc(x["category"])} | {esc(x["difficulty"])} | {esc(x.get("author", "丢词大作战"))} | {esc(x["license"])} |')
a('')
a('## 使用与纠错')
a('')
a('本仓内容按 `LICENSE` 分层授权：公有领域原文可自由使用；我方原创谜、注释、解析与编排为 CC BY 4.0；')
a('`tools/` 脚本为 MIT。发现来源或权利疑点时，请联系 **hi@diuci.com**，写明具体篇目与依据；')
a('核实后会更正、下架、补充授权或保留处理记录。')
a('')

(ROOT / 'PROVENANCE.md').write_text('\n'.join(lines), encoding='utf-8', newline='\n')
print('PROVENANCE.md written:', len(RIDDLES), 'riddles,', len(LAMPS), 'lamps')