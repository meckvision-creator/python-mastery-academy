# -*- coding: utf-8 -*-
"""Days 11 to 20 in natural Egyptian Arabic slang."""

DAYS_11_20 = [
    {
        "day": 11,
        "section": "flow_funcs",
        "icon": "⚡",
        "title_ar": "دوال lambda و map / filter والـ Recursion ببساطة",
        "title_en": "Lambda, map(), filter() & Recursion",
        "duration_min": 35,
        "story_analogy": "دالة lambda عاملة زي «رسالة واتساب سريعة في سطر واحد» بدل ما تكتب جواب رسمي بـ def! أما map() فزي «سير مصنع» بيعمل نفس الحركة على كل قطعة، وfilter() زي «المصفاة» اللي بتعدّي بس اللي ينجح في الشرط. والـ Recursion يعني دالة بتنده لنفسها على حتة أصغر لحد ما توصل للحل!",
        "concepts": [
            {
                "name_ar": "الدالة السريعة lambda",
                "explain_ar": "بتتكتب في سطر واحد: lambda المدخلات: النتيجة.",
                "code": "square = lambda x: x * x\nprint(square(6))\n\nwords = ['تفاحة', 'موز', 'فراولة']\nprint(sorted(words, key=lambda w: len(w)))",
                "output": "36\n['موز', 'تفاحة', 'فراولة']",
                "tip_ar": "أجمد استخدام لـ lambda هو جوه sorted() و map() و filter()."
            },
            {
                "name_ar": "map() و filter()",
                "explain_ar": "map بتغيّر كل عنصر، وfilter بتنقّي العناصر اللي شرطها صح بس.",
                "code": "nums = [1, 2, 3, 4, 5]\ndoubled = list(map(lambda x: x * 2, nums))\nevens = list(filter(lambda x: x % 2 == 0, nums))\nprint('مضاعفة:', doubled)\nprint('زوجية:', evens)",
                "output": "مضاعفة: [2, 4, 6, 8, 10]\nزوجية: [2, 4]",
                "tip_ar": "بنحط list() حوالين map و filter عشان نشوف النتيجة."
            },
            {
                "name_ar": "الاستدعاء الذاتي (Recursion)",
                "explain_ar": "دالة بتنده لنفسها لحد ما توصل لـ «شرط الوقوف» (Base Case) عشان ما تفضلش تلف للأبد.",
                "code": "def factorial(n):\n    if n <= 1:          # شرط الوقوف\n        return 1\n    return n * factorial(n - 1)\n\nprint('مضروب 5 =', factorial(5))",
                "output": "مضروب 5 = 120",
                "tip_ar": "5! = 5 × 4 × 3 × 2 × 1 = 120."
            }
        ],
        "problems": [
            {
                "id": 21,
                "difficulty": "سهل",
                "title_ar": "تصفية الناجحين بـ filter و lambda",
                "statement_ar": "عندك الدرجات [45, 80, 62, 30, 95]. هات الناجحين (60 وأكتر) بـ filter و lambda.",
                "hint_ar": "list(filter(lambda g: g >= 60, grades))",
                "solution_code": "grades = [45, 80, 62, 30, 95]\npassed = list(filter(lambda g: g >= 60, grades))\nprint('الناجحين:', passed)",
                "output": "الناجحين: [80, 62, 95]",
                "explain_ar": "المصفاة filter سابت بس اللي درجته 60 أو أكتر."
            },
            {
                "id": 22,
                "difficulty": "متوسط",
                "title_ar": "حساب فيبوناتشي بالـ Recursion",
                "statement_ar": "اكتب دالة fib(n) تجيب الرقم رقم n في فيبوناتشي (0, 1, 1, 2, 3, 5, 8) وجرب fib(6).",
                "hint_ar": "لو n <= 1 رجّع n، غير كده رجّع fib(n-1) + fib(n-2).",
                "solution_code": "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint('fib(6) =', fib(6))",
                "output": "fib(6) = 8",
                "explain_ar": "كل رقم هو مجموع الرقمين اللي قبله لحد ما نوقف عند 0 و 1."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "add = lambda a, b: a + b\nprint(add(3, 7))",
                "options": ["10", "37", "None", "خطأ"],
                "answer": "10",
                "hint": "lambda بترجع النتيجة لوحدها من غير return."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه أهم شرط في أي دالة Recursion عشان ما تعلّقش للأبد؟",
                "options": ["شرط الوقوف (Base Case)", "استخدام print", "استخدام break", "متغير عام"],
                "answer": "شرط الوقوف (Base Case)",
                "hint": "من غيره هتفضل تنده لنفسها للأبد!"
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة بتاعة الدالة السريعة في سطر واحد:",
                "code_before": "triple = ",
                "code_after": " x: x * 3",
                "answer": "lambda",
                "options": ["lambda", "def", "inline", "quick"],
                "hint": "اسمها لامدا."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب lambda بتاخد x وترجع x + 1:",
                "answer": "lambda x: x + 1",
                "alt_answers": ["lambda x:x+1", "lambda x: x+1"],
                "hint": "lambda المتغير: التعبير"
            }
        ]
    },
    {
        "day": 12,
        "section": "data_structures",
        "icon": "📋",
        "title_ar": "القوائم (Lists): شنطة الضهر اللي بتشيل كل حاجة",
        "title_en": "Lists: CRUD, Slicing & Sorting",
        "duration_min": 35,
        "story_analogy": "القائمة (List) عاملة زي «شنطة ضهر» مرتبة بين قوسين مربعين [ ]: تزوّد فيها حاجات (append)، تطلع منها آخر حاجة (pop)، ترتبها (sort)، أو تعدّ اللي جواها (len)!",
        "concepts": [
            {
                "name_ar": "الإضافة والحذف والتعديل",
                "explain_ar": "القائمة مرنة وتقدر تعدلها: بتزود بـ append، وتمسح بـ remove أو pop.",
                "code": 'tasks = ["مذاكرة", "جيم"]\ntasks.append("قراءة")\ntasks[0] = "مذاكرة بايثون"\ndone = tasks.pop()\nprint("الباقي:", tasks, "| اللي خلص:", done)',
                "output": "الباقي: ['مذاكرة بايثون', 'جيم'] | اللي خلص: قراءة",
                "tip_ar": "pop() بتمسح آخر حاجة وترجعهالك في إيدك في نفس الوقت!"
            },
            {
                "name_ar": "الترتيب والحسابات السريعة",
                "explain_ar": "بايثون مدياك أدوات جاهزة: len()، sum()، min()، max()، و sort().",
                "code": 'scores = [70, 95, 82, 60]\nscores.sort(reverse=True)\nprint("مرتبة:", scores)\nprint("الأعلى:", max(scores), "المجموع:", sum(scores))',
                "output": "مرتبة: [95, 82, 70, 60]\nالأعلى: 95 المجموع: 307",
                "tip_ar": "sort() بتعدل القائمة نفسها، أما sorted(list) فبترجعلك نسخة جديدة مرتبة وتسيب الأصل زي ما هو."
            }
        ],
        "problems": [
            {
                "id": 23,
                "difficulty": "سهل",
                "title_ar": "أكبر رقمين في القائمة",
                "statement_ar": "عندك [12, 45, 7, 89, 34]. اطبع أكبر رقمين فيهم.",
                "hint_ar": "رتبها من الكبير للصغير بـ sorted(..., reverse=True) وخد أول اتنين [:2].",
                "solution_code": "nums = [12, 45, 7, 89, 34]\ntop2 = sorted(nums, reverse=True)[:2]\nprint('أكبر رقمين:', top2)",
                "output": "أكبر رقمين: [89, 45]",
                "explain_ar": "[:2] بتجيب أول عنصرين بعد الترتيب التنازلي."
            },
            {
                "id": 24,
                "difficulty": "متوسط",
                "title_ar": "تظبيط شنطة السوبر ماركت",
                "statement_ar": "ابدأ بـ cart = [\"عيش\", \"لبن\", \"بيض\"]. زوّد \"جبنة\"، شيل \"لبن\"، واطبع عدد الحاجات.",
                "hint_ar": "استخدم append وبعدين remove وبعدين len.",
                "solution_code": 'cart = ["عيش", "لبن", "بيض"]\ncart.append("جبنة")\ncart.remove("لبن")\nprint(cart, "العدد:", len(cart))',
                "output": "['عيش', 'بيض', 'جبنة'] العدد: 3",
                "explain_ar": "remove بتمسح بالاسم، إنما pop بتمسح بالموقع."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الدالة اللي بتزود عنصر في آخر القائمة:",
                "code_before": "items = [1, 2]\nitems.",
                "code_after": "(3)",
                "answer": "append",
                "options": ["append", "push", "add", "insert_end"],
                "hint": "بتبدأ بـ app..."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "a = [10, 20, 30, 40]\nprint(a[1:3])",
                "options": ["[20, 30]", "[10, 20, 30]", "[20, 30, 40]", "[10, 20]"],
                "answer": "[20, 30]",
                "hint": "بيبدأ من رقم 1 (20) ويقف قبل رقم 3 (40)."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه الفرق بين sort() و sorted()؟",
                "options": ["sort بتعدل القائمة الأصلية، وsorted بترجع نسخة جديدة", "مفيش فرق", "sorted للأرقام بس", "sort بتمسح المكرر"],
                "answer": "sort بتعدل القائمة الأصلية، وsorted بترجع نسخة جديدة",
                "hint": "استخدم sorted لو عايز تحافظ على الأصل."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب كود بايثون يجيب عدد العناصر في قائمة اسمها nums:",
                "answer": "len(nums)",
                "alt_answers": [],
                "hint": "دالة الطول len(...)"
            }
        ]
    },
    {
        "day": 13,
        "section": "data_structures",
        "icon": "🔒",
        "title_ar": "الصفوف الثابتة (Tuples) والمجموعات (Sets)",
        "title_en": "Tuples (Immutable) & Sets (Unique)",
        "duration_min": 30,
        "story_analogy": "الـ Tuple عامل زي «علبة متبرشمة» بين قوسين مدورين ( ) — ما تقدرش تغير اللي جواها بعد ما تتقفل، فعشان كده سريعة وأمان للحاجات الثابتة! أما الـ Set بين قوسين { } فعاملة زي «نادي VIP ما يدخّلش نفس الشخص مرتين» — بتشيل أي تكرار لوحدها!",
        "concepts": [
            {
                "name_ar": "الـ Tuples وفكّها (Unpacking)",
                "explain_ar": "الـ Tuple مش بيتعدل، وتقدر تفك عناصره في متغيرات في سطر واحد.",
                "code": 'point = (30.04, 31.23)\nlat, lng = point\nprint(f"خط العرض: {lat} | خط الطول: {lng}")',
                "output": "خط العرض: 30.04 | خط الطول: 31.23",
                "tip_ar": "عشان تعمل tuple من عنصر واحد لازم تحط فاصلة: (5,) وإلا بايثون هتفتكره رقم عادي!"
            },
            {
                "name_ar": "المجموعات Sets والمشترك بينها",
                "explain_ar": "بتشيل المكرر فوراً، وتعرف تجيب المشترك (&) والكل (|) والفرق (-).",
                "code": 'a = {1, 2, 3, 3}\nb = {3, 4, 5}\nprint("من غير تكرار:", a)\nprint("المشترك:", a & b)\nprint("الكل:", a | b)',
                "output": "من غير تكرار: {1, 2, 3}\nالمشترك: {3}\nالكل: {1, 2, 3, 4, 5}",
                "tip_ar": "التدوير (x in my_set) أسرع بآلاف المرات من التدوير في List كبيرة!"
            }
        ],
        "problems": [
            {
                "id": 25,
                "difficulty": "سهل",
                "title_ar": "شيل الأرقام المكررة في سطر واحد",
                "statement_ar": "عندك [1, 2, 2, 3, 4, 4, 5]. شيل المكرر ورجعها قائمة جديدة.",
                "hint_ar": "حولها لـ set وبعدين list.",
                "solution_code": "nums = [1, 2, 2, 3, 4, 4, 5]\nunique = list(set(nums))\nprint(unique)",
                "output": "[1, 2, 3, 4, 5]",
                "explain_ar": "set() بتشيل أي تكرار في ثانية."
            },
            {
                "id": 26,
                "difficulty": "سهل",
                "title_ar": "المهارات المشتركة بين مبرمجين",
                "statement_ar": "مبرمج 1 يعرف {'Python', 'SQL', 'Git'} ومبرمج 2 يعرف {'Python', 'JS', 'Git'}. هات المشترك بينهم.",
                "hint_ar": "استخدم علامة &.",
                "solution_code": "dev1 = {'Python', 'SQL', 'Git'}\ndev2 = {'Python', 'JS', 'Git'}\nprint('المشترك:', dev1 & dev2)",
                "output": "المشترك: {'Python', 'Git'}",
                "explain_ar": "علامة & بتجيب اللي موجود في الاتنين مع بعض بس."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه أهم ميزة في المجموعة (Set)؟",
                "options": ["ما بتسمحش بالتكرار وسريعة جداً في البحث", "بترتب الكلام أبجدي دايماً", "ما ينفعش تزود عليها", "فيها مفاتيح وقيم"],
                "answer": "ما بتسمحش بالتكرار وسريعة جداً في البحث",
                "hint": "افتكر نادي الـ VIP."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "s = {1, 2, 2, 3, 3, 3}\nprint(len(s))",
                "options": ["3", "6", "1", "خطأ"],
                "answer": "3",
                "hint": "المجموعة شالت المكرر فاتبقى {1, 2, 3}."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ينفع نعدل عنصر جوه Tuple بعد ما نعملها؟",
                "options": ["لأ، عشان متبرشمة (Immutable)", "آه بـ append", "آه دايماً", "للأرقام بس"],
                "answer": "لأ، عشان متبرشمة (Immutable)",
                "hint": "الـ Tuple ثابتة مش بتتعدل."
            },
            {
                "kind": "match",
                "prompt_ar": "وصّل كل هيكل بيانات بأقواسه الصح:",
                "pairs": [
                    {"left": "List (قائمة مرنة)", "right": "[1, 2, 3]"},
                    {"left": "Tuple (صف متبرشم)", "right": "(1, 2, 3)"},
                    {"left": "Set (مجموعة بلا تكرار)", "right": "{1, 2, 3}"},
                    {"left": "Empty Set (مجموعة فاضية)", "right": "set()"}
                ]
            }
        ]
    },
    {
        "day": 14,
        "section": "data_structures",
        "icon": "📖",
        "title_ar": "القواميس (Dictionaries): مفتاح وقيمة (زي الأسماء على الموبايل)",
        "title_en": "Dictionaries & Nested Data",
        "duration_min": 35,
        "story_analogy": "القاموس (Dictionary) عامل زي «جهات الاتصال على موبايلك»! مش بتدوّر بالرقم (0, 1, 2)، لأ بتدوّر بالاسم (المفتاح Key) فيطلعلك رقم التليفون (القيمة Value) فوراً! وده أهم هيكل بيانات في الشغل والـ APIs.",
        "concepts": [
            {
                "name_ar": "عمل القاموس والقراءة الآمنة بـ get()",
                "explain_ar": "بنكتب {مفتاح: قيمة}. وget() أحسن من [ ] عشان مش بتضرب Error لو المفتاح مش موجود!",
                "code": 'user = {"name": "منى", "age": 24, "city": "القاهرة"}\nuser["job"] = "محللة بيانات"\nprint(user["name"])\nprint(user.get("phone", "مش متسجل"))',
                "output": "منى\nمش متسجل",
                "tip_ar": "استخدم get(key, default) دايماً عشان تتجنب KeyError!"
            },
            {
                "name_ar": "اللف على القاموس بـ items()",
                "explain_ar": "items() بتديك المفتاح والقيمة مع بعض في كل لفة.",
                "code": 'prices = {"قهوة": 30, "شاي": 15, "عصير": 40}\nfor item, price in prices.items():\n    print(f"{item}: {price} جنيه")',
                "output": "قهوة: 30 جنيه\nشاي: 15 جنيه\nعصير: 40 جنيه",
                "tip_ar": "عندك كمان keys() للمفاتيح بس، وvalues() للقيم بس."
            }
        ],
        "problems": [
            {
                "id": 27,
                "difficulty": "متوسط",
                "title_ar": "عدّاد تكرار الكلمات",
                "statement_ar": "عندك [\"مانجا\", \"موز\", \"مانجا\", \"عنب\", \"موز\", \"مانجا\"]. احسب كل فاكهة اتكررت كام مرة في قاموس.",
                "hint_ar": "استخدم counts[w] = counts.get(w, 0) + 1.",
                "solution_code": 'words = ["مانجا", "موز", "مانجا", "عنب", "موز", "مانجا"]\ncounts = {}\nfor w in words:\n    counts[w] = counts.get(w, 0) + 1\nprint(counts)',
                "output": "{'مانجا': 3, 'موز': 2, 'عنب': 1}",
                "explain_ar": "get(w, 0) بترجع 0 أول مرة نشوف الكلمة، وبعدين نزوّد 1."
            },
            {
                "id": 28,
                "difficulty": "سهل",
                "title_ar": "دمج قاموسين في واحد",
                "statement_ar": "ادمج {'a': 1} مع {'b': 2} في قاموس واحد بعلامة |.",
                "hint_ar": "اكتب d1 | d2.",
                "solution_code": "d1 = {'a': 1}\nd2 = {'b': 2}\nmerged = d1 | d2\nprint(merged)",
                "output": "{'a': 1, 'b': 2}",
                "explain_ar": "علامة | بتدمج القاموسين في قاموس جديد بشياكة."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": 'd = {"a": 10}\nprint(d.get("b", 0))',
                "options": ["0", "None", "10", "KeyError"],
                "answer": "0",
                "hint": "عشان 'b' مش موجودة، get رجعت القيمة الاحتياطية 0."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الدالة اللي بتجيب المفتاح والقيمة مع بعض:",
                "code_before": "for k, v in user.",
                "code_after": "():\n    print(k, v)",
                "answer": "items",
                "options": ["items", "pairs", "all", "entries"],
                "hint": "اسمها items()."
            },
            {
                "kind": "mcq",
                "prompt_ar": "هيحصل إيه لو كتبت d['missing'] والمفتاح مش موجود؟",
                "options": ["هيضرب KeyError", "هيرجع 0", "هيرجع None", "هيزوده لوحده"],
                "answer": "هيضرب KeyError",
                "hint": "عشان كده بنستخدم d.get('missing')."
            },
            {
                "kind": "type",
                "prompt_ar": 'اكتب كود بايثون يعمل قاموس اسمه car فيه "color" بقيمة "red":',
                "answer": 'car = {"color": "red"}',
                "alt_answers": ["car = {'color': 'red'}", 'car={"color":"red"}'],
                "hint": 'استخدم { "key": "value" }'
            }
        ]
    },
    {
        "day": 15,
        "section": "data_structures",
        "icon": "✨",
        "title_ar": "الـ Comprehensions: اعمل قوائم وقواميس في سطر واحد!",
        "title_en": "List, Dict & Set Comprehensions",
        "duration_min": 30,
        "story_analogy": "الـ Comprehension دي «الحركة السحرية» بتاعة بايثون! بدل ما تكتب 4 سطور (قائمة فاضية + for + if + append)، بتكتبها كلها في سطر واحد نضيف وأسرع!",
        "concepts": [
            {
                "name_ar": "List Comprehension مع شرط if",
                "explain_ar": "الشكل بتاعها: [النتيجة for العنصر in المجموعة if الشرط].",
                "code": "squares = [x ** 2 for x in range(1, 6)]\nevens = [x for x in range(1, 11) if x % 2 == 0]\nprint('المربعات:', squares)\nprint('الزوجية:', evens)",
                "output": "المربعات: [1, 4, 9, 16, 25]\nالزوجية: [2, 4, 6, 8, 10]",
                "tip_ar": "اقراها ببساطة: هات x^2 لكل x من 1 لـ 5."
            },
            {
                "name_ar": "Dict Comprehension",
                "explain_ar": "نفس الفكرة بالظبط بس بين قوسين {مفتاح: قيمة for ...}.",
                "code": 'names = ["علي", "نور", "سارة"]\nlengths = {n: len(n) for n in names}\nprint(lengths)',
                "output": "{'علي': 3, 'نور': 3, 'سارة': 4}",
                "tip_ar": "تحفة لتنظيف القواميس بسرعة."
            }
        ],
        "problems": [
            {
                "id": 29,
                "difficulty": "سهل",
                "title_ar": "تحويل الأسعار من دولار لجنيه مصري",
                "statement_ar": "عندك أسعار بالدولار [10, 25, 50]. حوّلهم لجنيه (× 50) بـ List Comprehension.",
                "hint_ar": "[p * 50 for p in prices]",
                "solution_code": "usd = [10, 25, 50]\negp = [p * 50 for p in usd]\nprint(egp)",
                "output": "[500, 1250, 2500]",
                "explain_ar": "سطر واحد شيك وأسرع من الحلقة العادية."
            },
            {
                "id": 30,
                "difficulty": "متوسط",
                "title_ar": "اعكس مفاتيح وقيم القاموس",
                "statement_ar": "عندك {'a': 1, 'b': 2, 'c': 3}. اعكسهم لـ {1: 'a', 2: 'b', 3: 'c'} بـ Dict Comprehension.",
                "hint_ar": "{v: k for k, v in d.items()}",
                "solution_code": "d = {'a': 1, 'b': 2, 'c': 3}\nrev = {v: k for k, v in d.items()}\nprint(rev)",
                "output": "{1: 'a', 2: 'b', 3: 'c'}",
                "explain_ar": "بدّلنا مكان المفتاح k والقيمة v في سطر واحد."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "res = [x * 10 for x in range(1, 4)]\nprint(res)",
                "options": ["[10, 20, 30]", "[10, 20, 30, 40]", "[0, 10, 20]", "[1, 2, 3]"],
                "answer": "[10, 20, 30]",
                "hint": "range(1, 4) هي 1 و 2 و 3 مضروبين في 10."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الشرط عشان ناخد الأرقام الأكبر من 5 بس:",
                "code_before": "big = [n for n in nums ",
                "code_after": " n > 5]",
                "answer": "if",
                "options": ["if", "where", "when", "filter"],
                "hint": "بنحط if في الآخر."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب List Comprehension تدينا [0, 1, 2, 3] باستخدام range(4):",
                "answer": "[x for x in range(4)]",
                "alt_answers": ["[i for i in range(4)]", "[n for n in range(4)]"],
                "hint": "[x for x in range(4)]"
            }
        ]
    },
    {
        "day": 16,
        "section": "data_structures",
        "icon": "🧠",
        "title_ar": "تحديات وخوارزميات هياكل البيانات",
        "title_en": "Data Structure Patterns & Algorithms",
        "duration_min": 40,
        "story_analogy": "النهارده بنربط كل اللي اتعلمناه عشان نحل مسائل حقيقية بتتسأل في الإنترفيو: زي «إزاي تجيب رقمين مجموعهم يساوي هدف معين (Two Sum)» وإزاي تعدّ التكرارات في سطر واحد!",
        "concepts": [
            {
                "name_ar": "خوارزمية Two Sum المشهورة بالقاموس",
                "explain_ar": "بدل ما تلف حلقتين جوه بعض، بنحفظ كل رقم عدّينا عليه في قاموس ونسأل عن الباقي (target - num) فوراً!",
                "code": "def two_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        need = target - n\n        if need in seen:\n            return [seen[need], i]\n        seen[n] = i\n\nprint(two_sum([2, 7, 11, 15], 9))",
                "output": "[0, 1]",
                "tip_ar": "التدوير في القاموس بياخد خطوة واحدة O(1) مهما كانت القائمة ضخمة!"
            },
            {
                "name_ar": "أداة Counter الجاهزة",
                "explain_ar": "بدل ما تكتب حلقة عشان تعدّ، Counter بتعدّلك أي حاجة وتجيبلك الأكتر تكراراً في سطر واحد!",
                "code": 'from collections import Counter\nc = Counter("banana")\nprint(c.most_common(2))',
                "output": "[('a', 3), ('n', 2)]",
                "tip_ar": "مكتبة collections فيها كنوز جاهزة في بايثون."
            }
        ],
        "problems": [
            {
                "id": 31,
                "difficulty": "متوسط",
                "title_ar": "أكتر حرف متكرر في كلمة",
                "statement_ar": "اعرف أكتر حرف متكرر في كلمة \"programming\" باستخدام Counter.",
                "hint_ar": "استخدم Counter(word).most_common(1)[0].",
                "solution_code": 'from collections import Counter\nword = "programming"\ntop = Counter(word).most_common(1)[0]\nprint("الأكتر تكراراً:", top)',
                "output": "الأكتر تكراراً: ('r', 2)",
                "explain_ar": "most_common(1) بتجيب أكتر حرف متكرر وعدده."
            },
            {
                "id": 32,
                "difficulty": "متوسط",
                "title_ar": "ترتيب الطلبة حسب الدرجة",
                "statement_ar": "عندك قائمة قواميس للطلبة. رتبهم من الأعلى للأقل.",
                "hint_ar": "استخدم sorted(students, key=lambda s: s['score'], reverse=True).",
                "solution_code": 'students = [{"name": "علي", "score": 78}, {"name": "ندى", "score": 95}, {"name": "زيد", "score": 84}]\nranked = sorted(students, key=lambda s: s["score"], reverse=True)\nprint([s["name"] for s in ranked])',
                "output": "['ندى', 'زيد', 'علي']",
                "explain_ar": "جمعنا sorted و lambda و List Comprehension في 3 سطور بس!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ليه بنستخدم dict أو set في البحث السريع بدل list؟",
                "options": ["عشان البحث فيهم فوري O(1) مهما كبر الحجم", "عشان بياخدوا مساحة أقل دايماً", "عشان list ما فيهاش in", "مفيش فرق"],
                "answer": "عشان البحث فيهم فوري O(1) مهما كبر الحجم",
                "hint": "القائمة بتدور واحد واحد، إنما القاموس بينط على المفتاح على طول."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "from collections import Counter\nprint(Counter('aab')['a'])",
                "options": ["2", "1", "3", "0"],
                "answer": "2",
                "hint": "حرف 'a' اتكرر مرتين."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أنهي دالة بتدمج عنصرين من قائمتين مع بعض في أزواج؟",
                "options": ["zip()", "join()", "merge()", "pair()"],
                "answer": "zip()",
                "hint": "زي سوستة الجاكيت (Zipper)!"
            }
        ]
    },
    {
        "day": 17,
        "section": "files_errors",
        "icon": "🛡️",
        "title_ar": "اصطياد الأخطاء وحماية البرنامج (try / except)",
        "title_en": "Error Handling: try, except, finally & raise",
        "duration_min": 30,
        "story_analogy": "جملة try / except عاملة زي «شبكة الأمان» تحت لاعب السيرك! لو المستخدم قسم على صفر أو كتب كلام مكان الرقم، بدل ما البرنامج يضرب ويقفل في وشه، الشبكة (except) بتلحقه وتطلعله رسالة شيك!",
        "concepts": [
            {
                "name_ar": "try / except / else / finally",
                "explain_ar": "بنحط الكود اللي ممكن يضرب جوه try، ونعالجه في except، وfinally بتشتغل دايماً في الآخر.",
                "code": 'try:\n    num = int("abc")\nexcept ValueError:\n    print("من فضلك اكتب رقم صح يا غالي!")\nfinally:\n    print("خلصنا المحاولة.")',
                "output": "من فضلك اكتب رقم صح يا غالي!\nخلصنا المحاولة.",
                "tip_ar": "حدد نوع الخطأ دايماً (زي ValueError أو ZeroDivisionError)."
            },
            {
                "name_ar": "إطلاق خطأ بإيدك بـ raise",
                "explain_ar": "لو عايز تمنع رقم مش منطقي (زي عمر بالسالب)، ارمي خطأ واضح بـ raise.",
                "code": 'def set_age(age):\n    if age < 0:\n        raise ValueError("السن مينفعش يكون بالسالب!")\n    return age\n\ntry:\n    set_age(-5)\nexcept ValueError as e:\n    print("مسكنا الخطأ:", e)',
                "output": "مسكنا الخطأ: السن مينفعش يكون بالسالب!",
                "tip_ar": "as e بتديك رسالة الخطأ عشان تطبعها أو تسجلها."
            }
        ],
        "problems": [
            {
                "id": 33,
                "difficulty": "سهل",
                "title_ar": "دالة قسمة أمان مش بتضرب أبداً",
                "statement_ar": "اعمل دالة safe_div(a, b) تقسم a على b، ولو b صفر ترجع \"مينفعش نقسم على صفر\".",
                "hint_ar": "استخدم try و except ZeroDivisionError.",
                "solution_code": 'def safe_div(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "مينفعش نقسم على صفر"\n\nprint(safe_div(10, 2))\nprint(safe_div(10, 0))',
                "output": "5.0\nمينفعش نقسم على صفر",
                "explain_ar": "مسكنا ZeroDivisionError بأمان من غير ما البرنامج يقف."
            },
            {
                "id": 34,
                "difficulty": "متوسط",
                "title_ar": "قراءة رقم من قاموس بأمان",
                "statement_ar": "امسك KeyError و ValueError مع بعض لما تحوّل قيمة من قاموس لـ int.",
                "hint_ar": "اكتب except (KeyError, ValueError):",
                "solution_code": 'data = {"price": "مش معروف"}\ntry:\n    val = int(data["price"])\nexcept (KeyError, ValueError) as err:\n    print("خطأ بيانات:", type(err).__name__)',
                "output": "خطأ بيانات: ValueError",
                "explain_ar": "تقدر تمسك أكتر من نوع خطأ مع بعض جوه أقواس ( )."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه الخطأ اللي بيحصل لما تقسم 10 / 0؟",
                "options": ["ZeroDivisionError", "ValueError", "KeyError", "IndexError"],
                "answer": "ZeroDivisionError",
                "hint": "اسمه واضح: القسمة على صفر."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة اللي بتشتغل دايماً سواء حصل خطأ ولا لأ:",
                "code_before": "try:\n    x = 1\nexcept:\n    pass\n",
                "code_after": ":\n    print('done')",
                "answer": "finally",
                "options": ["finally", "always", "end", "after"],
                "hint": "معناها «في الآخر»."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه الكلمة اللي بترمي بيها خطأ بإيدك؟",
                "options": ["raise", "throw", "error", "stop"],
                "answer": "raise",
                "hint": "في بايثون اسمها raise."
            }
        ]
    },
    {
        "day": 18,
        "section": "files_errors",
        "icon": "📁",
        "title_ar": "قراءة وكتابة الملفات (TXT & CSV)",
        "title_en": "File I/O: open(), with Context & CSV",
        "duration_min": 35,
        "story_analogy": "المتغيرات بتتمسح أول ما تقفل البرنامج، بس الملفات عاملة زي «الكراسة» اللي بتكتب فيها وتقفلها عشان تلاقيها بكره! وكلمة with عاملة زي «الباب الأوتوماتيك» اللي بيقفل الملف لوحده بعد ما تخلص عشان ما تنساهوش مفتوح.",
        "concepts": [
            {
                "name_ar": "الكتابة والقراءة الآمنة بـ with open()",
                "explain_ar": "الأوضاع: 'w' للكتابة (بيمسح القديم ويكتب)، 'a' للتزويد في الآخر، 'r' للقراءة.",
                "code": 'with open("notes.txt", "w", encoding="utf-8") as f:\n    f.write("اليوم 18: اتعلمت الملفات!\\n")\n\nwith open("notes.txt", "r", encoding="utf-8") as f:\n    print(f.read())',
                "output": "اليوم 18: اتعلمت الملفات!",
                "tip_ar": 'حط دايماً encoding="utf-8" عشان العربي يتحفظ سليم مش طلاسم!'
            },
            {
                "name_ar": "جداول إكسل CSV",
                "explain_ar": "مكتبة csv الجاهزة بتقرأ وتكتب جداول CSV بسهولة.",
                "code": 'import csv\nrows = [["الاسم", "الدرجة"], ["أحمد", 95], ["ليلى", 98]]\nprint("جهّزنا", len(rows) - 1, "سجل CSV")',
                "output": "جهّزنا 2 سجل CSV",
                "tip_ar": "csv.DictReader بتقرأ كل صف كقاموس باسم العمود — تحفة في الشغل!"
            }
        ],
        "problems": [
            {
                "id": 35,
                "difficulty": "سهل",
                "title_ar": "تزويد سطر جديد من غير ما تمسح القديم",
                "statement_ar": "إيه الوضع الصح عشان تزوّد سطر في آخر ملف log.txt من غير ما تمسح اللي فات؟",
                "hint_ar": "وضع Append بحرف a.",
                "solution_code": 'with open("log.txt", "a", encoding="utf-8") as f:\n    f.write("تم تسجيل الدخول بنجاح\\n")',
                "output": "(السطر بيتزود في آخر log.txt من غير مسح القديم)",
                "explain_ar": "'w' بتمسح القديم، أما 'a' فبتزود في الآخر."
            },
            {
                "id": 36,
                "difficulty": "متوسط",
                "title_ar": "عدّ السطور اللي فيها كلام بجد",
                "statement_ar": "اقرأ نص فيه سطور فاضية وعدّ بس السطور اللي فيها كلام فعلي.",
                "hint_ar": "استخدم line.strip() عشان تتأكد إنه مش فاضي.",
                "solution_code": 'content = "سطر 1\\n\\nسطر 2\\n   \\nسطر 3"\nnon_empty = [l for l in content.splitlines() if l.strip()]\nprint("السطور الفعلية:", len(non_empty))',
                "output": "السطور الفعلية: 3",
                "explain_ar": "strip() بتشيل المسافات فالسطر الفاضي بيتستبعد."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ليه بنستخدم with open(...) بدل open(...) لوحدها؟",
                "options": ["عشان بتقفل الملف لوحدها حتى لو حصل خطأ", "عشان بتكبّر الملف", "عشان بتمسح الملف", "مفيش فرق"],
                "answer": "عشان بتقفل الملف لوحدها حتى لو حصل خطأ",
                "hint": "افتكر الباب الأوتوماتيك."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الحرف بتاع التزويد في آخر الملف من غير مسح القديم:",
                "code_before": 'with open("data.txt", "',
                "code_after": '", encoding="utf-8") as f:',
                "answer": "a",
                "options": ["a", "w", "r", "x"],
                "hint": "اختصار Append."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه الترميز اللي بنحطه عشان العربي يتحفظ صح؟",
                "options": ["utf-8", "ascii", "latin1", "hex"],
                "answer": "utf-8",
                "hint": "الترميز العالمي UTF-8."
            }
        ]
    },
    {
        "day": 19,
        "section": "files_errors",
        "icon": "🌐",
        "title_ar": "الـ JSON والتاريخ والوقت (datetime) والـ Regex ببساطة",
        "title_en": "JSON, datetime & Regular Expressions",
        "duration_min": 35,
        "story_analogy": "الـ JSON هو «اللغة المشتركة» اللي كل المواقع والتطبيقات بتتكلم بيها مع بعض — وشبه قاموس بايثون بالظبط! وdatetime هي ساعتك ونتيجتك الذكية، والـ Regex عامل زي «المغناطيس» اللي بيسحب الأرقام أو الإيميلات من وسط كلام كتير!",
        "concepts": [
            {
                "name_ar": "تحويل القاموس لـ JSON والعكس",
                "explain_ar": "json.dumps() بتحول القاموس لنص JSON، وjson.loads() بترجعه قاموس بايثون.",
                "code": 'import json\nuser = {"name": "أحمد", "xp": 150}\ntext = json.dumps(user, ensure_ascii=False)\nback = json.loads(text)\nprint(text)\nprint(back["xp"])',
                "output": '{"name": "أحمد", "xp": 150}\n150',
                "tip_ar": "ensure_ascii=False بتخلي العربي يظهر واضح."
            },
            {
                "name_ar": "التاريخ والوقت بـ datetime",
                "explain_ar": "تعرف تاريخ النهارده وتزوّد أو تنقص أيام بـ timedelta.",
                "code": 'from datetime import date, timedelta\ntoday = date(2026, 12, 31)\nafter_30 = today + timedelta(days=30)\nprint("بعد 30 يوم:", after_30.isoformat())',
                "output": "بعد 30 يوم: 2027-01-30",
                "tip_ar": "strftime('%Y-%m-%d') بتظبط شكل التاريخ زي ما تحب."
            },
            {
                "name_ar": "سحب الأرقام بـ re (Regex)",
                "explain_ar": "re.findall(r'\\d+', text) بتسحبلك كل الأرقام من أي جملة فوراً!",
                "code": 'import re\nmsg = "الشقة بـ 2500000 جنيه والمساحة 150 متر"\nprint(re.findall(r"\\d+", msg))',
                "output": "['2500000', '150']",
                "tip_ar": "\\d+ معناها: رقم واحد أو أكتر ورا بعض."
            }
        ],
        "problems": [
            {
                "id": 37,
                "difficulty": "سهل",
                "title_ar": "اقرأ سعر من JSON جاي من API",
                "statement_ar": "عندك نص JSON: '{\"item\": \"Laptop\", \"price\": 1200}'. حوّله لقاموس واطبع السعر.",
                "hint_ar": "استخدم json.loads(...).",
                "solution_code": 'import json\nraw = \'{"item": "Laptop", "price": 1200}\'\ndata = json.loads(raw)\nprint("السعر:", data["price"])',
                "output": "السعر: 1200",
                "explain_ar": "json.loads حولت النص لقاموس بايثون حقيقي."
            },
            {
                "id": 38,
                "difficulty": "متوسط",
                "title_ar": "اسحب كل الأكواد اللي من 4 أرقام",
                "statement_ar": "اسحب الأرقام اللي من 4 خانات بس من \"كود 4821 وسنة 2026 ورقم 99\".",
                "hint_ar": "استخدم r'\\b\\d{4}\\b' مع re.findall.",
                "solution_code": 'import re\ntxt = "كود 4821 وسنة 2026 ورقم 99"\nprint(re.findall(r"\\b\\d{4}\\b", txt))',
                "output": "['4821', '2026']",
                "explain_ar": "\\d{4} بتمسك 4 أرقام بالظبط وبتسيب 99."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أنهي دالة بتحوّل نص JSON لقاموس بايثون؟",
                "options": ["json.loads()", "json.dumps()", "json.text()", "json.parse()"],
                "answer": "json.loads()",
                "hint": "loads = load string."
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "import re\nprint(re.findall(r'\\d+', 'A12 B34'))",
                "options": ["['12', '34']", "['1', '2', '3', '4']", "['A', 'B']", "1234"],
                "answer": "['12', '34']",
                "hint": "\\d+ بتلم الأرقام اللي ورا بعض."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الأداة اللي بنزوّد بيها أيام على التاريخ:",
                "code_before": "from datetime import date, ",
                "code_after": "\nprint(date.today() + timedelta(days=7))",
                "answer": "timedelta",
                "options": ["timedelta", "days", "clock", "span"],
                "hint": "معناها «فرق وقت»."
            }
        ]
    },
    {
        "day": 20,
        "section": "files_errors",
        "icon": "📦",
        "title_ar": "المكتبات والوحدات (import / pip / venv)",
        "title_en": "Modules, Packages, pip & Virtual Environments",
        "duration_min": 30,
        "story_analogy": "لو بتبني شقة، مش هتصنع الطوب والإسمنت بإيدك — بتشتريهم جاهزين! في بايثون كل ملف .py هو «وحدة» (Module)، وpip عامل زي «بلاي ستور» بتنزّل منه مكتبات جاهزة، والـ venv زي «أوضة معزولة» لكل مشروع عشان المكتبات ما تدخلش في بعض!",
        "concepts": [
            {
                "name_ar": "طرق الاستيراد import",
                "explain_ar": "تقدر تجيب المكتبة كلها، أو دالة واحدة بس منها.",
                "code": "import math\nfrom random import choice\n\nprint('جذر 81 =', math.sqrt(81))\nprint('اختيار عشوائي:', choice(['بايثون', 'بيانات', 'ذكاء']))",
                "output": "جذر 81 = 9.0\nاختيار عشوائي: بايثون",
                "tip_ar": "حط if __name__ == '__main__': عشان كود التجربة ما يشتغلش لو حد عمل import لملفك!"
            },
            {
                "name_ar": "البيئة المعزولة venv و pip",
                "explain_ar": "أهم 3 أوامر تيرمينال لأي مشروع بايثون نضيف:",
                "code": "# 1. اعمل أوضة معزولة للمشروع:\n# python -m venv .venv\n# 2. نزّل مكتبة:\n# pip install requests\n# 3. احفظ قايمة المكتبات:\n# pip freeze > requirements.txt\nprint('مشروعك كده نضيف ومترتب!')",
                "output": "مشروعك كده نضيف ومترتب!",
                "tip_ar": "ما ترفعش .venv على GitHub — حطه في .gitignore وارفع requirements.txt بس."
            }
        ],
        "problems": [
            {
                "id": 39,
                "difficulty": "سهل",
                "title_ar": "رمي زهر الطاولة (النرد)",
                "statement_ar": "هات randint من random واطبع رقم عشوائي من 1 لـ 6.",
                "hint_ar": "from random import randint وبعدين randint(1, 6).",
                "solution_code": "from random import randint\nroll = randint(1, 6)\nprint('الزهر جاب:', roll)",
                "output": "الزهر جاب: 4 (رقم عشوائي بين 1 و 6)",
                "explain_ar": "randint(1, 6) بتشمل 1 و 6."
            },
            {
                "id": 40,
                "difficulty": "سهل",
                "title_ar": "مساحة الدايرة بدقة",
                "statement_ar": "استخدم math.pi عشان تحسب مساحة دايرة نص قطرها 5.",
                "hint_ar": "math.pi * (5 ** 2)",
                "solution_code": "import math\nr = 5\narea = math.pi * (r ** 2)\nprint(f'المساحة: {area:.2f}')",
                "output": "المساحة: 78.54",
                "explain_ar": "مكتبة math جاهزة في بايثون من غير تثبيت."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه وظيفة pip في بايثون؟",
                "options": ["تثبيت وإدارة المكتبات الجاهزة", "تشغيل الكود", "كتابة تعليقات", "مسح المتغيرات"],
                "answer": "تثبيت وإدارة المكتبات الجاهزة",
                "hint": "زي البلاي ستور لمكتبات بايثون."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ليه بنعمل بيئة افتراضية (venv) لكل مشروع؟",
                "options": ["عشان نعزل مكتبات كل مشروع عن التاني", "عشان نسرّع النت", "عشان نمسح الأخطاء", "عشان نغير اللون"],
                "answer": "عشان نعزل مكتبات كل مشروع عن التاني",
                "hint": "كل مشروع في أوضته المعزولة."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الشرط اللي بيشغّل الكود بس لما تفتح الملف مباشرة:",
                "code_before": 'if __name__ == "',
                "code_after": '":\n    main()',
                "answer": "__main__",
                "options": ["__main__", "main", "__init__", "__start__"],
                "hint": "أوله وآخره شرطتين تحت."
            }
        ]
    }
]
