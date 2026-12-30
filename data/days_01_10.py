# -*- coding: utf-8 -*-
"""Days 1 to 10: Python Absolute Basics, Variables, Logic, Strings, Loops & Functions."""

DAYS_01_10 = [
    {
        "day": 1,
        "section": "basics",
        "icon": "🚀",
        "title_ar": "ما هي البرمجة؟ وأول كود لك بـ print()",
        "title_en": "Intro to Python, print() & Comments",
        "duration_min": 25,
        "story_analogy": "تخيّل أن الكمبيوتر «روبوت مطيع جداً لكنه لا يفهم إلا التعليمات الواضحة بالترتيب». لغة بايثون هي اللغة السهلة التي تكلمه بها! الأمر print() مثل مكبّر الصوت: أي شيء تضعه بداخله يخرج على الشاشة فوراً. أما التعليقات (#) فهي مثل «ملصق ملاحظات» تكتبه لنفسك على الورقة، والروبوت يتجاهله تماماً.",
        "concepts": [
            {
                "name_ar": "الطباعة على الشاشة بـ print()",
                "explain_ar": "نضع النص بين علامتي تنصيص (\"...\") أو ('...') داخل أقواس print() لكي يطبعه الكمبيوتر كما هو.",
                "code": 'print("أهلاً بك في عالم بايثون!")\nprint("عمري في البرمجة اليوم:", 1, "يوم")',
                "output": "أهلاً بك في عالم بايثون!\nعمري في البرمجة اليوم: 1 يوم",
                "tip_ar": "الأرقام لا تحتاج علامات تنصيص، أما الكلام (النصوص) فلازم يكون بين علامات تنصيص."
            },
            {
                "name_ar": "التعليقات Comments بعلامة #",
                "explain_ar": "أي سطر يبدأ بعلامة # لا ينفّذه الكمبيوتر، بل نكتبه لنشرح الكود لأنفسنا أو لزملائنا.",
                "code": '# هذا السطر مجرد ملاحظة ولن يظهر في النتيجة\nprint("بايثون سهلة جداً!")  # تعليق بجانب الكود',
                "output": "بايثون سهلة جداً!",
                "tip_ar": "استخدم التعليقات لشرح «لماذا» كتبت الكود، خصوصاً لما تكبر مشاريعك."
            },
            {
                "name_ar": "السطر الجديد \\n والفاصل sep",
                "explain_ar": "يمكنك النزول لسطر جديد داخل النص باستخدام \\n، أو تغيير الفاصل بين العناصر باستخدام sep.",
                "code": 'print("سطر أول\\nسطر ثاني")\nprint("2026", "12", "29", sep="-")',
                "output": "سطر أول\nسطر ثاني\n2026-12-29",
                "tip_ar": "الافتراضي في print هو مسافة واحدة بين العناصر، وsep يغيرها لأي رمز تريده."
            }
        ],
        "problems": [
            {
                "id": 1,
                "difficulty": "سهل",
                "title_ar": "بطاقة تعريف شخصية",
                "statement_ar": "اكتب برنامجاً يطبع اسمك وهدفك من تعلم بايثون في سطرين منفصلين.",
                "hint_ar": "استخدم أمرين print() أو استخدم \\n داخل print واحدة.",
                "solution_code": 'print("الاسم: أحمد")\nprint("الهدف: إتقان بايثون في 30 يوماً!")',
                "output": "الاسم: أحمد\nالهدف: إتقان بايثون في 30 يوماً!",
                "explain_ar": "كل استدعاء لدالة print() يطبع النص ثم ينزل تلقائياً لسطر جديد."
            },
            {
                "id": 2,
                "difficulty": "سهل",
                "title_ar": "تنسيق رقم هاتف",
                "statement_ar": "اطبع الأرقام 010 و 1234 و 5678 مفصولة بعلامة (-) باستخدام print واحدة فقط.",
                "hint_ar": "استخدم المعامل sep=\"-\" داخل print.",
                "solution_code": 'print("010", "1234", "5678", sep="-")',
                "output": "010-1234-5678",
                "explain_ar": "المعامل sep يضع العلامة التي تختارها بين كل عنصر والذي يليه."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما وظيفة الدالة print() في بايثون؟",
                "options": ["عرض النصوص أو القيم على الشاشة", "حذف ملف من الجهاز", "إنشاء متغير جديد", "إيقاف البرنامج"],
                "answer": "عرض النصوص أو القيم على الشاشة",
                "hint": "تخيّلها مثل مكبر الصوت."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": 'print("A", "B", "C", sep="-")',
                "options": ["A-B-C", "A B C", "ABC", "A,B,C"],
                "answer": "A-B-C",
                "hint": "sep تحدد الرمز الفاصل بين العناصر."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكود لكي يطبع كلمة Hello على الشاشة:",
                "code_before": "",
                "code_after": '("Hello")',
                "answer": "print",
                "options": ["print", "echo", "show", "write"],
                "hint": "دالة الطباعة الأساسية في بايثون."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أي رمز نستخدمه لكتابة تعليق (Comment) يتجاهله الكمبيوتر؟",
                "options": ["#", "//", "/*", "--"],
                "answer": "#",
                "hint": "في بايثون نستخدم علامة الشباك."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر بايثون يطبع كلمة Python (باستخدام علامتي تنصيص مزدوجة):",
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
        "title_ar": "المتغيرات (الصناديق السحرية) وأنواع البيانات",
        "title_en": "Variables & Core Data Types",
        "duration_min": 30,
        "story_analogy": "تخيّل غرفتك وفيها صناديق عليها ملصقات: صندوق اسمه «العمر» وبداخله الرقم 25، وصندوق اسمه «الاسم» وبداخله كلمة «سارة». هذا بالضبط هو المتغير (Variable)! يمكنك تغيير ما بداخل الصندوق في أي وقت، وبايثون ذكية تعرف نوع الشيء داخل الصندوق تلقائياً.",
        "concepts": [
            {
                "name_ar": "إنشاء المتغيرات",
                "explain_ar": "نكتب اسم الصندوق، ثم علامة (=)، ثم القيمة التي نريد حفظها بداخله.",
                "code": 'name = "عمر"\nage = 22\nscore = 95.5\nis_student = True\nprint(name, age, score, is_student)',
                "output": "عمر 22 95.5 True",
                "tip_ar": "اسم المتغير لا يبدأ برقم ولا يحتوي على مسافات؛ نستخدم _ مثل user_name."
            },
            {
                "name_ar": "الأنواع الأربعة الأساسية (Data Types)",
                "explain_ar": "كل قيمة لها نوع: int (رقم صحيح بدون كسر)، float (رقم عشري بفاصلة)، str (نص بين تنصيص)، bool (نعم/لا: True أو False).",
                "code": 'print(type(10))      # int\nprint(type(3.14))    # float\nprint(type("مرحبا")) # str\nprint(type(True))    # bool',
                "output": "<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>",
                "tip_ar": "دالة type() تخبرك فوراً ما نوع الشيء الموجود داخل الصندوق!"
            },
            {
                "name_ar": "إعادة التعيين (تبديل ما في الصندوق)",
                "explain_ar": "يمكنك استبدال القيمة القديمة بقيمة جديدة في أي لحظة.",
                "code": 'points = 10\npoints = points + 5\nprint("النقاط الآن:", points)',
                "output": "النقاط الآن: 15",
                "tip_ar": "علامة = في البرمجة تعني «احفظ القيمة في الصندوق» وليست «يساوي» الرياضية."
            }
        ],
        "problems": [
            {
                "id": 3,
                "difficulty": "سهل",
                "title_ar": "بطاقة منتج في متجر",
                "statement_ar": "احفظ اسم منتج (str) وسعره العشري (float) وهل هو متوفر أم لا (bool) في 3 متغيرات ثم اطبعها.",
                "hint_ar": "استخدم أسماء واضحة مثل product_name و price و in_stock.",
                "solution_code": 'product_name = "سماعة بلوتوث"\nprice = 49.99\nin_stock = True\nprint(product_name, price, in_stock)',
                "output": "سماعة بلوتوث 49.99 True",
                "explain_ar": "هكذا تمثل البيانات الحقيقية لأي متجر إلكتروني باستخدام 3 أنواع بيانات مختلفة."
            },
            {
                "id": 4,
                "difficulty": "سهل",
                "title_ar": "تبديل قيمتين في سطر واحد",
                "statement_ar": "لديك a = 5 و b = 10. بدّل قيمتيهما بحيث تصبح a = 10 و b = 5 بأسلوب بايثون الذكي.",
                "hint_ar": "في بايثون يمكنك كتابة a, b = b, a مباشرة!",
                "solution_code": 'a = 5\nb = 10\na, b = b, a\nprint("a =", a, "b =", b)',
                "output": "a = 10 b = 5",
                "explain_ar": "بايثون تسمح بتبديل قيم متغيرين في سطر واحد بدون الحاجة لمتغير ثالث مؤقت."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما نوع البيانات للقيمة 3.14 في بايثون؟",
                "options": ["float", "int", "str", "bool"],
                "answer": "float",
                "hint": "أي رقم به فاصلة عشرية هو float."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أي اسم متغير من الآتي غير صحيح (يسبب خطأ في بايثون)؟",
                "options": ["2name", "user_name", "_score", "age2"],
                "answer": "2name",
                "hint": "اسم المتغير لا يمكن أن يبدأ برقم."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "x = 4\nx = x + 6\nprint(x)",
                "options": ["10", "4", "6", "46"],
                "answer": "10",
                "hint": "نضيف 6 إلى قيمة x القديمة (4) ونحفظها في x."
            },
            {
                "kind": "match",
                "prompt_ar": "وصّل كل قيمة بنوع البيانات الصحيح في بايثون:",
                "pairs": [
                    {"left": "42", "right": "int (رقم صحيح)"},
                    {"left": "9.5", "right": "float (رقم عشري)"},
                    {"left": '"Hola"', "right": "str (نص)"},
                    {"left": "False", "right": "bool (منطقي)"}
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
        "title_ar": "أخذ الكلام من المستخدم input() والـ f-strings",
        "title_en": "User Input, Type Casting & f-strings",
        "duration_min": 30,
        "story_analogy": "الدالة input() مثل ميكروفون تعطيه للمستخدم وتنتظر جوابه! لكن انتبه لحيلة مهمة: الميكروفون يرجع كل شيء دائماً كنص (str) حتى لو كتب المستخدم رقماً مثل 25. لذلك نستخدم «محوّلات سحرية» مثل int() و float() لتحويل النص إلى رقم حقيقي يمكن جمعه!",
        "concepts": [
            {
                "name_ar": "قراءة إدخال المستخدم بـ input()",
                "explain_ar": "نكتب السؤال داخل input()، وما يكتبه المستخدم يُحفظ في المتغير.",
                "code": '# name = input("ما اسمك؟ ")\nname = "كريم"  # مثال لما سيكتبه المستخدم\nprint(f"أهلاً يا {name}! نورت الأكاديمية.")',
                "output": "أهلاً يا كريم! نورت الأكاديمية.",
                "tip_ar": "حرف f قبل علامة التنصيص (f-string) يسمح بوضع المتغيرات مباشرة داخل { }!"
            },
            {
                "name_ar": "تحويل الأنواع (Type Casting)",
                "explain_ar": "نحول النص إلى رقم صحيح بـ int()، وإلى عشري بـ float()، وإلى نص بـ str().",
                "code": 'age_text = "20"\nage_num = int(age_text)\nprint(f"بعد 5 سنوات سيصبح عمرك {age_num + 5}")',
                "output": "بعد 5 سنوات سيصبح عمرك 25",
                "tip_ar": 'لو جمعت "20" + 5 بدون int() سيعطيك بايثون TypeError!'
            },
            {
                "name_ar": "تنسيق الأرقام داخل f-strings",
                "explain_ar": "يمكنك تقريب الأرقام العشرية لخانتين بكتابة :.2f داخل الأقواس.",
                "code": 'price = 19.5678\nprint(f"السعر النهائي: ${price:.2f}")',
                "output": "السعر النهائي: $19.57",
                "tip_ar": ":.2f مفيدة جداً في الفواتير والأسعار والعملات."
            }
        ],
        "problems": [
            {
                "id": 5,
                "difficulty": "سهل",
                "title_ar": "حاسبة العمر بالشهور",
                "statement_ar": "لديك متغير نصي years_str = \"25\". حوّله لرقم واحسب عدد الشهور (السنوات × 12) واطبع النتيجة بـ f-string.",
                "hint_ar": "استخدم int(years_str) * 12.",
                "solution_code": 'years_str = "25"\nmonths = int(years_str) * 12\nprint(f"عمرك بالشهور تقريباً: {months} شهراً")',
                "output": "عمرك بالشهور تقريباً: 300 شهراً",
                "explain_ar": "تحويل النص إلى int أولاً يمنع تكرار النص 12 مرة بدلاً من الضرب الحسابي."
            },
            {
                "id": 6,
                "difficulty": "سهل",
                "title_ar": "فاتورة مقهى سريعة",
                "statement_ar": "سعر القهوة 4.5 دولار، واشترى العميل 3 أكواب. اطبع الإجمالي مقرباً لخانتين عشريتين.",
                "hint_ar": "استخدم :.2f داخل f-string.",
                "solution_code": 'unit_price = 4.5\ncups = 3\ntotal = unit_price * cups\nprint(f"الإجمالي المطلوب: ${total:.2f}")',
                "output": "الإجمالي المطلوب: $13.50",
                "explain_ar": "التنسيق :.2f يضمن ظهور 13.50 بدلاً من 13.5."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما نوع البيانات الذي تُرجعه الدالة input() دائماً؟",
                "options": ["str (نص)", "int (رقم صحيح)", "float (عشري)", "bool (منطقي)"],
                "answer": "str (نص)",
                "hint": "حتى لو كتب المستخدم 50، input ترجع \"50\" كنص."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": 'a = "3"\nb = "4"\nprint(int(a) + int(b))',
                "options": ["7", "34", "خطأ", "12"],
                "answer": "7",
                "hint": "تم تحويل النصين إلى أرقام صحيحة قبل الجمع."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الحرف الناقص لتعمل الـ f-string بشكل صحيح:",
                "code_before": 'name = "Ali"\nprint(',
                "code_after": '"Hi {name}")',
                "answer": "f",
                "options": ["f", "s", "r", "p"],
                "hint": "تبدأ بحرف f اختصاراً لـ formatted."
            },
            {
                "kind": "type",
                "prompt_ar": 'اكتب تعبير بايثون يحوّل النص "45" إلى رقم صحيح:',
                "answer": 'int("45")',
                "alt_answers": ["int('45')"],
                "hint": 'استخدم دالة int(...)'
            }
        ]
    },
    {
        "day": 4,
        "section": "basics",
        "icon": "🧮",
        "title_ar": "العمليات الحسابية والمقارنات والمنطق",
        "title_en": "Arithmetic, Comparison & Logical Operators",
        "duration_min": 30,
        "story_analogy": "الكمبيوتر أسرع آلة حاسبة وحكم مباراة في العالم! يعرف يجمع ويطرح، ويعرف باقي القسمة (%) — مثل لما تقسم 7 تفاحات على طفلين، كل طفل يأخذ 3 ويتبقى 1! كما يعرف يسأل أسئلة نعم/لا باستخدام المقارنات والمنطق (and, or, not).",
        "concepts": [
            {
                "name_ar": "العمليات الحسابية الخاصة في بايثون",
                "explain_ar": "بالإضافة لـ (+ - * /)، لدينا القسمة الصحيحة (//)، باقي القسمة (%)، والأس (**).",
                "code": 'print("قسمة عادية:", 7 / 2)    # 3.5\nprint("قسمة صحيحة:", 7 // 2)   # 3\nprint("باقي القسمة:", 7 % 2)   # 1\nprint("الأس (2^3):", 2 ** 3)   # 8',
                "output": "قسمة عادية: 3.5\nقسمة صحيحة: 3\nباقي القسمة: 1\nالأس (2^3): 8",
                "tip_ar": "باقي القسمة (% 2) هي الطريقة الأشهر لمعرفة هل الرقم زوجي (الباقي 0) أم فردي (الباقي 1)!"
            },
            {
                "name_ar": "عوامل المقارنة (ترجع True أو False)",
                "explain_ar": "للمقارنة نستخدم == (هل يساوي؟)، != (هل لا يساوي؟)، >، <، >=، <=.",
                "code": 'age = 18\nprint(age == 18)  # True\nprint(age != 20)  # True\nprint(age > 21)   # False',
                "output": "True\nTrue\nFalse",
                "tip_ar": "تذكّر دائماً: = للحفظ، أما == للمقارنة!"
            },
            {
                "name_ar": "المنطق: and و or و not",
                "explain_ar": "and تحتاج أن يكون الشرطان صحيحين معاً. or يكفيها شرط واحد صحيح. not تعكس النتيجة.",
                "code": 'has_ticket = True\nhas_id = False\nprint("يدخل؟ (and):", has_ticket and has_id)\nprint("استثناء؟ (or):", has_ticket or has_id)\nprint("عكس:", not has_id)',
                "output": "يدخل؟ (and): False\nاستثناء؟ (or): True\nعكس: True",
                "tip_ar": "and صارمة جداً، أما or متساهلة ويكفيها واحد فقط يكون True."
            }
        ],
        "problems": [
            {
                "id": 7,
                "difficulty": "سهل",
                "title_ar": "هل الرقم زوجي أم فردي؟",
                "statement_ar": "اختبر الرقم 14 باستخدام باقي القسمة (%) واطبع True إذا كان زوجياً.",
                "hint_ar": "الرقم الزوجي يكون باقي قسمته على 2 يساوي 0.",
                "solution_code": "num = 14\nis_even = (num % 2 == 0)\nprint(is_even)",
                "output": "True",
                "explain_ar": "14 ÷ 2 = 7 والباقي 0، إذن التعبير num % 2 == 0 يعطي True."
            },
            {
                "id": 8,
                "difficulty": "سهل",
                "title_ar": "تحويل الدقائق إلى ساعات ودقائق",
                "statement_ar": "لديك 135 دقيقة. احسب كم ساعة كاملة وكم دقيقة متبقية باستخدام // و %.",
                "hint_ar": "الساعات = minutes // 60، والباقي = minutes % 60.",
                "solution_code": 'total_min = 135\nhours = total_min // 60\nrem = total_min % 60\nprint(f"{hours} ساعة و {rem} دقيقة")',
                "output": "2 ساعة و 15 دقيقة",
                "explain_ar": "القسمة الصحيحة // أعطتنا 2 ساعة كاملة، وباقي القسمة % أعطانا 15 دقيقة."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "print(10 // 3, 10 % 3)",
                "options": ["3 1", "3.33 1", "3 0", "1 3"],
                "answer": "3 1",
                "hint": "10 فيها ثلاث ثلاثات (3) ويتبقى 1."
            },
            {
                "kind": "output",
                "prompt_ar": "ما ناتج هذا التعبير المنطقي؟",
                "code": "print(5 > 2 and 10 < 3)",
                "options": ["False", "True", "5", "خطأ"],
                "answer": "False",
                "hint": "and تحتاج أن يكون الطرفان True معاً."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الرمز الصحيح للمقارنة (هل x تساوي 10؟):",
                "code_before": "x = 10\nprint(x ",
                "code_after": " 10)",
                "answer": "==",
                "options": ["==", "=", "!=", "<>"],
                "hint": "المقارنة تستخدم علامتي يساوي."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب تعبير بايثون يحسب 3 أُس 4 (3 مرفوعة للقوة 4):",
                "answer": "3 ** 4",
                "alt_answers": ["3**4"],
                "hint": "الأس في بايثون يُكتب بنجمتين **"
            }
        ]
    },
    {
        "day": 5,
        "section": "basics",
        "icon": "🚦",
        "title_ar": "اتخاذ القرار والشروط (if / elif / else)",
        "title_en": "Conditionals: if, elif, else & match-case",
        "duration_min": 35,
        "story_analogy": "الشروط مثل إشارة المرور! «إذا (if) كانت الإشارة خضراء -> امشِ، وإلا إذا (elif) كانت صفراء -> استعد، وإلا (else) -> توقف!». وفي بايثون نستخدم المسافة البادئة (4 مسافات) لنخبر الكمبيوتر أي الأوامر تتبع هذا الشرط.",
        "concepts": [
            {
                "name_ar": "جملة if / elif / else",
                "explain_ar": "بايثون تفحص الشروط من الأعلى للأسفل وتنفّذ أول شرط صحيح فقط.",
                "code": 'score = 85\nif score >= 90:\n    print("ممتاز 🏆")\nelif score >= 75:\n    print("جيد جداً 👍")\nelse:\n    print("حاول مرة أخرى 💪")',
                "output": "جيد جداً 👍",
                "tip_ar": "لا تنسَ النقطتين (:) في نهاية سطر if و elif و else، ولا تنسَ الـ 4 مسافات!"
            },
            {
                "name_ar": "الشرط المختصر في سطر واحد (Ternary)",
                "explain_ar": "للشروط البسيطة جداً يمكنك كتابة النتيجة في سطر واحد أنيق.",
                "code": 'age = 20\nstatus = "بالغ" if age >= 18 else "قاصر"\nprint(status)',
                "output": "بالغ",
                "tip_ar": "يقرأ بسلاسة: اختر «بالغ» لو العمر >= 18، وإلا «قاصر»."
            },
            {
                "name_ar": "المطابقة الحديثة match / case (بايثون 3.10+)",
                "explain_ar": "عندما تقارن متغيراً واحداً بعدة قيم محددة، match تجعل الكود مرتباً جداً.",
                "code": 'day = "الجمعة"\nmatch day:\n    case "الجمعة" | "السبت":\n        print("إجازة نهاية الأسبوع 🎉")\n    case _:\n        print("يوم عمل 💼")',
                "output": "إجازة نهاية الأسبوع 🎉",
                "tip_ar": "الرمز _ في case _ يعني «أي قيمة أخرى» مثل else."
            }
        ],
        "problems": [
            {
                "id": 9,
                "difficulty": "سهل",
                "title_ar": "نظام خصومات المتجر",
                "statement_ar": "إذا كانت قيمة المشتريات 500 أو أكثر يحصل العميل على خصم 20%، وإذا كانت 200 أو أكثر خصم 10%، وإلا لا خصم. احسب السعر النهائي لمبلغ 300.",
                "hint_ar": "ابدأ بالشرط الأكبر (500) أولاً ثم الأصغر (200).",
                "solution_code": 'amount = 300\nif amount >= 500:\n    discount = 0.20\nelif amount >= 200:\n    discount = 0.10\nelse:\n    discount = 0.0\nfinal_price = amount * (1 - discount)\nprint(f"السعر بعد الخصم: {final_price:.2f}")',
                "output": "السعر بعد الخصم: 270.00",
                "explain_ar": "300 ليست >= 500 لكنها >= 200، فيُطبق خصم 10% ليصبح السعر 270."
            },
            {
                "id": 10,
                "difficulty": "متوسط",
                "title_ar": "التحقق من السنة الكبيسة",
                "statement_ar": "السنة تكون كبيسة إذا قبلت القسمة على 400، أو قبلت على 4 ولم تقبل على 100. اختبر السنة 2024.",
                "hint_ar": "استخدم (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0).",
                "solution_code": 'year = 2024\nif (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):\n    print(f"{year} سنة كبيسة")\nelse:\n    print(f"{year} سنة عادية")',
                "output": "2024 سنة كبيسة",
                "explain_ar": "جمعنا بين الشروط والمنطق (and / or) لحل قاعدة تقويمية حقيقية."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": 'temp = 35\nif temp > 30:\n    print("حر")\nelif temp > 20:\n    print("معتدل")\nelse:\n    print("بارد")',
                "options": ["حر", "معتدل", "حر ثم معتدل", "بارد"],
                "answer": "حر",
                "hint": "بايثون تنفّذ أول شرط صحيح وتتجاهل الباقي."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية للشرط الثاني (وإلا إذا):",
                "code_before": "if x > 0:\n    print('+')\n",
                "code_after": " x < 0:\n    print('-')",
                "answer": "elif",
                "options": ["elif", "elseif", "else if", "orif"],
                "hint": "اختصار else if في بايثون من 4 حروف."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الذي يحدد الأوامر التابعة لجملة if في بايثون؟",
                "options": ["المسافة البادئة (Indentation)", "الأقواس المعكوفة { }", "كلمة end", "الفاصلة المنقوطة ;"],
                "answer": "المسافة البادئة (Indentation)",
                "hint": "نترك 4 مسافات قبل الأوامر داخل if."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر الشرط (بدون الجسم) للتحقق أن x أكبر من أو يساوي 18:",
                "answer": "if x >= 18:",
                "alt_answers": ["if x>=18:"],
                "hint": "لا تنسَ النقطتين : في النهاية."
            }
        ]
    },
    {
        "day": 6,
        "section": "basics",
        "icon": "✂️",
        "title_ar": "النصوص (Strings) وتقطيعها ودوالها السحرية",
        "title_en": "Strings, Indexing, Slicing & Methods",
        "duration_min": 35,
        "story_analogy": "تخيّل النص مثل «قطار من العربات»، كل حرف يجلس في عربة لها رقم! العربة الأولى رقمها دائماً 0 (وليس 1!). ويمكنك قصّ جزء من القطار (Slicing) أو تنظيف المسافات الزائدة أو البحث عن كلمة بضغطة زر.",
        "concepts": [
            {
                "name_ar": "الفهرسة والتقطيع (Indexing & Slicing)",
                "explain_ar": "العد يبدأ من 0 من اليسار، ومن -1 من اليمين! والتقطيع text[start:end] يأخذ من start حتى قبل end.",
                "code": 'word = "Python"\nprint(word[0])     # P (أول حرف)\nprint(word[-1])    # n (آخر حرف)\nprint(word[0:3])   # Pyt\nprint(word[::-1])  # nohtyP (عكس النص!)',
                "output": "P\nn\nPyt\nnohtyP",
                "tip_ar": "الحركة [::-1] هي أشهر خدعة في بايثون لعكس أي نص أو قائمة فوراً!"
            },
            {
                "name_ar": "أشهر دوال النصوص",
                "explain_ar": "النصوص لا تتعدل في مكانها (Immutable)، بل الدوال تُرجع نسخة جديدة معدّلة.",
                "code": 'msg = "  hello python world  "\nprint(msg.strip())\nprint(msg.strip().upper())\nprint(msg.strip().replace("python", "AI"))\nprint("python" in msg)',
                "output": "hello python world\nHELLO PYTHON WORLD\nhello AI world\nTrue",
                "tip_ar": "strip() تزيل المسافات الزائدة من الطرفين — مهمة جداً عند تنظيف مدخلات المستخدمين."
            },
            {
                "name_ar": "تقسيم النص ودمجه (split & join)",
                "explain_ar": "split() تقطّع الجملة إلى قائمة كلمات، وjoin() تلصق القائمة في جملة واحدة.",
                "code": 'csv_row = "أحمد,25,القاهرة"\nparts = csv_row.split(",")\nprint(parts)\nprint(" | ".join(parts))',
                "output": "['أحمد', '25', 'القاهرة']\nأحمد | 25 | القاهرة",
                "tip_ar": "split و join ستستخدمهما يومياً في تحليل البيانات والملفات."
            }
        ],
        "problems": [
            {
                "id": 11,
                "difficulty": "سهل",
                "title_ar": "هل الكلمة متناظرة (Palindrome)؟",
                "statement_ar": "تحقق هل الكلمة \"radar\" تُقرأ من اليمين مثل اليسار تماماً.",
                "hint_ar": "قارن الكلمة بنسختها المعكوسة word[::-1].",
                "solution_code": 'word = "radar"\nis_pal = (word == word[::-1])\nprint(f"هل {word} متناظرة؟ {is_pal}")',
                "output": "هل radar متناظرة؟ True",
                "explain_ar": "عكس \"radar\" هو \"radar\" أيضاً، فتكون النتيجة True."
            },
            {
                "id": 12,
                "difficulty": "متوسط",
                "title_ar": "استخراج اسم المستخدم من الإيميل",
                "statement_ar": "لديك الإيميل \"  Meck.Vision@Gmail.COM  \". نظّفه وحوّله لحروف صغيرة ثم استخرج الجزء الذي قبل علامة @.",
                "hint_ar": "استخدم strip().lower().split(\"@\")[0].",
                "solution_code": 'raw_email = "  Meck.Vision@Gmail.COM  "\nclean = raw_email.strip().lower()\nusername = clean.split("@")[0]\nprint("المستخدم:", username)',
                "output": "المستخدم: meck.vision",
                "explain_ar": "ربطنا 3 دوال معاً لتنظيف البيانات الحقيقية في سطرين فقط."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": 's = "Python"\nprint(s[1:4])',
                "options": ["yth", "Pyt", "ytho", "tho"],
                "answer": "yth",
                "hint": "الحرف 1 هو y، ونقف قبل الحرف 4 (o)."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا يرجع s[-1] للنص s = \"Code\"؟",
                "code": 's = "Code"\nprint(s[-1])',
                "options": ["e", "C", "d", "خطأ"],
                "answer": "e",
                "hint": "-1 يشير دائماً لآخر حرف."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الدالة التي تزيل المسافات من بداية ونهاية النص:",
                "code_before": 'text = "  hi  "\nprint(text.',
                "code_after": "())",
                "answer": "strip",
                "options": ["strip", "clean", "trim", "cut"],
                "hint": "اسمها في بايثون strip."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب تعبير التقطيع الذي يعكس النص المحفوظ في متغير s:",
                "answer": "s[::-1]",
                "alt_answers": ["s[ : : -1]"],
                "hint": "نقطتان ونقطتان و -1"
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
        "story_analogy": "لو طلب منك المعلم كتابة «أحب بايثون» 100 مرة، لن تكتب 100 سطر! حلقة for مثل «آلة النسخ» التي تعيد نفس العمل تلقائياً لكل عنصر أو عدد محدد من المرات باستخدام range().",
        "concepts": [
            {
                "name_ar": "التكرار بالأرقام مع range()",
                "explain_ar": "range(5) تعطيك الأرقام 0, 1, 2, 3, 4 (تقف دائماً قبل الرقم الأخير!).",
                "code": 'for i in range(1, 6):\n    print(f"اللفة رقم {i}")',
                "output": "اللفة رقم 1\nاللفة رقم 2\nاللفة رقم 3\nاللفة رقم 4\nاللفة رقم 5",
                "tip_ar": "يمكنك إضافة خطوة ثالثة: range(0, 10, 2) تعطي 0, 2, 4, 6, 8."
            },
            {
                "name_ar": "المرور على الحروف أو العناصر مع enumerate()",
                "explain_ar": "enumerate() تعطيك رقم الترتيب والعنصر معاً في نفس اللحظة!",
                "code": 'fruits = ["تفاح", "موز", "مانجو"]\nfor idx, fruit in enumerate(fruits, start=1):\n    print(f"{idx}. {fruit}")',
                "output": "1. تفاح\n2. موز\n3. مانجو",
                "tip_ar": "استخدم enumerate بدلاً من range(len(...)) — هذه من علامات مبرمج بايثون المحترف."
            },
            {
                "name_ar": "الحلقات المتداخلة (Nested Loops)",
                "explain_ar": "حلقة داخل حلقة، مثل ساعات ودقائق الساعة أو جدول الضرب!",
                "code": 'for row in range(1, 4):\n    print("*" * row)',
                "output": "*\n**\n***",
                "tip_ar": "في بايثون ضرب النص في رقم يكرره فوراً: \"*\" * 3 تعطي \"***\"."
            }
        ],
        "problems": [
            {
                "id": 13,
                "difficulty": "سهل",
                "title_ar": "مجموع الأرقام من 1 إلى 100",
                "statement_ar": "استخدم حلقة for لحساب مجموع كل الأرقام من 1 إلى 100.",
                "hint_ar": "ابدأ بـ total = 0 وأضف i في كل لفة.",
                "solution_code": "total = 0\nfor i in range(1, 101):\n    total += i\nprint('المجموع:', total)",
                "output": "المجموع: 5050",
                "explain_ar": "range(1, 101) تشمل 100 لأنها تقف قبل 101."
            },
            {
                "id": 14,
                "difficulty": "سهل",
                "title_ar": "جدول ضرب رقم 5",
                "statement_ar": "اطبع جدول ضرب 5 من 1 إلى 5 بشكل منسق.",
                "hint_ar": "استخدم for i in range(1, 6).",
                "solution_code": 'for i in range(1, 6):\n    print(f"5 × {i} = {5 * i}")',
                "output": "5 × 1 = 5\n5 × 2 = 10\n5 × 3 = 15\n5 × 4 = 20\n5 × 5 = 25",
                "explain_ar": "في كل لفة تتغير قيمة i ويُحسب حاصل الضرب تلقائياً."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "كم مرة ستدور هذه الحلقة؟",
                "code": "for i in range(3):\n    print(i)",
                "options": ["3 مرات (0, 1, 2)", "4 مرات (0, 1, 2, 3)", "3 مرات (1, 2, 3)", "مرتين"],
                "answer": "3 مرات (0, 1, 2)",
                "hint": "range(3) تبدأ من 0 وتقف قبل 3."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "s = 0\nfor n in range(2, 7, 2):\n    s += n\nprint(s)",
                "options": ["12", "10", "14", "6"],
                "answer": "12",
                "hint": "الأرقام هي 2 + 4 + 6 = 12."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الدالة التي تولّد أرقاماً من 0 إلى 4:",
                "code_before": "for i in ",
                "code_after": "(5):\n    print(i)",
                "answer": "range",
                "options": ["range", "list", "count", "loop"],
                "hint": "الدالة الشهيرة لتوليد مدى من الأرقام."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر بداية حلقة for تمر على الأرقام من 1 إلى 10 شاملة الـ 10:",
                "answer": "for i in range(1, 11):",
                "alt_answers": ["for x in range(1, 11):", "for n in range(1, 11):"],
                "hint": "لشمل 10 يجب أن يكون الرقم الثاني 11."
            }
        ]
    },
    {
        "day": 8,
        "section": "flow_funcs",
        "icon": "⏳",
        "title_ar": "حلقة while والتحكم بـ break و continue",
        "title_en": "while Loops, break, continue & pass",
        "duration_min": 30,
        "story_analogy": "حلقة while مثل «اللعب طالما ما زلت لديك حياة (Lives > 0)»! لا تعرف مسبقاً كم لفة ستدور، لكنها تستمر طالما الشرط صحيح. الأمر break مثل «زر الإيقاف الطارئ» يخرجك من الحلقة فوراً، أما continue فتقول: «تخطَّ هذه اللفة فقط وانتقل للتالية».",
        "concepts": [
            {
                "name_ar": "حلقة while والعد التنازلي",
                "explain_ar": "لازم تغيّر المتغير داخل الحلقة، وإلا ستدور للأبد (Infinite Loop)!",
                "code": 'count = 3\nwhile count > 0:\n    print(count)\n    count -= 1\nprint("انطلاق! 🚀")',
                "output": "3\n2\n1\nانطلاق! 🚀",
                "tip_ar": "count -= 1 هي اختصار أنيق لـ count = count - 1."
            },
            {
                "name_ar": "الفرق بين break و continue",
                "explain_ar": "break تُنهي الحلقة كلها فوراً، بينما continue تقفز للفة التالية فقط.",
                "code": 'for n in range(1, 6):\n    if n == 3:\n        continue  # تخطى 3 فقط\n    if n == 5:\n        break     # أوقف الحلقة تماماً\n    print(n)',
                "output": "1\n2\n4",
                "tip_ar": "استخدم while True: مع break داخلها في القوائم التفاعلية وألعاب التخمين."
            }
        ],
        "problems": [
            {
                "id": 15,
                "difficulty": "سهل",
                "title_ar": "البحث عن أول رقم يقبل القسمة على 7",
                "statement_ar": "ابحث في الأرقام من 20 إلى 50 عن أول رقم يقبل القسمة على 7 ثم أوقف الحلقة فوراً.",
                "hint_ar": "استخدم if n % 7 == 0 ثم break.",
                "solution_code": "for n in range(20, 51):\n    if n % 7 == 0:\n        print('أول رقم هو:', n)\n        break",
                "output": "أول رقم هو: 21",
                "explain_ar": "عند الوصول إلى 21 يطبعه ويخرج بـ break دون إضاعة وقت على باقي الأرقام."
            },
            {
                "id": 16,
                "difficulty": "متوسط",
                "title_ar": "مجموع أرقام عدد صحيح",
                "statement_ar": "باستخدام while، احسب مجموع خانات الرقم 472 (أي 4 + 7 + 2 = 13).",
                "hint_ar": "خذ آخر خانة بـ n % 10 ثم احذفها بـ n //= 10.",
                "solution_code": "n = 472\ntotal = 0\nwhile n > 0:\n    total += n % 10\n    n //= 10\nprint('مجموع الخانات:', total)",
                "output": "مجموع الخانات: 13",
                "explain_ar": "في كل لفة نأخذ الآحاد بـ % 10 ثم نزيلها بالقسمة الصحيحة // 10."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ماذا يفعل الأمر break داخل الحلقة؟",
                "options": ["يُنهي الحلقة فوراً ويخرج منها", "يتخطى اللفة الحالية فقط", "يعيد الحلقة من البداية", "لا يفعل شيئاً"],
                "answer": "يُنهي الحلقة فوراً ويخرج منها",
                "hint": "تخيّله مثل فرامل الطوارئ."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "for i in range(1, 5):\n    if i == 2:\n        continue\n    print(i, end=' ')",
                "options": ["1 3 4 ", "1 ", "1 2 3 4 ", "2 "],
                "answer": "1 3 4 ",
                "hint": "continue تخطت الطباعة عند i == 2 فقط."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الأمر الذي يتخطى اللفة الحالية دون إنهاء الحلقة:",
                "code_before": "if n % 2 == 0:\n    ",
                "code_after": "\nprint(n)",
                "answer": "continue",
                "options": ["continue", "break", "skip", "pass"],
                "hint": "معناها بالإنجليزية: استمر للفة التالية."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ماذا يحدث إذا لم نُغيّر شرط حلقة while أبداً وبقي True؟",
                "options": ["حلقة لا نهائية (Infinite Loop)", "تتوقف بعد 100 لفة تلقائياً", "لا تعمل إطلاقاً", "تُحذف من الذاكرة"],
                "answer": "حلقة لا نهائية (Infinite Loop)",
                "hint": "تظل تدور للأبد حتى توقف البرنامج."
            }
        ]
    },
    {
        "day": 9,
        "section": "flow_funcs",
        "icon": "⚙️",
        "title_ar": "الدوال (Functions): صناعة آلاتك الخاصة بـ def",
        "title_en": "Functions: def, Parameters & return",
        "duration_min": 35,
        "story_analogy": "الدالة مثل «خلاط العصير»! تضع بداخله فاكهة (Parameters)، يخلطها بخطواته المحفوظة، ثم يُخرج لك كوب عصير جاهز (return). بدلاً من إعادة كتابة نفس الكود 20 مرة، تكتب الدالة مرة واحدة وتناديها متى شئت!",
        "concepts": [
            {
                "name_ar": "تعريف الدالة واستدعاؤها",
                "explain_ar": "نستخدم الكلمة المفتاحية def ثم اسم الدالة ثم الأقواس () ونقطتين (:).",
                "code": 'def greet(name):\n    return f"أهلاً بك يا {name}!"\n\nmsg = greet("يوسف")\nprint(msg)',
                "output": "أهلاً بك يا يوسف!",
                "tip_ar": "الفرق الضخم: print تعرض على الشاشة فقط، أما return تُسلّمك النتيجة لتحفظها وتستخدمها في حسابات أخرى!"
            },
            {
                "name_ar": "إرجاع أكثر من قيمة",
                "explain_ar": "في بايثون تستطيع الدالة إرجاع قيمتين أو أكثر في نفس الوقت بفاصلة.",
                "code": "def min_max(a, b):\n    return (a, b) if a < b else (b, a)\n\nsmall, big = min_max(25, 12)\nprint('الأصغر:', small, 'الأكبر:', big)",
                "output": "الأصغر: 12 الأكبر: 25",
                "tip_ar": "مبدأ DRY في البرمجة يعني: Don't Repeat Yourself — لا تكرر نفسك، اجعلها دالة!"
            }
        ],
        "problems": [
            {
                "id": 17,
                "difficulty": "سهل",
                "title_ar": "دالة حساب مساحة المستطيل",
                "statement_ar": "اكتب دالة rect_area(width, height) تُرجع مساحة المستطيل، ثم اختبرها بالأرقام 8 و 5.",
                "hint_ar": "المساحة = width * height باستخدام return.",
                "solution_code": "def rect_area(width, height):\n    return width * height\n\nprint('المساحة:', rect_area(8, 5))",
                "output": "المساحة: 40",
                "explain_ar": "الدالة تستقبل العرض والارتفاع وتُرجع حاصل ضربهما."
            },
            {
                "id": 18,
                "difficulty": "متوسط",
                "title_ar": "دالة تحويل الحرارة (مئوي إلى فهرنهايت)",
                "statement_ar": "اكتب دالة c_to_f(c) تحوّل الدرجة المئوية إلى فهرنهايت بالمعادلة (c * 9/5) + 32 واختبرها بـ 25.",
                "hint_ar": "أرجع ناتج (c * 9 / 5) + 32.",
                "solution_code": "def c_to_f(c):\n    return (c * 9 / 5) + 32\n\nprint('25°C =', c_to_f(25), '°F')",
                "output": "25°C = 77.0 °F",
                "explain_ar": "الآن يمكنك تحويل أي درجة حرارة في سطر واحد بدلاً من إعادة المعادلة."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية لتعريف دالة جديدة في بايثون:",
                "code_before": "",
                "code_after": " add(a, b):\n    return a + b",
                "answer": "def",
                "options": ["def", "func", "function", "fn"],
                "hint": "اختصار define من 3 حروف."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "def double(x):\n    return x * 2\n\nprint(double(double(3)))",
                "options": ["12", "6", "9", "3"],
                "answer": "12",
                "hint": "double(3) تعطي 6، ثم double(6) تعطي 12."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ماذا تُرجع الدالة في بايثون إذا لم نكتب فيها جملة return؟",
                "options": ["None", "0", "False", "خطأ"],
                "answer": "None",
                "hint": "None تعني «لا شيء»."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب سطر return الذي يُرجع مجموع a و b:",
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
        "title_ar": "المعاملات الافتراضية و *args و **kwargs والنطاق (Scope)",
        "title_en": "Default Args, *args, **kwargs & Variable Scope",
        "duration_min": 35,
        "story_analogy": "المعامل الافتراضي مثل طلب قهوة: لو لم تقل «بدون سكر»، الباريستا يعملها لك «بسكر وسط» تلقائياً! أما *args فمثل حقيبة تتسع لأي عدد من الأرقام، و**kwargs مثل استمارة فيها أي عدد من المعلومات باسم وقيمة. والنطاق (Scope) يعني: ما يحدث داخل غرفة الدالة يبقى داخلها!",
        "concepts": [
            {
                "name_ar": "المعاملات الافتراضية (Default Parameters)",
                "explain_ar": "تعطي للمعامل قيمة احتياطية تُستخدم فقط لو لم يرسلها المستخدم.",
                "code": 'def order_coffee(size="وسط", sugar=1):\n    return f"قهوة {size} مع {sugar} سكر"\n\nprint(order_coffee())\nprint(order_coffee("كبير", 0))',
                "output": "قهوة وسط مع 1 سكر\nقهوة كبير مع 0 سكر",
                "tip_ar": "المعاملات الافتراضية تأتي دائماً بعد المعاملات الإجبارية."
            },
            {
                "name_ar": "*args و **kwargs (عدد غير محدود من المدخلات)",
                "explain_ar": "*args تجمع أي عدد من القيم في Tuple، و**kwargs تجمع أي عدد من الأزواج key=value في قاموس.",
                "code": 'def sum_all(*nums):\n    return sum(nums)\n\ndef show_info(**info):\n    print(info)\n\nprint(sum_all(10, 20, 30, 40))\nshow_info(name="سلمى", role="مبرمجة")',
                "output": "100\n{'name': 'سلمى', 'role': 'مبرمجة'}",
                "tip_ar": "النجمة * والنجمتان ** هما السر، أما الاسمان args و kwargs فهما مجرد عرف شائع."
            },
            {
                "name_ar": "النطاق المحلي والعام (Local vs Global Scope)",
                "explain_ar": "المتغير الذي تُنشئه داخل دالة هو «محلي» لا يُرى خارجها، بينما المتغير خارجها «عام».",
                "code": 'x = "عام"\ndef test():\n    x = "محلي داخل الدالة"\n    print(x)\n\ntest()\nprint(x)',
                "output": "محلي داخل الدالة\nعام",
                "tip_ar": "الأفضل دائماً تمرير القيم كمعاملات وإرجاعها بـ return بدلاً من تعديل المتغيرات العامة."
            }
        ],
        "problems": [
            {
                "id": 19,
                "difficulty": "متوسط",
                "title_ar": "دالة حساب المتوسط لأي عدد من الدرجات",
                "statement_ar": "اكتب دالة average(*grades) تحسب متوسط أي عدد من الدرجات وتُرجع 0 إذا لم يُرسل لها شيء.",
                "hint_ar": "تحقق أولاً if not grades: return 0 ثم return sum(grades) / len(grades).",
                "solution_code": "def average(*grades):\n    if not grades:\n        return 0\n    return sum(grades) / len(grades)\n\nprint(average(80, 90, 100))\nprint(average())",
                "output": "90.0\n0",
                "explain_ar": "*grades سمحت لنا بإرسال 3 درجات أو 0 أو 100 درجة بنفس الدالة!"
            },
            {
                "id": 20,
                "difficulty": "متوسط",
                "title_ar": "منشئ بطاقة مستخدم مرنة",
                "statement_ar": "اكتب دالة build_profile(name, **details) تطبع الاسم ثم كل تفصيل إضافي أُرسل لها.",
                "hint_ar": "مرّ على details.items() بحلقة for.",
                "solution_code": 'def build_profile(name, **details):\n    print(f"الاسم: {name}")\n    for k, v in details.items():\n        print(f"- {k}: {v}")\n\nbuild_profile("طارق", city="القاهرة", level="متقدم")',
                "output": "الاسم: طارق\n- city: القاهرة\n- level: متقدم",
                "explain_ar": "**details حولت أي معاملات مسماة إلى قاموس سهل التكرار عليه."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما نوع البيانات الذي تجمعه *args داخل الدالة؟",
                "options": ["tuple", "dict", "set", "int"],
                "answer": "tuple",
                "hint": "*args تجمع القيم المرتبة في tuple، أما **kwargs فتجمعها في dict."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "def power(base, exp=2):\n    return base ** exp\nprint(power(5))",
                "options": ["25", "10", "5", "خطأ"],
                "answer": "25",
                "hint": "لأننا لم نرسل exp، استخدم القيمة الافتراضية 2 (5^2 = 25)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الرمز لكي تستقبل الدالة أي عدد من المعاملات المسماة (key=value):",
                "code_before": "def config(",
                "code_after": "options):\n    return options",
                "answer": "**",
                "options": ["**", "*", "&", "@"],
                "hint": "نجمتان للقاموس kwargs."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أين يمكن الوصول للمتغير المحلي (Local Variable)؟",
                "options": ["داخل الدالة التي أُنشئ فيها فقط", "في كل الملفات", "خارج الدالة فقط", "في أي مكان قبل تعريفه"],
                "answer": "داخل الدالة التي أُنشئ فيها فقط",
                "hint": "المتغير المحلي يخص غرفته (دالته) فقط."
            }
        ]
    }
]
