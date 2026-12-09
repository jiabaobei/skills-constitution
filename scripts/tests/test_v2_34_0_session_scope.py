# v2.34.0 自检：第一条补充 D「磁盘存在 ≠ 会话可调用」
# 校验三处必须同时到位（缺一即 FAIL）：
#   ① SKILL.md 补充 D 五条死规则
#   ② 快速注入模板里的限定语
#   ③ pre-hook 注入块「执行要求」第 2 条限定
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SKILL = os.path.join(ROOT, "SKILL.md")
PREHOOK = os.path.join(ROOT, "scripts", "pre-hook.py")

FAILS = []


def check(name, cond, detail=""):
    if not cond:
        FAILS.append("%s%s" % (name, (" :: " + detail) if detail else ""))


skill = open(SKILL, encoding="utf-8").read()

# ① 补充 D 标题与五条死规则关键词
check("补充D标题缺失", "第一条补充 D：磁盘存在 ≠ 会话可调用" in skill)
D_RULES = [
    ("两个集合分开数", "只认会话清单"),
    ("禁止Skill机制调用", "禁止用 Skill 机制调用"),
    ("降级路径", "直接调它的 `scripts/` 或 CLI 入口"),
    ("汇报标明范围", "会话内可调用"),
    ("装了不等于能用", "这轮能用"),
]
for label, kw in D_RULES:
    check("补充D规则缺失[%s]" % label, kw in skill, kw)

# ② 快速注入模板限定语
check("注入模板缺磁盘有≠可调限定", "磁盘有 ≠ 本轮可调" in skill)
check("注入模板版本号未升", "Skills 宪法（Skills Constitution）v2.34.0" in skill)

# ③ 违规判定新增条目
check("违规判定缺v2.34.0条目", "并声称已用（v2.34.0）" in skill)

# ④ pre-hook 执行要求第 2 条限定
ph_src = open(PREHOOK, encoding="utf-8").read()
check("pre-hook执行要求缺限定", "禁止 Skill() 硬调后声称已用" in ph_src)

# ⑤ frontmatter 版本号
check("frontmatter版本号未升", "version: 2.34.0" in skill)

if FAILS:
    print("FAIL v2.34.0 session-scope: %d 项" % len(FAILS))
    for f in FAILS:
        print("  - " + f)
    sys.exit(1)

print("PASS v2.34.0 session-scope: %d/%d 项" % (5 + len(D_RULES), 5 + len(D_RULES)))
