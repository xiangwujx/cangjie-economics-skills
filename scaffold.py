# -*- coding: utf-8 -*-
"""经济学与金融卷：仓库脚手架（119 本源稿 -> p001..p119 目录 + 根 README/FRAMEWORK/INDEX）"""
import os, re, json, sys
from pypinyin import lazy_pinyin

SRC = r"E:\吴翔\书籍\哲学书\名著简牍\经济学与金融"
ROOT = r"C:\cj\econ"
ORDER = os.path.join(ROOT, "_order.json")

def slug(title):
    s = "-".join(lazy_pinyin(title))
    s = re.sub(r"[^a-z0-9\-]+", "-", s.lower())
    s = re.sub(r"-+", "-", s).strip("-")
    if len(s) > 28:
        cut = s[:28]
        s = cut[: cut.rfind("-")] if cut.rfind("-") > 8 else cut
    return s.strip("-")

files = json.load(open(ORDER, encoding="utf-8"))
rows, meta = [], []
for i, fn in enumerate(files, 1):
    stem = os.path.splitext(fn)[0]
    stem = re.sub(r"[A-Z@SYLY]{1,3}$", "", stem).strip()
    m = re.search(r"《(.+?)》", stem)
    title = m.group(1).strip() if m else stem.strip()
    author = (stem[: m.start()] if m else "").strip(" ·-—-")
    label = f"{author}《{title}》" if author else f"《{title}》"
    d = f"p{i:03d}-{slug(title)}"
    rows.append((i, label, d))
    meta.append(dict(idx=f"p{i:03d}", dir=d, label=label, author=author, title=title, src=fn))

if "--dry" in sys.argv:
    for r in rows[:12]:
        print(r)
    print("total", len(rows))
    sys.exit()

os.makedirs(os.path.join(ROOT, "books"), exist_ok=True)

readme = ["# 仓颉经济学与金融 Skill 库", "",
          "本仓库按「一册一书」组织：每本书一个 `books/` 目录，内含若干 `skills/<slug>/SKILL.md` 可执行方法论卡，另附书目框架、文本边界与索引。",
          "", "## 规模总表", "", "| # | 书目 | 状态 | 目录 |", "|---|---|---|---|"]
for i, label, d in rows:
    readme.append(f"| {i} | {label} | 待蒸馏 | `books/{d}/` |")
readme += ["", f"共 {len(rows)} 本。底本为 `E:\\吴翔\\书籍\\哲学书\\名著简牍\\经济学与金融\\` 下的解析稿（.md 优先，同名 .md/.docx 取 .md）。", "",
           "## 使用说明", "",
           "- 卡片遵循统一结构：`R`（原著锚点与转述）/`I`（方法论骨架）/`A1`（原著中的应用）/`A2`（触发场景）/`E`（可执行步骤）/`B`（边界），并附 `related_skills` 与审计信息。",
           "- 原著解释与当代操作化严格分开：R 段为解析稿的中文转述，不是逐字引文；现代金融实务的应用须另行标注为迁移。",
           "- 每册索引见该册 `SKILL-INDEX.md`；早期子库见 [SKILL-INDEX.md](SKILL-INDEX.md)。", ""]
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(readme))

framework = """# 仓颉经济学与金融 Skill 库：总体组织原则

## 目标
以经济学与金融原著为基础，提炼可追溯、可执行、可审查、可修正的方法论 Skills。

## 方法纪律
1. 原著解释与当代操作化分开；解析稿的转述不得冒充逐字引文。
2. 每张卡标明文本锚点、触发场景、执行步骤、预期产出与适用边界。
3. 理论模型与其历史语境一并保留：十九世纪的分配论、二十世纪的宏观模型、当代实证方法不得互相替代。
4. 涉及投资、信贷、保险等实务的卡，只给分析框架，不构成投资建议。
5. 允许反例、修正和版本迭代。

## 目录约定
- `books/pNNN-*/skills/cangjie-*/SKILL.md`：原著方法论卡。
- `books/pNNN-*/cross-book/`：跨书比较卡（存在时）。
- 每册 `README.md` 记录底本与版本边界，`BOOKS.md` 记录原书结构，`SKILL-INDEX.md` 为索引。
"""
open(os.path.join(ROOT, "FRAMEWORK.md"), "w", encoding="utf-8", newline="\n").write(framework)

idx = ["# 仓颉经济学与金融 Skill 总索引", "",
       f"共 {len(rows)} 册，按文件名字序编为 p001–p{len(rows):03d}。各册索引随蒸馏进度建立。", ""]
for i, label, d in rows:
    idx.append(f"- **{label}** → [书目索引](books/{d}/SKILL-INDEX.md)")
idx.append("")
open(os.path.join(ROOT, "SKILL-INDEX.md"), "w", encoding="utf-8", newline="\n").write("\n".join(idx))

json.dump(meta, open(os.path.join(ROOT, "tools", "catalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scaffold ok:", len(rows))
