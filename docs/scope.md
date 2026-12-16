# 收录范围契约（scope）

> 本文件是 `tools/validate.py` 第 1 项「收录范围完整性」的**可执行契约**。
> 下表列出的篇目必须全部收录，且框架外不得多收。改篇目必须同步改这张表。
> 增量期可跑 `python tools/validate.py --partial` 跳过本项。

## 分类轴

| 轴 | 取值 |
|---|---|
| **主分类（目录 / `type`）** | 拆字 · 会意 · 谐音 · 增损 · 离合 · 典故 · 象形 · 方位 · 数字 · 当代 |
| 难度（`difficulty`） | 1–5 |
| 谜底轴 | 按 `answer` 字/词索引（`gen-index.py` 生成） |
| 主题轴 | `tags`（动物 / 植物 / 地名 / 成语 / 物品 / 自然现象…） |
| 时代轴（`era`） | 古典（先秦…清）/ 当代 |

## 收录清单（契约）

当前收录 300 篇，覆盖全部 10 个谜种：原有 98 篇古典与公版整理谜，另增 202 篇我方原创自产谜（id `s5-001`–`s5-202`，CC BY 4.0）。每篇均有唯一谜底与完整解析，无近似重复。

| id | 谜种 | 谜底 |
|---|---|---|
| yikou-yao-niuban | 拆字 | 告 |
| shikou-xinsi | 拆字 | 思 |
| qianli-xiangfeng | 拆字 | 重 |
| banqing-banzi | 拆字 | 素 |
| banged-bandu | 拆字 | 讲 |
| ren-zai-cao-mu-zhong | 拆字 | 茶 |
| shikou-zhangkou | 拆字 | 田 |
| yiren-zainei | 拆字 | 肉 |
| yibian-lv-yibian-hong | 拆字 | 秋 |
| yiren-yizhang-kou | 拆字 | 拿 |
| yibian-yu-yibian-yang | 拆字 | 鲜 |
| shangshan-haishui | 拆字 | 汕 |
| rifu-yiri | 拆字 | 昌 |
| chunxiang-lianye-tinqinsheng | 拆字 | 秦 |
| yijian-chuanxin | 会意 | 必 |
| yiye-you-yiye | 会意 | 多 |
| simian-boutu-feng | 会意 | 口 |
| yijia-shiyi-jiukou | 会意 | 吉 |
| shiwutian | 会意 | 胖 |
| yijia-yikou | 会意 | 问 |
| you-tou-wu-wei | 会意 | 鱼 |
| you-mian-wu-kou | 会意 | 镜 |
| waimian-yikou-quan | 会意 | 困 |
| changhe-luori-yuan | 会意 | 旦 |
| bashan-kangding | 会意 | 夯 |
| xiaochuaner-tui-kai-bolang | 会意 | 心 |
| bu-zai-zhuang-ya-xian-zhen-shen | 会意 | 显 |
| gushen-piaoling-jin-haizai | 会意 | 生 |
| si-yuan-gong-jiao-er-she-zhi | 会意 | 忒 |
| zhulan-dashui | 谐音 | 场 |
| waisheng-da-denglong | 谐音 | 照 |
| xiaotongban-doufu | 谐音 | 清 |
| erliang-mianhua | 谐音 | 谈 |
| daguniang-zuo-huajiao | 谐音 | 迎 |
| shiwu-ge-tong | 谐音 | 忍 |
| dajiao-chuan-xiaoxie | 谐音 | 难 |
| kongfuzi-banjia | 谐音 | 书 |
| shangshan-haishan | 增损 | 出 |
| duo-yiban | 增损 | 夕 |
| banbu-chunqiu | 增损 | 香 |
| chunyumianmian-qidu-su | 增损 | 一 |
| yiren-tiao-liang-xiaoren | 增损 | 夹 |
| shi'er-dian | 增损 | 斗 |
| shiba-kou | 增损 | 杏 |
| yibian-shui-yibian-huo | 增损 | 灭 |
| yishang-yixia | 增损 | 卡 |
| ermu-cheng-lin | 增损 | 林 |
| zuigai-zhanshou | 增损 | 非 |
| youmeiyou-shangbian | 增损 | 月 |
| zixiao-hao-jiejian | 增损 | 省 |
| houtou-yincang-bujianle | 增损 | 侯 |
| liangdian-zhongjian-yigeren | 增损 | 火 |
| luori-zai-liangou | 增损 | 电 |
| xuri-dongsheng | 增损 | 九 |
| guizhou-jin-tengfei | 增损 | 黑 |
| shuidiao-getou | 增损 | 河 |
| youli-jixi | 增损 | 鸟 |
| chengchi-ban-canpo | 增损 | 地 |
| shizai-gaige-jiuguo-gai | 增损 | 早 |
| cizi-yongxin-fang-wude | 增损 | 五 |
| ernv-shuangquan | 增损 | 好 |
| jianshui-zhongri-liu | 增损 | 门 |
| wangyou-zoudian | 增损 | 王 |
| renren-douyou-xiongxin | 增损 | 众 |
| ershiriyi-you-jinqian | 增损 | 错 |
| lingzhan-xinzi-lie-qianmao | 增损 | 茄 |
| yifu-zhongjian-youge-dong | 增损 | 哀 |
| sanxing-cuoluo-ying-tianya | 增损 | 六 |
| baotou-xiaxuele | 增损 | 雹 |
| ciren-zhuanggan-dangguanle | 增损 | 仕 |
| zhi-cha-bazi-weixie | 增损 | 嗟 |
| shaoshidui-duiqi-piaoyang | 增损 | 从 |
| dì-er-ci-jiànmiàn | 增损 | 观 |
| tianli-paodao-tianwai | 增损 | 叶 |
| dayu-luo-zai-hengshang | 增损 | 雪 |
| housheng-xiaozi | 增损 | 孙 |
| youde-shifen | 增损 | 对 |
| yishi-tongren-liu-guan-zhang | 增损 | 仨 |
| tianzhong-bujian-ren | 增损 | 囚 |
| erren-yuzhong-cang | 增损 | 两 |
| youxin-ru-men-nan-touqi | 增损 | 闷 |
| erren-xiangfeng-chuan-fuyin | 增损 | 夫 |
| bantui-banjiu | 离合 | 掠 |
| sanguo-qimen | 典故 | 不 |
| simazhao-zhixin | 典故 | 腹 |
| yidian-yiheng-chang | 象形 | 府 |
| yilun-wanyue | 象形 | 夕 |
| taiyang-gua-zai-shushao | 象形 | 杲 |
| taiyang-luo-zai-shushao | 象形 | 杳 |
| riyue-hebi | 象形 | 明 |
| shangxia-xianglian | 方位 | 卡 |
| jiushijiu | 数字 | 百 |
| qishier-xiaoshi | 数字 | 晶 |
| shi'er-ge-yue | 数字 | 年 |
| bashiba | 数字 | 米 |
| sansan-ri | 数字 | 晶 |
| yibian-yiban | 数字 | 秋 |
| renyan-chengxin | 当代 | 信 |
| s5-001 | 拆字 | 高 |
| s5-002 | 拆字 | 仙 |
| s5-003 | 拆字 | 好 |
| s5-004 | 拆字 | 明 |
| s5-005 | 拆字 | 苗 |
| s5-006 | 拆字 | 江 |
| s5-007 | 拆字 | 灯 |
| s5-008 | 拆字 | 诗 |
| s5-009 | 拆字 | 忍 |
| s5-010 | 拆字 | 问 |
| s5-011 | 拆字 | 闪 |
| s5-012 | 拆字 | 因 |
| s5-013 | 拆字 | 休 |
| s5-014 | 拆字 | 林 |
| s5-015 | 拆字 | 森 |
| s5-016 | 拆字 | 昌 |
| s5-017 | 拆字 | 明 |
| s5-018 | 拆字 | 安 |
| s5-019 | 拆字 | 宝 |
| s5-020 | 拆字 | 雷 |
| s5-021 | 拆字 | 雪 |
| s5-022 | 拆字 | 出 |
| s5-023 | 拆字 | 秋 |
| s5-024 | 拆字 | 种 |
| s5-025 | 拆字 | 粥 |
| s5-026 | 拆字 | 笃 |
| s5-027 | 拆字 | 等 |
| s5-028 | 拆字 | 草 |
| s5-029 | 拆字 | 花 |
| s5-030 | 拆字 | 芯 |
| s5-031 | 拆字 | 泵 |
| s5-032 | 拆字 | 清 |
| s5-033 | 拆字 | 铜 |
| s5-034 | 拆字 | 钟 |
| s5-035 | 拆字 | 柏 |
| s5-036 | 拆字 | 桥 |
| s5-037 | 拆字 | 材 |
| s5-038 | 拆字 | 相 |
| s5-039 | 拆字 | 泪 |
| s5-040 | 拆字 | 分 |
| s5-041 | 拆字 | 召 |
| s5-042 | 拆字 | 囚 |
| s5-043 | 拆字 | 扣 |
| s5-044 | 拆字 | 吐 |
| s5-045 | 拆字 | 许 |
| s5-046 | 拆字 | 语 |
| s5-047 | 拆字 | 贪 |
| s5-048 | 拆字 | 贴 |
| s5-049 | 拆字 | 运 |
| s5-050 | 拆字 | 进 |
| s5-051 | 会意 | 咬 |
| s5-052 | 会意 | 旦 |
| s5-053 | 会意 | 杳 |
| s5-054 | 会意 | 杲 |
| s5-055 | 会意 | 苗 |
| s5-056 | 会意 | 休 |
| s5-057 | 会意 | 奉 |
| s5-058 | 会意 | 步 |
| s5-059 | 会意 | 北 |
| s5-060 | 会意 | 奻 |
| s5-061 | 会意 | 众 |
| s5-062 | 会意 | 休 |
| s5-063 | 会意 | 香 |
| s5-064 | 会意 | 灭 |
| s5-065 | 会意 | 囚 |
| s5-066 | 会意 | 泪 |
| s5-067 | 会意 | 忍 |
| s5-068 | 会意 | 悟 |
| s5-069 | 会意 | 举 |
| s5-070 | 会意 | 窥 |
| s5-071 | 会意 | 拜 |
| s5-072 | 会意 | 宿 |
| s5-073 | 会意 | 甘 |
| s5-074 | 会意 | 甜 |
| s5-075 | 会意 | 闻 |
| s5-076 | 会意 | 暗 |
| s5-077 | 会意 | 烤 |
| s5-078 | 会意 | 牧 |
| s5-079 | 会意 | 拔 |
| s5-080 | 会意 | 伞 |
| s5-081 | 增损 | 太 |
| s5-082 | 增损 | 天 |
| s5-083 | 增损 | 未 |
| s5-084 | 增损 | 末 |
| s5-085 | 增损 | 旦 |
| s5-086 | 增损 | 日 |
| s5-087 | 增损 | 百 |
| s5-088 | 增损 | 泊 |
| s5-089 | 增损 | 池 |
| s5-090 | 增损 | 驰 |
| s5-091 | 增损 | 他 |
| s5-092 | 增损 | 清 |
| s5-093 | 增损 | 晴 |
| s5-094 | 增损 | 睛 |
| s5-095 | 增损 | 请 |
| s5-096 | 增损 | 情 |
| s5-097 | 增损 | 泡 |
| s5-098 | 增损 | 饱 |
| s5-099 | 增损 | 跑 |
| s5-100 | 增损 | 抱 |
| s5-101 | 增损 | 灯 |
| s5-102 | 增损 | 盯 |
| s5-103 | 增损 | 钉 |
| s5-104 | 增损 | 订 |
| s5-105 | 增损 | 注 |
| s5-106 | 增损 | 住 |
| s5-107 | 增损 | 柱 |
| s5-108 | 增损 | 炷 |
| s5-109 | 增损 | 桥 |
| s5-110 | 增损 | 骄 |
| s5-111 | 增损 | 娇 |
| s5-112 | 增损 | 时 |
| s5-113 | 增损 | 侍 |
| s5-114 | 增损 | 诗 |
| s5-115 | 增损 | 彩 |
| s5-116 | 增损 | 波 |
| s5-117 | 增损 | 坡 |
| s5-118 | 增损 | 疲 |
| s5-119 | 增损 | 海 |
| s5-120 | 增损 | 梅 |
| s5-121 | 增损 | 侮 |
| s5-122 | 增损 | 想 |
| s5-123 | 增损 | 像 |
| s5-124 | 增损 | 本 |
| s5-125 | 增损 | 诚 |
| s5-126 | 会意 | 从 |
| s5-127 | 会意 | 众 |
| s5-128 | 会意 | 友 |
| s5-129 | 会意 | 受 |
| s5-130 | 会意 | 根 |
| s5-131 | 会意 | 晒 |
| s5-132 | 会意 | 朗 |
| s5-133 | 会意 | 飘 |
| s5-134 | 会意 | 润 |
| s5-135 | 会意 | 春 |
| s5-136 | 会意 | 夏 |
| s5-137 | 会意 | 秋 |
| s5-138 | 会意 | 冬 |
| s5-139 | 会意 | 东 |
| s5-140 | 会意 | 西 |
| s5-141 | 会意 | 行 |
| s5-142 | 会意 | 午 |
| s5-143 | 会意 | 导 |
| s5-144 | 会意 | 量 |
| s5-145 | 会意 | 忠 |
| s5-146 | 会意 | 坐 |
| s5-147 | 拆字 | 会 |
| s5-148 | 拆字 | 回 |
| s5-149 | 拆字 | 吕 |
| s5-150 | 拆字 | 品 |
| s5-151 | 拆字 | 闯 |
| s5-152 | 拆字 | 间 |
| s5-153 | 拆字 | 家 |
| s5-154 | 拆字 | 思 |
| s5-155 | 拆字 | 和 |
| s5-156 | 拆字 | 鸣 |
| s5-157 | 拆字 | 胡 |
| s5-158 | 拆字 | 法 |
| s5-159 | 拆字 | 河 |
| s5-160 | 拆字 | 岭 |
| s5-161 | 拆字 | 机 |
| s5-162 | 拆字 | 桃 |
| s5-163 | 拆字 | 烧 |
| s5-164 | 拆字 | 炒 |
| s5-165 | 拆字 | 吃 |
| s5-166 | 拆字 | 如 |
| s5-167 | 拆字 | 姐 |
| s5-168 | 拆字 | 妈 |
| s5-169 | 拆字 | 课 |
| s5-170 | 拆字 | 谢 |
| s5-171 | 拆字 | 们 |
| s5-172 | 拆字 | 什 |
| s5-173 | 拆字 | 阳 |
| s5-174 | 拆字 | 洋 |
| s5-175 | 拆字 | 洗 |
| s5-176 | 拆字 | 打 |
| s5-177 | 拆字 | 把 |
| s5-178 | 拆字 | 转 |
| s5-179 | 拆字 | 骑 |
| s5-180 | 拆字 | 虹 |
| s5-181 | 拆字 | 蝴 |
| s5-182 | 拆字 | 鞋 |
| s5-183 | 拆字 | 饿 |
| s5-184 | 拆字 | 馆 |
| s5-185 | 拆字 | 初 |
| s5-186 | 拆字 | 过 |
| s5-187 | 拆字 | 远 |
| s5-188 | 拆字 | 运 |
| s5-189 | 数字 | 克 |
| s5-190 | 数字 | 旭 |
| s5-191 | 数字 | 王 |
| s5-192 | 数字 | 白 |
| s5-193 | 数字 | 昌 |
| s5-194 | 数字 | 日 |
| s5-195 | 增损 | 苗 |
| s5-196 | 会意 | 会 |
| s5-197 | 拆字 | 问 |
| s5-198 | 拆字 | 出 |
| s5-199 | 拆字 | 晒 |
| s5-200 | 拆字 | 告 |
| s5-201 | 会意 | 羔 |
| s5-202 | 会意 | 香 |

