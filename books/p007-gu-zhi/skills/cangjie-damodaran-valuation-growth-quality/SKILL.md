---
name: cangjie-damodaran-valuation-growth-quality
description: |
  当增长本身被当作价值时使用：质量核——增长率等于再投资率乘资本回报率，只有 ROC 超过资本成本的增长才创造价值；判据是「一条再投资率＋一条 ROC 与 WACC 比较」。不适用于靠并购或会计口径制造的增长，那时须先还原真实投入。英文触发：quality of growth.
source_book: 阿斯瓦斯·达摩达兰《估值》
source_chapter: 第6章；二·2.2；七·7.1
tags: [damodaran, valuation, growth, roc, cangjie]
related_skills: [cangjie-damodaran-valuation-terminal, cangjie-damodaran-valuation-cash-not-profit, cangjie-damodaran-valuation-intangible]
---

# 增长不免费：g = 再投资率 × ROC

## R — 原著锚点 / 转述

解析稿把「增长不是免费的」列为核心论点，并把再投资率与资本回报率的关系置于增长估值的核心：g = 再投资率 × ROC；增长的价值不取决于增长本身，而取决于增长是否创造价值（ROC 是否超过资本成本）——这为「烧钱换增长」提供了价值审判标准。第6章同时警告「规模越大增速必然放缓」的重力定律，终值占比过高是估值造假重灾区（第6章）。

— 以上为解析稿对应章节的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

烧钱换来的增长，可能是负价值。

## A1 — 原著中的应用

解析稿以高增长科技公司示增长与再投资纠缠、期权价值的处理（第6章）。

## A2 — 触发场景

一家公司营收翻倍但自由现金流为负；或项目「先扩规模后谈利润」。

## E — 可执行步骤

1. 算出再投资率：净资本开支加营运资本增加，除以税后经营利润
2. 估 ROC：税后经营利润除以投入资本
3. 取资本成本（WACC），比较 ROC 与之高低
4. 若 ROC 低于 WACC，测算每一元增长的毁灭量
5. 把增长分为创造价值与毁灭价值两段，分别贴现
6. 给出结论：增长该被鼓励、该被约束，还是该停止

**预期产出**：一张再投资率—ROC—WACC 三联表＋一句增长质量判定。

**判停条件**：若投入资本被会计严重扭曲（无形密集企业），先做资本化重估再计算。

## B — 边界

解析稿记录批评：ROC 的分母受会计计量扭曲；本卡在无形密集行业须先按 cangjie-damodaran-valuation-intangible 处理。本卡不构成投资建议。

### 使用纪律

- R 段为第6章与核心论点的转述。
- 三个数须同时给出。
- 结论须区分创造与毁灭两段。

## 相关 Skills

- `cangjie-damodaran-valuation-terminal`
- `cangjie-damodaran-valuation-cash-not-profit`
- `cangjie-damodaran-valuation-intangible`

## 审计信息

- **V1 来源定位**：解析稿 第6章；二·2.2；七·7.1；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、编号步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著论证、解析稿评价与当代迁移应用。
- **底本**：阿斯瓦斯·达摩达兰《估值》（解析稿：阿斯瓦斯·达摩达兰《估值》.md）
- **蒸馏日期**：2026-12-24
