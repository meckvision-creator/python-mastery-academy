# -*- coding: utf-8 -*-
"""Days 1 to 10 in natural Egyptian Arabic slang with Egyptian everyday examples."""

DAYS_01_10 = [
    {
        "day": 1,
        "section": "basics",
        "icon": "🚀",
        "title_ar": "يعني إيه برمجة أصلاً؟ وأول كود ليك بـ print()",
        "title_en": "Intro to Python, print() & Comments",
        "duration_min": 25,
        "story_analogy": "تخيّل إن الكمبيوتر ده «روبوت شاطر ومطيع جداً بس مش بيفهم غير الكلام الواضح بالترتيب». لغة بايثون هي اللغة السهلة اللي بتكلمه بيها! أمر print() عامل زي «ميكروفون»: أي حاجة تحطها جواه بتطلع على الشاشة فوراً. أما التعليقات (#) فدي زي «ورقة ملاحظات» بتكتبها لنفسك، والروبوت بيطنّشها خالص.",
        "concepts": [
            {
                "name_ar": "الطباعة على الشاشة بـ print()",
                "explain_ar": "بنحط الكلام بين علامتين تنصيص (\"...\") أو ('...') جوه أقواس print() عشان الكمبيوتر يطبعه زي ما هو.",
                "code": 'print("أهلاً بيك في عالم بايثون يا بطل!")\nprint("النهارده اليوم رقم:", 1, "في الرحلة")',
                "output": "أهلاً بيك في عالم بايثون يا بطل!\nالنهارده اليوم رقم: 1 في الرحلة",
                "tip_ar": "الأرقام مش بتحتاج علامات تنصيص، إنما الكلام (النصوص) لازم يتحط بين علامات تنصيص."
            },
            {
                "name_ar": "التعليقات Comments بعلامة #",
                "explain_ar": "أي سطر بيبدأ بعلامة # الكمبيوتر مش بيشوفه أصلاً، إحنا بنكتبه عشان نشرح الكود لنفسنا أو لصحابنا في الشغل.",
                "code": '# السطر ده مجرد ملاحظة لينا ومش هيظهر\nprint("بايثون سهلة أوي!")  # تعليق جنب الكود',
                "output": "بايثون سهلة أوي!",
                "tip_ar": "اكتب تعليقات عشان تفتكر إنت كتبت الكود ده ليه لما ترجعله بعد شهر."
            },
            {
                "name_ar": "النزول لسطر جديد \\n والفاصل sep",
                "explain_ar": "تقدر تنزل سطر جديد جوه الكلام بـ \\n، وتقدر تغيّر الفاصل بين الحاجات باستخدام sep.",
                "code": 'print("سطر أول\\nسطر تاني")\nprint("2026", "12", "31", sep="-")',
                "output": "سطر أول\nسطر تاني\n2026-12-31",
                "tip_ar": "العادي في print إنه يحط مسافة بين الحاجات، وsep بتخليك تحط أي رمز إنت عايزه."
            }
        ],
        "problems": [
            {
                "id": 1,
                "difficulty": "سهل",
                "title_ar": "بطاقة تعريف سريعة",
                "statement_ar": "اكتب برنامج يطبع اسمك وهدفك من تعلم بايثون في سطرين تحت بعض.",
                "hint_ar": "استخدم اتنين print() أو حط \\n جوه print واحدة.",
                "solution_code": 'print("الاسم: أحمد")\nprint("الهدف: أبقى جامد في بايثون في 30 يوم!")',
                "output": "الاسم: أحمد\nالهدف: أبقى جامد في بايثون في 30 يوم!",
                "explain_ar": "كل print() بتطبع الكلام وبتنزل لوحدها لسطر جديد."
            },
            {
                "id": 2,
                "difficulty": "سهل",
                "title_ar": "تظبيط رقم موبايل مصري",
                "statement_ar": "اطبع الأرقام 010 و 1234 و 5678 وبينهم شرطة (-) باستخدام print واحدة بس.",
                "hint_ar": "حط sep=\"-\" جوه print.",
                "solution_code": 'print("010", "1234", "5678", sep="-")',
                "output": "010-1234-5678",
                "explain_ar": "sep بتحط الشرطة بين كل جزء والتاني تلقائي."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه وظيفة print() في بايثون؟",
                "options": ["بتعرض الكلام أو الأرقام على الشاشة", "بتمسح ملف من الجهاز", "بتعمل متغير جديد", "بتقفل البرنامج"],
                "answer": "بتعرض الكلام أو الأرقام على الشاشة",
                "hint": "تخيّلها زي الميكروفون."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": 'print("A", "B", "C", sep="-")',
                "options": ["A-B-C", "A B C", "ABC", "A,B,C"],
                "answer": "A-B-C",
                "hint": "sep بتحدد الرمز اللي بين العناصر."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكود عشان يطبع كلمة Hello على الشاشة:",
                "code_before": "",
                "code_after": '("Hello")',
                "answer": "print",
                "options": ["print", "echo", "show", "write"],
                "hint": "أمر الطباعة الأساسي في بايثون."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه الرمز اللي بنكتب بيه تعليق (Comment) الكمبيوتر يطنّشه؟",
                "options": ["#", "//", "/*", "--"],
                "answer": "#",
                "hint": "في بايثون بنستخدم الشباك #."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر بايثون يطبع كلمة Python (بين علامتين تنصيص):",
                "answer": 'print("Python")',
                "alt_answers": ["print('Python')"],
                "hint": 'print("...")'
            }
        ]
    },
    {
        "day": 2,
        "section": "basics",
        "icon": "📦",
        "title_ar": "المتغيرات (العلب اللي عليها اسم) وأنواع البيانات",
        "title_en": "Variables & Core Data Types",
        "duration_min": 30,
        "story_analogy": "تخيّل المطبخ عندكم وفيه برطمانات عليها ستيكر: برطمان مكتوب عليه «السكر»، وبرطمان مكتوب عليه «الشاي». أهو المتغير (Variable) عامل زي البرطمان ده بالظبط! بتحط فيه رقم أو كلام، وتقدر تغيّر اللي جواه في أي وقت، وبايثون شاطرة بتعرف لوحدها إيه نوع الحاجة اللي جوه البرطمان.",
        "concepts": [
            {
                "name_ar": "إزاي نعمل متغير؟",
                "explain_ar": "بنكتب اسم البرطمان، وبعدين علامة (=)، وبعدين الحاجة اللي عايزين نشيلها جواه.",
                "code": 'name = "كريم"\nage = 24\nprice = 35.5\nis_hungry = True\nprint(name, age, price, is_hungry)',
                "output": "كريم 24 35.5 True",
                "tip_ar": "اسم المتغير مينفعش يبدأ برقم ولا يكون فيه مسافات؛ بنحط شرطة تحتية _ زي user_name."
            },
            {
                "name_ar": "الأنواع الـ 4 الأساسية (Data Types)",
                "explain_ar": "أي حاجة ليها نوع: int (رقم صحيح)، float (رقم فيه كسر عشري)، str (كلام بين تنصيص)، bool (آه أو لأ: True أو False).",
                "code": 'print(type(10))      # int\nprint(type(3.14))    # float\nprint(type("أهلاً")) # str\nprint(type(True))    # bool',
                "output": "<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>",
                "tip_ar": "دالة type() بتقولك فوراً إيه نوع الحاجة اللي جوه المتغير!"
            },
            {
                "name_ar": "تغيير اللي جوه المتغير",
                "explain_ar": "تقدر تشيل القيمة القديمة وتحط مكانها قيمة جديدة في أي وقت.",
                "code": 'points = 10\npoints = points + 5\nprint("النقط دلوقتي:", points)',
                "output": "النقط دلوقتي: 15",
                "tip_ar": "علامة = في البرمجة معناها «احفظ القيمة دي هنا» مش «يساوي» بتاعة الحساب."
            }
        ],
        "problems": [
            {
                "id": 3,
                "difficulty": "سهل",
                "title_ar": "بيانات منتج في السوبر ماركت",
                "statement_ar": "احفظ اسم منتج (str) وسعره بالكسر (float) وهل موجود ولا لأ (bool) في 3 متغيرات واطبعهم.",
                "hint_ar": "استخدم أسماء واضحة زي product_name و price و in_stock.",
                "solution_code": 'product_name = "علبة كشري"\nprice = 45.50\nin_stock = True\nprint(product_name, price, in_stock)',
                "output": "علبة كشري 45.5 True",
                "explain_ar": "كده مثّلنا بيانات منتج حقيقي بـ 3 أنواع بيانات مختلفة."
            },
            {
                "id": 4,
                "difficulty": "سهل",
                "title_ar": "تبديل قيمتين في سطر واحد",
                "statement_ar": "عندك a = 5 و b = 10. بدّلهم بحيث a تبقى 10 و b تبقى 5 بحركة بايثون السريعة.",
                "hint_ar": "في بايثون اكتب a, b = b, a على طول!",
                "solution_code": 'a = 5\nb = 10\na, b = b, a\nprint("a =", a, "b =", b)',
                "output": "a = 10 b = 5",
                "explain_ar": "بايثون بتبدّل متغيرين في سطر واحد من غير ما تحتاج متغير تالت."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه نوع البيانات بتاع 3.14 في بايثون؟",
                "options": ["float", "int", "str", "bool"],
                "answer": "float",
                "hint": "أي رقم فيه نقطة عشرية يبقى float."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أنهي اسم متغير من دول غلط وهيعمل Error في بايثون؟",
                "options": ["2name", "user_name", "_score", "age2"],
                "answer": "2name",
                "hint": "اسم المتغير مينفعش يبدأ برقم."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "x = 4\nx = x + 6\nprint(x)",
                "options": ["10", "4", "6", "46"],
                "answer": "10",
                "hint": "زودنا 6 على قيمة x القديمة (4) وحفظناها في x."
            },
            {
                "kind": "match",
                "prompt_ar": "وصّل كل قيمة بنوعها الصح في بايثون:",
                "pairs": [
                    {"left": "42", "right": "int (رقم صحيح)"},
                    {"left": "9.5", "right": "float (رقم عشري)"},
                    {"left": '"Hola"', "right": "str (كلام/نص)"},
                    {"left": "False", "right": "bool (صح/غلط)"}
                ]
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر كود يحفظ الرقم 100 في متغير اسمه score:",
                "answer": "score = 100",
                "alt_answers": ["score=100"],
                "hint": "اسم المتغير = القيمة"
            }
        ]
    },
    {
        "day": 3,
        "section": "basics",
        "icon": "🎤",
        "title_ar": "تاخد كلام من المستخدم بـ input() وتنسيق الـ f-strings",
        "title_en": "User Input, Type Casting & f-strings",
        "duration_min": 30,
        "story_analogy": "دالة input() عاملة زي ما تدي الميكروفون لحد وتستناه يرد عليك! بس خلي بالك من مقلب مشهور: input() بترجع أي حاجة «كلام (str)» حتى لو المستخدم كتب رقم زي 25. عشان كده بنستخدم «محوّلات» زي int() و float() عشان نحول الكلام لرقم نعرف نجمعه ونضربه!",
        "concepts": [
            {
                "name_ar": "قراءة كلام المستخدم بـ input()",
                "explain_ar": "بنكتب السؤال جوه input()، واللي المستخدم بيكتبه بيتحفظ في المتغير.",
                "code": '# name = input("اسمك إيه؟ ")\nname = "يوسف"  # مثال للي المستخدم هيكتبه\nprint(f"منور يا {name}! يلا نبدأ بايثون.")',
                "output": "منور يا يوسف! يلا نبدأ بايثون.",
                "tip_ar": "حرف f قبل علامة التنصيص (f-string) بيخليك تحط المتغيرات جوه { } مباشرة!"
            },
            {
                "name_ar": "تحويل الأنواع (Type Casting)",
                "explain_ar": "بنحول الكلام لرقم صحيح بـ int()، ولرقم عشري بـ float()، ولكلام بـ str().",
                "code": 'age_text = "20"\nage_num = int(age_text)\nprint(f"بعد 5 سنين هيكون عندك {age_num + 5} سنة")',
                "output": "بعد 5 سنين هيكون عندك 25 سنة",
                "tip_ar": 'لو جمعت "20" + 5 من غير int() بايثون هتطلعلك TypeError!'
            },
            {
                "name_ar": "تظبيط الأرقام العشرية جوه f-strings",
                "explain_ar": "تقدر تقرب أي سعر لرقمين بعد العلامة بكتابة :.2f جوه الأقواس.",
                "code": 'price = 49.5678\nprint(f"الحساب كله: {price:.2f} جنيه")',
                "output": "الحساب كله: 49.57 جنيه",
                "tip_ar": ":.2f هتنفعك جداً في الفواتير والأسعار."
            }
        ],
        "problems": [
            {
                "id": 5,
                "difficulty": "سهل",
                "title_ar": "حاسبة العمر بالشهور",
                "statement_ar": "عندك متغير كلام years_str = \"25\". حوّله لرقم واحسب كام شهر (السنين × 12) واطبع النتيجة بـ f-string.",
                "hint_ar": "استخدم int(years_str) * 12.",
                "solution_code": 'years_str = "25"\nmonths = int(years_str) * 12\nprint(f"عمرك بالشهور تقريباً: {months} شهر")',
                "output": "عمرك بالشهور تقريباً: 300 شهر",
                "explain_ar": "حولنا الكلام لرقم الأول عشان يضرب بجد مش يكرر الكلام 12 مرة."
            },
            {
                "id": 6,
                "difficulty": "سهل",
                "title_ar": "حساب القهوة في الكافيه",
                "statement_ar": "كوباية القهوة بـ 35.5 جنيه، والزبون طلب 3 كوبايات. اطبع الحساب مقرب لخانتين عشريتين.",
                "hint_ar": "استخدم :.2f جوه f-string.",
                "solution_code": 'unit_price = 35.5\ncups = 3\ntotal = unit_price * cups\nprint(f"الحساب يا فندم: {total:.2f} جنيه")',
                "output": "الحساب يا فندم: 106.50 جنيه",
                "explain_ar": ":.2f بتخليها تظهر 106.50 شيك ومنظمة."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "دالة input() بترجع إيه دايماً؟",
                "options": ["str (كلام/نص)", "int (رقم صحيح)", "float (عشري)", "bool (صح/غلط)"],
                "answer": "str (كلام/نص)",
                "hint": "حتى لو المستخدم كتب 50، input بترجعها \"50\" كنص."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": 'a = "3"\nb = "4"\nprint(int(a) + int(b))',
                "options": ["7", "34", "خطأ", "12"],
                "answer": "7",
                "hint": "حولنا الاتنين لأرقام قبل ما نجمعهم."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الحرف الناقص عشان الـ f-string تشتغل:",
                "code_before": 'name = "Ali"\nprint(',
                "code_after": '"Hi {name}")',
                "answer": "f",
                "options": ["f", "s", "r", "p"],
                "hint": "حرف f اختصار formatted."
            },
            {
                "kind": "type",
                "prompt_ar": 'اكتب كود بايثون يحوّل النص "45" لرقم صحيح:',
                "answer": 'int("45")',
                "alt_answers": ["int('45')"],
                "hint": 'استخدم int(...)'
            }
        ]
    },
    {
        "day": 4,
        "section": "basics",
        "icon": "🧮",
        "title_ar": "الحساب والمقارنات والمنطق (and / or / not)",
        "title_en": "Arithmetic, Comparison & Logical Operators",
        "duration_min": 30,
        "story_analogy": "الكمبيوتر أسرع آلة حاسبة وحكم ماتش في الدنيا! بيعرف يجمع ويطرح، وبيعرف «باقي القسمة (%)» — يعني لو معاك 7 برتقالات وبتوزعهم على اتنين، كل واحد ياخد 3 ويتبقى 1! وكمان بيعرف يجاوب بـ آه/لأ (True/False) باستخدام and و or و not.",
        "concepts": [
            {
                "name_ar": "العمليات الحسابية المهمة في بايثون",
                "explain_ar": "غير (+ - * /)، عندنا القسمة الصحيحة (//)، وباقي القسمة (%)، والأس (**).",
                "code": 'print("قسمة عادية:", 7 / 2)    # 3.5\nprint("قسمة صحيحة:", 7 // 2)   # 3\nprint("باقي القسمة:", 7 % 2)   # 1\nprint("الأس (2^3):", 2 ** 3)   # 8',
                "output": "قسمة عادية: 3.5\nقسمة صحيحة: 3\nباقي القسمة: 1\nالأس (2^3): 8",
                "tip_ar": "باقي القسمة (% 2) هي أشهر حركة عشان تعرف الرقم زوجي (الباقي 0) ولا فردي (الباقي 1)!"
            },
            {
                "name_ar": "المقارنات (بترجع True أو False)",
                "explain_ar": "للمقارنة بنستخدم == (هل بيساوي؟)، != (مش بيساوي؟)، >، <، >=، <=.",
                "code": 'age = 18\nprint(age == 18)  # True\nprint(age != 20)  # True\nprint(age > 21)   # False',
                "output": "True\nTrue\nFalse",
                "tip_ar": "افتكر دايماً: = للحفظ، لكن == للمقارنة!"
            },
            {
                "name_ar": "المنطق: and و or و not",
                "explain_ar": "and متشددة ولازم الشرطين يكونوا صح. or متساهلة ويكفيها شرط واحد صح. not بتعكس النتيجة.",
                "code": 'has_ticket = True\nhas_id = False\nprint("يدخل؟ (and):", has_ticket and has_id)\nprint("استثناء؟ (or):", has_ticket or has_id)\nprint("العكس:", not has_id)',
                "output": "يدخل؟ (and): False\nاستثناء؟ (or): True\nالعكس: True",
                "tip_ar": "تخيّل and زي الأمن في المطار (لازم باسبور وتذكرة)، وor زي دفع فودافون كاش أو كاش."
            }
        ],
        "problems": [
            {
                "id": 7,
                "difficulty": "سهل",
                "title_ar": "الرقم ده زوجي ولا فردي؟",
                "statement_ar": "اختبر الرقم 14 بباقي القسمة (%) واطبع True لو زوجي.",
                "hint_ar": "الرقم الزوجي باقي قسمته على 2 بيساوي 0.",
                "solution_code": "num = 14\nis_even = (num % 2 == 0)\nprint(is_even)",
                "output": "True",
                "explain_ar": "14 على 2 فيها 7 والباقي 0، يبقى زوجي (True)."
            },
            {
                "id": 8,
                "difficulty": "سهل",
                "title_ar": "تحويل الدقايق لساعات ودقايق",
                "statement_ar": "عندك 135 دقيقة. احسب فيهم كام ساعة كاملة وكام دقيقة فكة باستخدام // و %.",
                "hint_ar": "الساعات = minutes // 60، والفكة = minutes % 60.",
                "solution_code": 'total_min = 135\nhours = total_min // 60\nrem = total_min % 60\nprint(f"{hours} ساعة و {rem} دقيقة")',
                "output": "2 ساعة و 15 دقيقة",
                "explain_ar": "// جابت الساعتين الكاملين، و% جابت الـ 15 دقيقة الفكة."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "print(10 // 3, 10 % 3)",
                "options": ["3 1", "3.33 1", "3 0", "1 3"],
                "answer": "3 1",
                "hint": "الـ 10 فيها تلات ثلاثات (3) ويتبقى 1."
            },
            {
                "kind": "output",
                "prompt_ar": "ناتج الكود ده إيه؟",
                "code": "print(5 > 2 and 10 < 3)",
                "options": ["False", "True", "5", "خطأ"],
                "answer": "False",
                "hint": "and لازم الناحيتين يكونوا True مع بعض."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل رمز المقارنة الصح (هل x بتساوي 10؟):",
                "code_before": "x = 10\nprint(x ",
                "code_after": " 10)",
                "answer": "==",
                "options": ["==", "=", "!=", "<>"],
                "hint": "المقارنة بتاخد اتنين يساوي ==."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب تعبير بايثون يحسب 3 أُس 4:",
                "answer": "3 ** 4",
                "alt_answers": ["3**4"],
                "hint": "الأس بيتكتب بنجمتين **"
            }
        ]
    },
    {
        "day": 5,
        "section": "basics",
        "icon": "🚦",
        "title_ar": "الشروط واتخاذ القرار (if / elif / else)",
        "title_en": "Conditionals: if, elif, else & match-case",
        "duration_min": 35,
        "story_analogy": "الشروط عاملة زي إشارة المرور! «لو (if) الإشارة خضرا -> امشي، طب لو لأ بس (elif) صفرا -> استعد، غير كده (else) -> اقف!». وفي بايثون بنسيب 4 مسافات قبل السطر عشان نفهم الكمبيوتر إن الأمر ده تبع الشرط.",
        "concepts": [
            {
                "name_ar": "جملة if / elif / else",
                "explain_ar": "بايثون بتبص على الشروط من فوق لتحت وبتنفذ أول شرط صح بس وتطنّش الباقي.",
                "code": 'score = 85\nif score >= 90:\n    print("امتياز يا نجم 🏆")\nelif score >= 75:\n    print("جيد جداً عاش 👍")\nelse:\n    print("حاول تاني وهتجيبها 💪")',
                "output": "جيد جداً عاش 👍",
                "tip_ar": "أوعى تنسى النقطتين (:) في آخر سطر if و elif و else، ولا تنسى الـ 4 مسافات!"
            },
            {
                "name_ar": "الشرط السريع في سطر واحد (Ternary)",
                "explain_ar": "لو الشرط بسيط أوي تقدر تكتبه في سطر واحد شيك.",
                "code": 'age = 20\nstatus = "كبير" if age >= 18 else "صغير"\nprint(status)',
                "output": "كبير",
                "tip_ar": "بتتقري ببساطة: اختار «كبير» لو السن >= 18، غير كده «صغير»."
            },
            {
                "name_ar": "المطابقة الحديثة match / case",
                "explain_ar": "لما تقارن متغير واحد بكذا احتمال، match بتخلي الكود منظم أوي.",
                "code": 'day = "الجمعة"\nmatch day:\n    case "الجمعة" | "السبت":\n        print("إجازة ويك إند 🎉")\n    case _:\n        print("يوم شغل 💼")',
                "output": "إجازة ويك إند 🎉",
                "tip_ar": "الشرطة _ في case _ معناها «أي حاجة تانية» زي else."
            }
        ],
        "problems": [
            {
                "id": 9,
                "difficulty": "سهل",
                "title_ar": "خصومات المحل",
                "statement_ar": "لو الفاتورة 500 جنيه أو أكتر ياخد خصم 20%، ولو 200 أو أكتر خصم 10%، غير كده مفيش خصم. احسب السعر النهائي لفاتورة 300 جنيه.",
                "hint_ar": "ابدأ بالشرط الكبير (500) الأول وبعدين الصغير (200).",
                "solution_code": 'amount = 300\nif amount >= 500:\n    discount = 0.20\nelif amount >= 200:\n    discount = 0.10\nelse:\n    discount = 0.0\nfinal_price = amount * (1 - discount)\nprint(f"السعر بعد الخصم: {final_price:.2f} جنيه")',
                "output": "السعر بعد الخصم: 270.00 جنيه",
                "explain_ar": "الـ 300 مش >= 500 بس >= 200، فاخدت خصم 10% وبقت 270 جنيه."
            },
            {
                "id": 10,
                "difficulty": "متوسط",
                "title_ar": "هل السنة كبيسة؟",
                "statement_ar": "السنة بتبقى كبيسة لو بتقبل القسمة على 400، أو بتقبل على 4 ومش بتقبل على 100. اختبر 2024.",
                "hint_ar": "استخدم (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0).",
                "solution_code": 'year = 2024\nif (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):\n    print(f"{year} سنة كبيسة")\nelse:\n    print(f"{year} سنة عادية")',
                "output": "2024 سنة كبيسة",
                "explain_ar": "دمجنا الشروط مع and و or عشان نحل قاعدة حقيقية."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": 'temp = 35\nif temp > 30:\n    print("حر")\nelif temp > 20:\n    print("حلو")\nelse:\n    print("برد")',
                "options": ["حر", "حلو", "حر وبعدين حلو", "برد"],
                "answer": "حر",
                "hint": "بايثون بتنفذ أول شرط صح بس."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة بتاعة الشرط التاني (طب لو لأ بس...):",
                "code_before": "if x > 0:\n    print('+')\n",
                "code_after": " x < 0:\n    print('-')",
                "answer": "elif",
                "options": ["elif", "elseif", "else if", "orif"],
                "hint": "اختصار else if من 4 حروف."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه اللي بيحدد الأوامر اللي جوه if في بايثون؟",
                "options": ["المسافات في أول السطر (Indentation)", "أقواس { }", "كلمة end", "فاصلة منقوطة ;"],
                "answer": "المسافات في أول السطر (Indentation)",
                "hint": "بنسيب 4 مسافات قبل الأوامر."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر الشرط اللي يتأكد إن x أكبر من أو يساوي 18:",
                "answer": "if x >= 18:",
                "alt_answers": ["if x>=18:"],
                "hint": "ما تنساش النقطتين : في الآخر."
            }
        ]
    },
    {
        "day": 6,
        "section": "basics",
        "icon": "✂️",
        "title_ar": "الكلام (Strings) وتقطيعه وحركاته السحرية",
        "title_en": "Strings, Indexing, Slicing & Methods",
        "duration_min": 35,
        "story_analogy": "تخيّل الكلمة زي «عربيات المترو»، كل حرف قاعد في عربية وليها رقم! أول عربية رقمها دايماً 0 (مش 1!). وتقدر تقص حتة من الكلام (Slicing) أو تنظف المسافات الزيادة أو تعكس الكلمة في ثانية.",
        "concepts": [
            {
                "name_ar": "الترقيم والتقطيع (Indexing & Slicing)",
                "explain_ar": "العد بيبدأ من 0 من الشمال، ومن -1 من اليمين! والتقطيع text[start:end] بياخد من start لحد قبل end.",
                "code": 'word = "Python"\nprint(word[0])     # P (أول حرف)\nprint(word[-1])    # n (آخر حرف)\nprint(word[0:3])   # Pyt\nprint(word[::-1])  # nohtyP (عكس الكلام!)',
                "output": "P\nn\nPyt\nnohtyP",
                "tip_ar": "حركة [::-1] هي أشهر حركة في بايثون عشان تعكس أي كلام أو قائمة فوراً!"
            },
            {
                "name_ar": "أشهر دوال تنظيف الكلام",
                "explain_ar": "النصوص مش بتتغير في مكانها، الدوال بترجعلك نسخة جديدة نضيفة.",
                "code": 'msg = "  hello python world  "\nprint(msg.strip())\nprint(msg.strip().upper())\nprint(msg.strip().replace("python", "AI"))\nprint("python" in msg)',
                "output": "hello python world\nHELLO PYTHON WORLD\nhello AI world\nTrue",
                "tip_ar": "strip() بتشيل المسافات الفاضية من الأول والآخر — مهمة أوي مع بيانات المستخدمين."
            },
            {
                "name_ar": "تقطيع الجملة ولزقها (split & join)",
                "explain_ar": "split() بتقطع الكلام لقائمة كلمات، وjoin() بتلزقهم تاني في جملة واحدة.",
                "code": 'csv_row = "أحمد,25,القاهرة"\nparts = csv_row.split(",")\nprint(parts)\nprint(" | ".join(parts))',
                "output": "['أحمد', '25', 'القاهرة']\nأحمد | 25 | القاهرة",
                "tip_ar": "split و join هتستخدمهم كل يوم في الشغل."
            }
        ],
        "problems": [
            {
                "id": 11,
                "difficulty": "سهل",
                "title_ar": "الكلمة دي بتتقري من اليمين زي الشمال (Palindrome)؟",
                "statement_ar": "اتأكد هل كلمة \"radar\" لو عكستها بتفضل نفس الكلمة.",
                "hint_ar": "قارن الكلمة بنسختها المعكوسة word[::-1].",
                "solution_code": 'word = "radar"\nis_pal = (word == word[::-1])\nprint(f"هل {word} متناظرة؟ {is_pal}")',
                "output": "هل radar متناظرة؟ True",
                "explain_ar": "عكس \"radar\" هو \"radar\" برضه، فالنتيجة True."
            },
            {
                "id": 12,
                "difficulty": "متوسط",
                "title_ar": "طلع اسم المستخدم من الإيميل",
                "statement_ar": "عندك الإيميل \"  Meck.Vision@Gmail.COM  \". نظّفه وخليه حروف صغيرة وبعدين هات الجزء اللي قبل @.",
                "hint_ar": "استخدم strip().lower().split(\"@\")[0].",
                "solution_code": 'raw_email = "  Meck.Vision@Gmail.COM  "\nclean = raw_email.strip().lower()\nusername = clean.split("@")[0]\nprint("المستخدم:", username)',
                "output": "المستخدم: meck.vision",
                "explain_ar": "ركّبنا 3 دوال ورا بعض عشان ننظف البيانات في سطرين."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": 's = "Python"\nprint(s[1:4])',
                "options": ["yth", "Pyt", "ytho", "tho"],
                "answer": "yth",
                "hint": "الحرف رقم 1 هو y، وبنقف قبل الحرف 4 (o)."
            },
            {
                "kind": "output",
                "prompt_ar": "s[-1] هترجع إيه لو s = \"Code\"؟",
                "code": 's = "Code"\nprint(s[-1])',
                "options": ["e", "C", "d", "خطأ"],
                "answer": "e",
                "hint": "-1 دايماً آخر حرف."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الدالة اللي بتشيل المسافات من الأول والآخر:",
                "code_before": 'text = "  hi  "\nprint(text.',
                "code_after": "())",
                "answer": "strip",
                "options": ["strip", "clean", "trim", "cut"],
                "hint": "اسمها strip."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب التقطيع اللي بيعكس النص المحفوظ في متغير s:",
                "answer": "s[::-1]",
                "alt_answers": ["s[ : : -1]"],
                "hint": "نقطتين ونقطتين و -1"
            }
        ]
    },
    {
        "day": 7,
        "section": "flow_funcs",
        "icon": "🔁",
        "title_ar": "التكرار الذكي: حلقة for و range()",
        "title_en": "for Loops, range() & enumerate()",
        "duration_min": 35,
        "story_analogy": "لو حد طلب منك تكتب «صباح الخير» 100 مرة، أكيد مش هتكتبها 100 سطر بإيدك! حلقة for عاملة زي «مكنة التصوير» اللي بتكرر نفس الشغلانة تلقائي عدد المرات اللي تحدده بـ range().",
        "concepts": [
            {
                "name_ar": "التكرار بالأرقام مع range()",
                "explain_ar": "range(5) بتديك الأرقام 0, 1, 2, 3, 4 (بتقف دايماً قبل الرقم الأخير!).",
                "code": 'for i in range(1, 6):\n    print(f"اللفة رقم {i}")',
                "output": "اللفة رقم 1\nاللفة رقم 2\nاللفة رقم 3\nاللفة رقم 4\nاللفة رقم 5",
                "tip_ar": "تقدر تزود خطوة تالتة: range(0, 10, 2) بتديك 0, 2, 4, 6, 8."
            },
            {
                "name_ar": "المرور على العناصر بالترقيم مع enumerate()",
                "explain_ar": "enumerate() بتديك رقم الترتيب والعنصر مع بعض في نفس اللفة!",
                "code": 'fruits = ["مانجا", "موز", "بطيخ"]\nfor idx, fruit in enumerate(fruits, start=1):\n    print(f"{idx}. {fruit}")',
                "output": "1. مانجا\n2. موز\n3. بطيخ",
                "tip_ar": "استخدم enumerate بدل range(len(...)) — دي حركة المحترفين."
            },
            {
                "name_ar": "حلقات جوه بعض (Nested Loops)",
                "explain_ar": "حلقة جوه حلقة، زي عقرب الساعات وعقرب الدقايق!",
                "code": 'for row in range(1, 4):\n    print("*" * row)',
                "output": "*\n**\n***",
                "tip_ar": "في بايثون لو ضربت كلام في رقم بيتكرر فوراً: \"*\" * 3 تبقى \"***\"."
            }
        ],
        "problems": [
            {
                "id": 13,
                "difficulty": "سهل",
                "title_ar": "مجموع الأرقام من 1 لحد 100",
                "statement_ar": "استخدم حلقة for عشان تجمع كل الأرقام من 1 لـ 100.",
                "hint_ar": "ابدأ بـ total = 0 وزوّد i في كل لفة.",
                "solution_code": "total = 0\nfor i in range(1, 101):\n    total += i\nprint('المجموع:', total)",
                "output": "المجموع: 5050",
                "explain_ar": "range(1, 101) بتشمل 100 عشان بتقف قبل 101."
            },
            {
                "id": 14,
                "difficulty": "سهل",
                "title_ar": "جدول ضرب 5",
                "statement_ar": "اطبع جدول ضرب 5 من 1 لـ 5 بشكل منظم.",
                "hint_ar": "استخدم for i in range(1, 6).",
                "solution_code": 'for i in range(1, 6):\n    print(f"5 × {i} = {5 * i}")',
                "output": "5 × 1 = 5\n5 × 2 = 10\n5 × 3 = 15\n5 × 4 = 20\n5 × 5 = 25",
                "explain_ar": "في كل لفة i بتتغير وبيحسب الضرب لوحده."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الحلقة دي هتلف كام مرة؟",
                "code": "for i in range(3):\n    print(i)",
                "options": ["3 مرات (0, 1, 2)", "4 مرات (0, 1, 2, 3)", "3 مرات (1, 2, 3)", "مرتين"],
                "answer": "3 مرات (0, 1, 2)",
                "hint": "range(3) بتبدأ من 0 وتقف قبل 3."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "s = 0\nfor n in range(2, 7, 2):\n    s += n\nprint(s)",
                "options": ["12", "10", "14", "6"],
                "answer": "12",
                "hint": "الأرقام هي 2 + 4 + 6 = 12."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الدالة اللي بتجيب أرقام من 0 لـ 4:",
                "code_before": "for i in ",
                "code_after": "(5):\n    print(i)",
                "answer": "range",
                "options": ["range", "list", "count", "loop"],
                "hint": "دالة المدى المشهورة."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب أول سطر في حلقة for بتلف من 1 لـ 10 (شاملة الـ 10):",
                "answer": "for i in range(1, 11):",
                "alt_answers": ["for x in range(1, 11):", "for n in range(1, 11):"],
                "hint": "عشان تشمل 10 لازم الرقم التاني يكون 11."
            }
        ]
    },
    {
        "day": 8,
        "section": "flow_funcs",
        "icon": "⏳",
        "title_ar": "حلقة while والفرامل بـ break و continue",
        "title_en": "while Loops, break, continue & pass",
        "duration_min": 30,
        "story_analogy": "حلقة while عاملة زي «العب طالما لسه معاك محاولات»! مش عارفين هتلف كام مرة بالظبط، بس هتفضل شغالة طالما الشرط صح. أمر break زي «الفرامل» بيوقف الحلقة كلها فوراً، أما continue فبتقول: «فوّت اللفة دي بس وخش ع اللي بعدها».",
        "concepts": [
            {
                "name_ar": "حلقة while والعد التنازلي",
                "explain_ar": "لازم تغيّر المتغير جوه الحلقة، وإلا هتفضل تلف للأبد (Infinite Loop)!",
                "code": 'count = 3\nwhile count > 0:\n    print(count)\n    count -= 1\nprint("انطلق! 🚀")',
                "output": "3\n2\n1\nانطلق! 🚀",
                "tip_ar": "count -= 1 اختصار شيك لـ count = count - 1."
            },
            {
                "name_ar": "الفرق بين break و continue",
                "explain_ar": "break بتوقف الحلقة كلها، لكن continue بتفوّت اللفة الحالية بس.",
                "code": 'for n in range(1, 6):\n    if n == 3:\n        continue  # فوّت 3 بس\n    if n == 5:\n        break     # اقف خالص\n    print(n)',
                "output": "1\n2\n4",
                "tip_ar": "بنستخدم while True: ومعاها break في ألعاب التخمين والقوائم."
            }
        ],
        "problems": [
            {
                "id": 15,
                "difficulty": "سهل",
                "title_ar": "أول رقم يقبل القسمة على 7",
                "statement_ar": "دوّر في الأرقام من 20 لـ 50 على أول رقم يقبل القسمة على 7 واخرج من الحلقة فوراً.",
                "hint_ar": "استخدم if n % 7 == 0 وبعدها break.",
                "solution_code": "for n in range(20, 51):\n    if n % 7 == 0:\n        print('أول رقم هو:', n)\n        break",
                "output": "أول رقم هو: 21",
                "explain_ar": "أول ما لقى 21 طبعه وخرج بـ break عشان ما يضيّعش وقت."
            },
            {
                "id": 16,
                "difficulty": "متوسط",
                "title_ar": "مجموع خانات رقم",
                "statement_ar": "باستخدام while، احسب مجموع خانات الرقم 472 (يعني 4 + 7 + 2 = 13).",
                "hint_ar": "هات آخر خانة بـ n % 10 وبعدين شيلها بـ n //= 10.",
                "solution_code": "n = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n //= 10\nprint('مجموع الخانات:', total)",
                "output": "مجموع الخانات: 13",
                "explain_ar": "كل لفة بناخد الآحاد بـ % 10 ونشيلها بـ // 10."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أمر break بيعمل إيه جوه الحلقة؟",
                "options": ["بيوقف الحلقة كلها ويخرج منها فوراً", "بيفوّت اللفة دي بس", "بيعيد من الأول", "مش بيعمل حاجة"],
                "answer": "بيوقف الحلقة كلها ويخرج منها فوراً",
                "hint": "افتكر الفرامل."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "for i in range(1, 5):\n    if i == 2:\n        continue\n    print(i, end=' ')",
                "options": ["1 3 4 ", "1 ", "1 2 3 4 ", "2 "],
                "answer": "1 3 4 ",
                "hint": "continue فوّتت رقم 2 بس."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الأمر اللي بيفوّت اللفة الحالية بس:",
                "code_before": "if n % 2 == 0:\n    ",
                "code_after": "\nprint(n)",
                "answer": "continue",
                "options": ["continue", "break", "skip", "pass"],
                "hint": "معناها كمّل للي بعدها."
            },
            {
                "kind": "mcq",
                "prompt_ar": "هيحصل إيه لو شرط while فضل True على طول؟",
                "options": ["حلقة لا نهائية (Infinite Loop)", "هتقف بعد 100 لفة", "مش هتشتغل", "هتتمسح"],
                "answer": "حلقة لا نهائية (Infinite Loop)",
                "hint": "هتفضل تلف للأبد لحد ما توقف البرنامج."
            }
        ]
    },
    {
        "day": 9,
        "section": "flow_funcs",
        "icon": "⚙️",
        "title_ar": "الدوال (Functions): اعمل مكنتك الخاصة بـ def",
        "title_en": "Functions: def, Parameters & return",
        "duration_min": 35,
        "story_analogy": "الدالة عاملة زي «خلاط العصير»! تحطله مانجا وسكر (Parameters)، يضربهم بخطواته، ويطلعلك كوباية عصير جاهزة (return). بدل ما تكتب نفس الكود 20 مرة، تعمله دالة مرة واحدة وتندهلها وقت ما تحتاجها!",
        "concepts": [
            {
                "name_ar": "تعريف الدالة والنداء عليها",
                "explain_ar": "بنكتب def وبعدين اسم الدالة وبعدين () ونقطتين (:).",
                "code": 'def greet(name):\n    return f"أهلاً يا {name} يا نجم!"\n\nmsg = greet("يوسف")\nprint(msg)',
                "output": "أهلاً يا يوسف يا نجم!",
                "tip_ar": "الفرق الكبير: print بتعرض على الشاشة بس، إنما return بتسلمك النتيجة عشان تحفظها وتكمل بيها شغل!"
            },
            {
                "name_ar": "إرجاع أكتر من قيمة",
                "explain_ar": "في بايثون الدالة تقدر ترجعلك قيمتين أو أكتر مع بعض بفاصلة.",
                "code": "def min_max(a, b):\n    return (a, b) if a < b else (b, a)\n\nsmall, big = min_max(25, 12)\nprint('الأصغر:', small, 'الأكبر:', big)",
                "output": "الأصغر: 12 الأكبر: 25",
                "tip_ar": "قاعدة DRY في البرمجة: ما تكررش نفسك، اعملها دالة!"
            }
        ],
        "problems": [
            {
                "id": 17,
                "difficulty": "سهل",
                "title_ar": "دالة حساب مساحة مستطيل",
                "statement_ar": "اعمل دالة rect_area(width, height) ترجع المساحة وجربها بـ 8 و 5.",
                "hint_ar": "return width * height.",
                "solution_code": "def rect_area(width, height):\n    return width * height\n\nprint('المساحة:', rect_area(8, 5))",
                "output": "المساحة: 40",
                "explain_ar": "الدالة بتاخد الطول والعرض وترجع حاصل ضربهم."
            },
            {
                "id": 18,
                "difficulty": "متوسط",
                "title_ar": "تحويل الحرارة (مئوي لفهرنهايت)",
                "statement_ar": "اعمل دالة c_to_f(c) تحول الحرارة بالمعادلة (c * 9/5) + 32 وجربها بـ 25.",
                "hint_ar": "رجّع ناتج (c * 9 / 5) + 32.",
                "solution_code": "def c_to_f(c):\n    return (c * 9 / 5) + 32\n\nprint('25°C =', c_to_f(25), '°F')",
                "output": "25°C = 77.0 °F",
                "explain_ar": "دلوقتي تقدر تحول أي درجة حرارة في سطر واحد."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة اللي بنعمل بيها دالة جديدة في بايثون:",
                "code_before": "",
                "code_after": " add(a, b):\n    return a + b",
                "answer": "def",
                "options": ["def", "func", "function", "fn"],
                "hint": "اختصار define من 3 حروف."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "def double(x):\n    return x * 2\n\nprint(double(double(3)))",
                "options": ["12", "6", "9", "3"],
                "answer": "12",
                "hint": "double(3) تبقى 6، وdouble(6) تبقى 12."
            },
            {
                "kind": "mcq",
                "prompt_ar": "الدالة بترجع إيه لو ما كتبناش فيها return؟",
                "options": ["None", "0", "False", "خطأ"],
                "answer": "None",
                "hint": "None معناها «ولا حاجة»."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر return اللي بيرجع مجموع a و b:",
                "answer": "return a + b",
                "alt_answers": ["return a+b"],
                "hint": "return ..."
            }
        ]
    },
    {
        "day": 10,
        "section": "flow_funcs",
        "icon": "🧰",
        "title_ar": "القيم الافتراضية و *args و **kwargs والنطاق (Scope)",
        "title_en": "Default Args, *args, **kwargs & Variable Scope",
        "duration_min": 35,
        "story_analogy": "القيمة الافتراضية عاملة زي ما تطلب قهوة من القهوجي: لو ما قلتلوش «سادة»، هيعملهالك «مظبوط» لوحده! أما *args فزي شنطة بتشيل أي عدد من الأرقام، و**kwargs زي استمارة فيها أي عدد من البيانات باسم وقيمة. والـ Scope معناه: اللي بيحصل جوه أوضة الدالة بيفضل جواها!",
        "concepts": [
            {
                "name_ar": "القيم الافتراضية (Default Parameters)",
                "explain_ar": "بتحط قيمة احتياطية بتشتغل بس لو المستخدم ما بعتش قيمة.",
                "code": 'def order_coffee(size="وسط", sugar="مظبوط"):\n    return f"قهوة {size} سكر {sugar}"\n\nprint(order_coffee())\nprint(order_coffee("كبير", "سادة"))',
                "output": "قهوة وسط سكر مظبوط\nقهوة كبير سكر سادة",
                "tip_ar": "المعاملات الافتراضية لازم تيجي في الآخر بعد الإجبارية."
            },
            {
                "name_ar": "*args و **kwargs (أي عدد من المدخلات)",
                "explain_ar": "*args بتلم أي عدد من القيم في Tuple، و**kwargs بتلم أي أزواج key=value في قاموس.",
                "code": 'def sum_all(*nums):\n    return sum(nums)\n\ndef show_info(**info):\n    print(info)\n\nprint(sum_all(10, 20, 30, 40))\nshow_info(name="سلمى", role="مبرمجة")',
                "output": "100\n{'name': 'سلمى', 'role': 'مبرمجة'}",
                "tip_ar": "السر في النجمة * والنجمتين **، مش في الكلمة نفسها."
            },
            {
                "name_ar": "المتغير المحلي والعام (Local vs Global)",
                "explain_ar": "المتغير اللي بتعمله جوه دالة «محلي» مش بيتشاف براها، واللي براها «عام».",
                "code": 'x = "عام"\ndef test():\n    x = "محلي جوه الدالة"\n    print(x)\n\ntest()\nprint(x)',
                "output": "محلي جوه الدالة\nعام",
                "tip_ar": "الأحسن دايماً تبعت البيانات للدالة وترجعها بـ return بدل ما تلعب في المتغيرات العامة."
            }
        ],
        "problems": [
            {
                "id": 19,
                "difficulty": "متوسط",
                "title_ar": "حساب المتوسط لأي عدد من الدرجات",
                "statement_ar": "اعمل دالة average(*grades) تحسب متوسط أي عدد من الدرجات وترجع 0 لو فاضية.",
                "hint_ar": "اتأكد الأول if not grades: return 0 وبعدين return sum(grades) / len(grades).",
                "solution_code": "def average(*grades):\n    if not grades:\n        return 0\n    return sum(grades) / len(grades)\n\nprint(average(80, 90, 100))\nprint(average())",
                "output": "90.0\n0",
                "explain_ar": "*grades خلتنا نبعت 3 درجات أو 0 أو 100 بنفس الدالة!"
            },
            {
                "id": 20,
                "difficulty": "متوسط",
                "title_ar": "بطاقة مستخدم مرنة",
                "statement_ar": "اعمل دالة build_profile(name, **details) تطبع الاسم وبعدين كل تفصيلة اتبعتتلها.",
                "hint_ar": "لف على details.items() بحلقة for.",
                "solution_code": 'def build_profile(name, **details):\n    print(f"الاسم: {name}")\n    for k, v in details.items():\n        print(f"- {k}: {v}")\n\nbuild_profile("طارق", city="إسكندرية", level="جامد")',
                "output": "الاسم: طارق\n- city: إسكندرية\n- level: جامد",
                "explain_ar": "**details حولت أي بيانات إضافية لقاموس سهل تلف عليه."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "*args بتجمع القيم جوه الدالة في إيه؟",
                "options": ["tuple", "dict", "set", "int"],
                "answer": "tuple",
                "hint": "*args بتعمل tuple، و**kwargs بتعمل dict."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "def power(base, exp=2):\n    return base ** exp\nprint(power(5))",
                "options": ["25", "10", "5", "خطأ"],
                "answer": "25",
                "hint": "ما بعتناش exp، فاستخدم 2 الافتراضية (5^2 = 25)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الرمز عشان الدالة تستقبل أي عدد من key=value:",
                "code_before": "def config(",
                "code_after": "options):\n    return options",
                "answer": "**",
                "options": ["**", "*", "&", "@"],
                "hint": "نجمتين للقاموس kwargs."
            },
            {
                "kind": "mcq",
                "prompt_ar": "المتغير المحلي (Local Variable) بيتشاف فين؟",
                "options": ["جوه الدالة اللي اتعمل فيها بس", "في كل الملفات", "برا الدالة بس", "في أي حتة"],
                "answer": "جوه الدالة اللي اتعمل فيها بس",
                "hint": "بيخص أوضته (دالته) بس."
            }
        ]
    }
]