## 来源与「最完整」的边界

- **S1 古典谜书（公版）**：《文虎联珠集》(明)、《文虎偶存》、《玉荷隐语》、《字謎大全》(清) 等，及民间歇后语。
- **S2 网络开放收藏**：如 daizhige 集藏·谜语/文虎 等开源谜集，交叉比对补漏。
- **S3 CC-Riddle 汉字谜语数据集**（HuggingFace）：校验谜底一致性、补当代高质谜。
- **S4 当代高质量字谜**：来源确证或已授权，署名 + cc-by-4.0。
- **S5 商业站点**：仅比对用字，不复制。

「收录最完整」= S1 所列古典谜书里**谜底无歧义、可给出完整解析**的字谜全部收录；
S3 里符合质量门槛的当代谜补入。达不到门槛的宁可不收（见 `quality.md`）。

### 谜种现状的诚实口径（2026-10-19）

- **离合（1）/ 方位（1）/ 典故（2）已收尽**：S1/S2/S3 三条来源线扫完，公版可核的
  就这几篇；这不是缺失，是矿的边界。有新公版来源再扩，不硬凑。
- **拆解数据（structure）覆盖 61 / 98**：拆字 11/14、会意 7/15、增损 43/45。
  未标注的 37 篇：纯会意/象形类（如 显/生/鱼/镜）没有部件可拆，硬造拆解就是编数据；
  另有拆字 3 篇（肉——近形歧义、告/素——部件字 ⺧/龶 字体覆盖风险）与增损 2 篇
  （六——纯算术、两——解析部件账不齐）如实跳过；它们照常走打字玩法。

## 里程碑对照

- **M1**：12 篇种子，骨架与工具链全绿。
- **M2**：已扩到 48 篇，覆盖全部 10 个谜种（谐音类已从 0 补齐到 8）；继续系统性扫 S1/S3，本表随篇目同步更新。
