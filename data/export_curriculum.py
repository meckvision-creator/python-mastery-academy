# -*- coding: utf-8 -*-
"""Exports the complete 30-Day Python Mastery Academy curriculum into static/data/curriculum.json."""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
OUT_DIR = os.path.join(ROOT_DIR, "static", "data")
os.makedirs(OUT_DIR, exist_ok=True)

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from days_01_10 import DAYS_01_10
from days_11_20 import DAYS_11_20
from days_21_30 import DAYS_21_30
from leetcode_30 import THINKING_GUIDE, LEETCODE_30, PATTERN_QUIZ
from patterns_40 import PATTERN_CATEGORIES, PATTERNS_40

SECTIONS = [
    {
        "id": "basics",
        "num": 1,
        "icon": "🧱",
        "title_ar": "الأساسيات والمتغيرات والشروط",
        "subtitle_ar": "الأيام 1–6 • print • المتغيرات • input • المنطق • if • النصوص",
        "days": [1, 2, 3, 4, 5, 6],
    },
    {
        "id": "flow_funcs",
        "num": 2,
        "icon": "⚙️",
        "title_ar": "الحلقات والدوال",
        "subtitle_ar": "الأيام 7–11 • for • while • def • *args/**kwargs • lambda • Recursion",
        "days": [7, 8, 9, 10, 11],
    },
    {
        "id": "data_structures",
        "num": 3,
        "icon": "📦",
        "title_ar": "هياكل البيانات والخوارزميات",
        "subtitle_ar": "الأيام 12–16 • Lists • Tuples • Sets • Dicts • Comprehensions • Two Sum",
        "days": [12, 13, 14, 15, 16],
    },
    {
        "id": "files_errors",
        "num": 4,
        "icon": "🛡️",
        "title_ar": "الأخطاء والملفات والـ JSON والوحدات",
        "subtitle_ar": "الأيام 17–20 • try/except • TXT/CSV • JSON/Regex • import/pip/venv",
        "days": [17, 18, 19, 20],
    },
    {
        "id": "oop",
        "num": 5,
        "icon": "🏭",
        "title_ar": "البرمجة كائنية التوجه (OOP)",
        "subtitle_ar": "الأيام 21–24 • class/__init__ • @property • الوراثة • Dunder & @dataclass",
        "days": [21, 22, 23, 24],
    },
    {
        "id": "advanced",
        "num": 6,
        "icon": "🚀",
        "title_ar": "بايثون المتقدمة والاحتراف",
        "subtitle_ar": "الأيام 25–30 • Generators • Decorators • Type Hints • Async • Testing • CRM",
        "days": [25, 26, 27, 28, 29, 30],
    },
]

CHEAT_SHEET = [
    {"cat": "الأساسيات", "cmd": 'print(f"Hi {name}")', "desc": "طباعة نص منسّق مع المتغيرات"},
    {"cat": "الأساسيات", "cmd": "int('42') / float('3.5') / str(9)", "desc": "تحويل أنواع البيانات"},
    {"cat": "الأساسيات", "cmd": "7 // 2 == 3 | 7 % 2 == 1 | 2 ** 3 == 8", "desc": "قسمة صحيحة، باقي القسمة، والأس"},
    {"cat": "النصوص", "cmd": "s[::-1] | s.strip().lower().split(',')", "desc": "عكس النص، تنظيف المسافات، وتقسيمه"},
    {"cat": "الحلقات", "cmd": "for i, v in enumerate(items, 1):", "desc": "التكرار مع الحصول على رقم الترتيب والعنصر"},
    {"cat": "الدوال", "cmd": "def f(a, b=10, *args, **kwargs):", "desc": "دالة بمعامل افتراضي ومدخلات غير محدودة"},
    {"cat": "هياكل البيانات", "cmd": "[x*2 for x in nums if x > 0]", "desc": "List Comprehension مختصرة وسريعة"},
    {"cat": "هياكل البيانات", "cmd": "d.get('key', 0) | d.items()", "desc": "قراءة آمنة من القاموس والتكرار على أزواجه"},
    {"cat": "هياكل البيانات", "cmd": "set(list_a) & set(list_b)", "desc": "إزالة التكرار وإيجاد العناصر المشتركة"},
    {"cat": "الملفات والأخطاء", "cmd": "with open('f.txt', 'r', encoding='utf-8') as f:", "desc": "فتح ملف بأمان وإغلاقه تلقائياً"},
    {"cat": "الملفات والأخطاء", "cmd": "try: ... except ValueError as e:", "desc": "التقاط الأخطاء دون انهيار البرنامج"},
    {"cat": "OOP", "cmd": "class Child(Parent): super().__init__()", "desc": "الوراثة واستدعاء تهيئة الكلاس الأب"},
    {"cat": "OOP", "cmd": "@dataclass / @property", "desc": "اختصار كلاسات البيانات وحماية الخصائص"},
    {"cat": "المتقدم", "cmd": "yield item / @decorator / async def", "desc": "المولّدات، المزخرفات، والبرمجة غير المتزامنة"},
]


def main() -> None:
    all_days = DAYS_01_10 + DAYS_11_20 + DAYS_21_30
    assert len(all_days) == 30, f"Expected 30 days, got {len(all_days)}"
    all_problems = []
    total_quiz_q = 0
    for d in all_days:
        total_quiz_q += len(d["quiz"])
        for p in d["problems"]:
            all_problems.append({**p, "day": d["day"], "section": d["section"]})

    payload = {
        "sections": SECTIONS,
        "days": all_days,
        "problems": all_problems,
        "cheat_sheet": CHEAT_SHEET,
        "leetcode": {
            "guide": THINKING_GUIDE,
            "problems": LEETCODE_30,
            "pattern_quiz": PATTERN_QUIZ,
            "pattern_categories": PATTERN_CATEGORIES,
            "patterns_40": PATTERNS_40,
        },
        "stats": {
            "total_days": len(all_days),
            "total_problems": len(all_problems),
            "total_quiz_questions": total_quiz_q,
            "total_leetcode": len(LEETCODE_30),
            "total_patterns": len(PATTERNS_40),
        },
    }

    out_path = os.path.join(OUT_DIR, "curriculum.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print(
        f"Exported curriculum.json ({os.path.getsize(out_path):,} bytes): "
        f"{len(all_days)} days, {len(all_problems)} solved problems, {total_quiz_q} quiz questions!"
    )


if __name__ == "__main__":
    main()
