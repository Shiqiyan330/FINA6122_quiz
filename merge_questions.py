#!/usr/bin/env python3
"""
FINA6122 题库合并 / 同步工具（与网页端校验规则一致）
  python merge_questions.py                  导入 question_bank/ 下所有 *.json → 合并进 quiz_database.json → 重新生成 quiz_data.js
  python merge_questions.py a.json b.json    只导入指定批次文件
新批次请放进 question_bank/（建议命名 ch01-equity-valuation.json 等），重复运行是安全的：重复 id 自动跳过；
不合法的题目会打印原因并跳过，不会写入题库。批次里的 coverage 等额外字段会被忽略。
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB, JS = HERE / "quiz_database.json", HERE / "quiz_data.js"
NOTES_JS = HERE / "notes_data.js"
BANK = HERE / "question_bank"
TYPES, DIFFS = {"single", "multi", "tf"}, {"easy", "medium", "hard"}
NOTE_SPECS = [
    ("readme", "README.md", "📋 总览与考务", "hw01"),
    ("01", "notes/ipo-pb-and-ddm.md", "01. IPO 与 DDM 推导", "wb01"),
    ("02", "notes/equity-valuation.md", "02. 股票估值与治理", "ch01"),
    ("03", "notes/fx-and-bop.md", "03. 外汇与国际收支", "ch02"),
    ("04", "notes/commodities-and-forwards.md", "04. 商品与远期定价", "ch03"),
    ("hw", "notes/homework-ch03-ch09.md", "HW. 【必看】作业精解", "hw01"),
    ("05", "notes/futures-options-and-digital-assets.md", "05. 【拓展/不考】期权期货", "ch04"),
]


def check(q, chapter_ids):
    """返回 (题目, None) 或 (None, 错误信息)。"""
    qid = str(q.get("id", "")).strip()
    if not qid:
        return None, "存在缺少 id 的题目"
    errs, t = [], q.get("type", "single")
    if t not in TYPES:
        errs.append("type 非法")
    if not isinstance(q.get("question"), str) or not q["question"].strip():
        errs.append("question 为空")
    opts = q.get("options") if isinstance(q.get("options"), list) else []
    if not 2 <= len(opts) <= 6 or any(not str(o).strip() for o in opts):
        errs.append("options 需为 2-6 个非空字符串")
    if t == "tf" and len(opts) != 2:
        errs.append("tf 题必须正好 2 个选项")
    ans = q.get("answer")
    if (not isinstance(ans, list) or not ans or len(set(ans)) != len(ans)
            or any(isinstance(a, bool) or not isinstance(a, int) or not 0 <= a < len(opts) for a in ans)):
        errs.append("answer 下标越界或重复")
    elif t != "multi" and len(ans) != 1:
        errs.append("单选/判断题只能有 1 个答案")
    elif t == "multi" and len(ans) < 1:
        errs.append("不定项选择题至少 1 个答案")
    if str(q.get("chapter")) not in chapter_ids:
        errs.append(f'chapter "{q.get("chapter")}" 未定义')
    if errs:
        return None, f"[{qid}] " + "；".join(errs)
    q = {**q, "id": qid, "type": t, "answer": sorted(ans)}
    if q.get("hint"):
        q["hint"] = str(q["hint"]).strip()
    if q.get("difficulty") not in DIFFS:
        q["difficulty"] = "medium"
    return q, None


def main(paths):
    if DB.exists():
        db = json.loads(DB.read_text(encoding="utf-8"))
    else:
        db = {
            "schemaVersion": 3,
            "title": "FINA6122 金融市场与工具 苏格拉底刷题题库",
            "chapters": [],
            "questions": [],
        }
    chapter_ids = {c["id"] for c in db["chapters"]}
    ids = {q["id"] for q in db["questions"]}

    for p in paths:
        batch = json.loads(Path(p).read_text(encoding="utf-8"))
        for c in batch.get("chapters", []):
            if c.get("id") and c["id"] not in chapter_ids:
                db["chapters"].append({"id": c["id"], "title": c.get("title", c["id"])})
                chapter_ids.add(c["id"])
        added, skipped, errors = 0, 0, []
        for raw in batch.get("questions", []):
            q, err = check(raw, chapter_ids)
            if err:
                errors.append(err)
            elif q["id"] in ids:
                skipped += 1
            else:
                db["questions"].append(q)
                ids.add(q["id"])
                added += 1
        print(f"{Path(p).name}: 新增 {added}，重复跳过 {skipped}，校验失败 {len(errors)}")
        for e in errors:
            print("   ", e)

    bad = [err for q in db["questions"] if (err := check(q, chapter_ids)[1])]
    if bad:
        print(f"⚠️ 现有题库中 {len(bad)} 题不合法（网页会跳过它们）：", *bad, sep="\n    ")

    db["chapters"].sort(key=lambda c: c["id"])
    db["questions"].sort(key=lambda q: (q["chapter"], q["id"]))
    if paths:
        DB.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")
    JS.write_text("// 自动生成，请勿手改：编辑 quiz_database.json 后运行 python merge_questions.py\n"
                  "window.QUIZ_DATA = " + json.dumps(db, ensure_ascii=False, indent=2) + ";\n",
                  encoding="utf-8")
    print(f"题库共 {len(db['questions'])} 题，已同步到 {JS.name}")
    build_notes_js()


def build_notes_js():
    notes = []
    for nid, rel, title, qch in NOTE_SPECS:
        p = HERE / rel
        if p.exists():
            notes.append({
                "id": nid,
                "file": rel,
                "title": title,
                "quizChapter": qch,
                "content": p.read_text(encoding="utf-8"),
            })
    NOTES_JS.write_text(
        "// 自动生成，请勿手改：编辑 notes/*.md 后运行 python merge_questions.py\n"
        "window.NOTES_DATA = " + json.dumps(notes, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(f"笔记共 {len(notes)} 篇，已同步到 {NOTES_JS.name}")


if __name__ == "__main__":
    main(sys.argv[1:] or sorted(str(p) for p in BANK.glob("*.json")))
