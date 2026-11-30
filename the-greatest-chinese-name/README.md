# TheGreatestChineseName

全能中文宝宝命名与姓名评分 skill：先问询、再按六维组合取名、100 分制评分、引导官方重名查询。

## 结构

```
the-greatest-chinese-name/
├── SKILL.md                       # 主流程（六阶段）
├── README.md
├── references/
│   ├── intake.md                  # 问询建档清单
│   ├── dimensions.md              # 六大命名维度方法论（博主方法论炼化）
│   ├── web-precheck.md            # 搜索引擎前置粗筛（名人/常见度，官方查重前）
│   ├── scoring.md                 # 100 分制动态权重评分体系
│   ├── name-check.md              # 公安部重名查询/规范汉字校验操作指南
│   └── pitfalls.md                # 七类红线避雷清单
├── templates/
│   └── report-template.md         # 命名报告交付模板
└── scripts/
    ├── name_audit.py              # 候选名机械预检（多音字/网红字/生僻字/声调）
    └── requirements.txt
```

## 命名漏斗

机械红线（name_audit.py）→ **搜索引擎粗筛（web-precheck.md，零成本发现名人撞名）** → 100 分制评分 → 公安部官方查重（精确数字，实名额度）。

## 与同类 skill 的差异

- 相对 `baby-name`（纯八字路线）：本 skill 把星座、族谱、古文、音形义、时代特征做成**可勾选组合**，八字只是可选维度之一。
- 相对 `chinese-naming`（通用取名助手）：本 skill 增加**动态权重评分**与**官方重名查询闭环**。

## 脚本依赖

`name_audit.py` 无第三方依赖即可运行基础检查（多音字/网红字/生僻字）；安装 pypinyin 后启用拼音与声调检查：

```bash
pip3 install -r scripts/requirements.txt
```

脚本同时支持本地 vendor 方式：将依赖装到 `scripts/vendor/` 后会自动加载，无需全局安装。

## 合规声明

命理内容仅作传统文化参考，不承诺改运；重名数据只采信官方渠道实测结果；不代填实名身份信息。
