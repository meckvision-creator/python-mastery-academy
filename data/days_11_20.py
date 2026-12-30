# -*- coding: utf-8 -*-
"""Days 11 to 20: Lambda/Recursion, Lists, Tuples, Sets, Dicts, Comprehensions, Exceptions, Files, JSON & Modules."""

DAYS_11_20 = [
    {
        "day": 11,
        "section": "flow_funcs",
        "icon": "⚡",
        "title_ar": "دوال lambda و map / filter والـ Recursion المبسط",
        "title_en": "Lambda, map(), filter() & Recursion",
        "duration_min": 35,
        "story_analogy": "دالة lambda مثل «ملاحظة سريعة في سطر واحد» بدلاً من كتابة خطاب رسمي بـ def! أما map() فمثل «سير مصنع» يطبّق نفس العملية على كل قطعة، وfilter() مثل «المصفاة» التي تُبقي فقط ما ينجح في الاختبار. والـ Recursion هو دالة تنادي نفسها على نسخة أصغر من المشكلة حتى تصل للحل!",
        "concepts": [
            {
                "name_ar": "الدالة المجهولة السريعة lambda",
                "explain_ar": "تُكتب في سطر واحد: lambda المدخلات: النتيجة.",
                "code": "square = lambda x: x * x\nprint(square(6))\n\nwords = ['تفاحة', 'موز', 'فراولة']\nprint(sorted(words, key=lambda w: len(w)))",
                "output": "36\n['موز', 'تفاحة', 'فراولة']",
                "tip_ar": "أقوى استخدام لـ lambda هو تمريرها لـ sorted() و map() و filter()."
            },
            {
                "name_ar": "map() و filter()",
                "explain_ar": "map تحوّل كل عنصر، وfilter تختار العناصر التي تحقق شرطاً فقط.",
                "code": "nums = [1, 2, 3, 4, 5]\ndoubled = list(map(lambda x: x * 2, nums))\nevens = list(filter(lambda x: x % 2 == 0, nums))\nprint('مضاعفة:', doubled)\nprint('زوجية:', evens)",
                "output": "مضاعفة: [2, 4, 6, 8, 10]\nزوجية: [2, 4]",
                "tip_ar": "نغلف ناتج map و filter بـ list() لكي نرى العناصر."
            },
            {
                "name_ar": "الاستدعاء الذاتي (Recursion)",
                "explain_ar": "دالة تنادي نفسها حتى تصل لـ «شرط التوقف» (Base Case) وإلا ستعلق للأبد.",
                "code": "def factorial(n):\n    if n <= 1:          # شرط التوقف\n        return 1\n    return n * factorial(n - 1)\n\nprint('مضروب 5 =', factorial(5))",
                "output": "مضروب 5 = 120",
                "tip_ar": "5! = 5 × 4 × 3 × 2 × 1 = 120."
            }
        ],
        "problems": [
            {
                "id": 21,
                "difficulty": "سهل",
                "title_ar": "تصفية الناجحين بـ filter و lambda",
                "statement_ar": "لديك الدرجات [45, 80, 62, 30, 95]. استخرج الدرجات التي 60 فأكثر باستخدام filter و lambda.",
                "hint_ar": "list(filter(lambda g: g >= 60, grades))",
                "solution_code": "grades = [45, 80, 62, 30, 95]\npassed = list(filter(lambda g: g >= 60, grades))\nprint('الناجحون:', passed)",
                "output": "الناجحون: [80, 62, 95]",
                "explain_ar": "المصفاة filter أبقت فقط على العناصر التي أعطت True."
            },
            {
                "id": 22,
                "difficulty": "متوسط",
                "title_ar": "حساب أرقام فيبوناتشي بالـ Recursion",
                "statement_ar": "اكتب دالة fib(n) ترجع الرقم رقم n في متتالية فيبوناتشي (0, 1, 1, 2, 3, 5, 8) واختبر fib(6).",
                "hint_ar": "إذا كان n <= 1 أرجع n، وإلا أرجع fib(n-1) + fib(n-2).",
                "solution_code": "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint('fib(6) =', fib(6))",
                "output": "fib(6) = 8",
                "explain_ar": "كل رقم هو مجموع الرقمين السابقين له حتى نصل لشرط التوقف 0 و 1."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "add = lambda a, b: a + b\nprint(add(3, 7))",
                "options": ["10", "37", "None", "خطأ"],
                "answer": "10",
                "hint": "lambda تُرجع ناتج التعبير تلقائياً بدون كلمة return."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الشرط الضروري في أي دالة Recursion لمنع التكرار اللانهائي؟",
                "options": ["شرط التوقف (Base Case)", "استخدام print", "استخدام break", "تعريف متغير عام"],
                "answer": "شرط التوقف (Base Case)",
                "hint": "بدون شرط التوقف ستنادي الدالة نفسها للأبد!"
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية لكتابة دالة سريعة في سطر واحد:",
                "code_before": "triple = ",
                "code_after": " x: x * 3",
                "answer": "lambda",
                "options": ["lambda", "def", "inline", "quick"],
                "hint": "اسمها مأخوذ من الحرف اليوناني لامدا."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب دالة lambda تأخذ x وترجع x + 1:",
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
        "title_ar": "القوائم (Lists): حقيبة الظهر المرنة",
        "title_en": "Lists: CRUD, Slicing & Sorting",
        "duration_min": 35,
        "story_analogy": "القائمة (List) مثل «حقيبة ظهر» مرتبة تضع فيها ما تشاء بين قوسين مربعين [ ]: تضيف أشياء جديدة (append)، تُخرج أشياء (pop)، ترتبها (sort)، أو تعدّها (len)!",
        "concepts": [
            {
                "name_ar": "الإضافة والحذف والتعديل",
                "explain_ar": "القوائم قابلة للتعديل (Mutable): نضيف بـ append/insert، ونحذف بـ remove/pop.",
                "code": 'tasks = ["مذاكرة", "رياضة"]\ntasks.append("قراءة")\ntasks[0] = "مذاكرة بايثون"\ndone = tasks.pop()\nprint("المتبقي:", tasks, "| المنجز:", done)',
                "output": "المتبقي: ['مذاكرة بايثون', 'رياضة'] | المنجز: قراءة",
                "tip_ar": "pop() تحذف آخر عنصر وترجعه لك في نفس الوقت!"
            },
            {
                "name_ar": "الترتيب والإحصاءات السريعة",
                "explain_ar": "بايثون تعطيك دوال جاهزة: len()، sum()، min()، max()، و sort().",
                "code": 'scores = [70, 95, 82, 60]\nscores.sort(reverse=True)\nprint("مرتبة:", scores)\nprint("الأعلى:", max(scores), "المجموع:", sum(scores))',
                "output": "مرتبة: [95, 82, 70, 60]\nالأعلى: 95 المجموع: 307",
                "tip_ar": "sort() تعدل القائمة نفسها، أما sorted(list) فتُرجع نسخة جديدة مرتبة."
            }
        ],
        "problems": [
            {
                "id": 23,
                "difficulty": "سهل",
                "title_ar": "أكبر رقمين في القائمة",
                "statement_ar": "لديك [12, 45, 7, 89, 34]. اطبع أكبر رقمين فيها.",
                "hint_ar": "رتبها تنازلياً بـ sorted(..., reverse=True) وخذ أول عنصرين [:2].",
                "solution_code": "nums = [12, 45, 7, 89, 34]\ntop2 = sorted(nums, reverse=True)[:2]\nprint('أكبر رقمين:', top2)",
                "output": "أكبر رقمين: [89, 45]",
                "explain_ar": "التقطيع [:2] يأخذ العنصرين الأولين بعد الترتيب التنازلي."
            },
            {
                "id": 24,
                "difficulty": "متوسط",
                "title_ar": "تنظيف قائمة تسوق",
                "statement_ar": "ابدأ بـ cart = [\"خبز\", \"حليب\", \"بيض\"]. أضف \"جبن\"، احذف \"حليب\"، ثم اطبع عدد العناصر النهائي.",
                "hint_ar": "استخدم append ثم remove ثم len.",
                "solution_code": 'cart = ["خبز", "حليب", "بيض"]\ncart.append("جبن")\ncart.remove("حليب")\nprint(cart, "العدد:", len(cart))',
                "output": "['خبز', 'بيض', 'جبن'] العدد: 3",
                "explain_ar": "remove تحذف بالقيمة، بينما pop تحذف بالموقع (index)."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الدالة التي تضيف عنصراً لنهاية القائمة:",
                "code_before": "items = [1, 2]\nitems.",
                "code_after": "(3)",
                "answer": "append",
                "options": ["append", "push", "add", "insert_end"],
                "hint": "تبدأ بـ app..."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "a = [10, 20, 30, 40]\nprint(a[1:3])",
                "options": ["[20, 30]", "[10, 20, 30]", "[20, 30, 40]", "[10, 20]"],
                "answer": "[20, 30]",
                "hint": "يبدأ من الموقع 1 (20) ويقف قبل الموقع 3 (40)."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الفرق بين sort() و sorted()؟",
                "options": ["sort تعدّل القائمة الأصلية، وsorted تُرجع قائمة جديدة", "لا يوجد فرق", "sorted للأرقام فقط", "sort تحذف المكرر"],
                "answer": "sort تعدّل القائمة الأصلية، وsorted تُرجع قائمة جديدة",
                "hint": "استخدم sorted عندما تريد الاحتفاظ بالأصل كما هو."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب تعبير بايثون يعطي عدد العناصر في قائمة اسمها nums:",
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
        "title_ar": "الصفوف (Tuples) والمجموعات (Sets)",
        "title_en": "Tuples (Immutable) & Sets (Unique)",
        "duration_min": 30,
        "story_analogy": "الصف (Tuple) مثل «لوح زجاجي مختوم» بين قوسين دائريين ( ) — لا يمكنك تعديله بعد صنعه، لذلك هو أسرع وآمن للإحداثيات والثوابت! أما المجموعة (Set) بين قوسين { } فمثل «نادي حصري لا يسمح بدخول نفس الشخص مرتين» — تزيل التكرار تلقائياً!",
        "concepts": [
            {
                "name_ar": "الصفوف Tuples وتفكيكها (Unpacking)",
                "explain_ar": "الصف غير قابل للتعديل (Immutable)، ويمكن تفكيك عناصره في متغيرات بسطر واحد.",
                "code": 'point = (30.04, 31.23)\nlat, lng = point\nprint(f"خط العرض: {lat} | خط الطول: {lng}")',
                "output": "خط العرض: 30.04 | خط الطول: 31.23",
                "tip_ar": "لعمل tuple من عنصر واحد لازم تضع فاصلة: (5,) وإلا سيعتبرها بايثون رقماً عادياً!"
            },
            {
                "name_ar": "المجموعات Sets وعمليات الرياضيات",
                "explain_ar": "تحذف التكرار فوراً وتدعم التقاطع (&) والاتحاد (|) والفرق (-).",
                "code": 'a = {1, 2, 3, 3}\nb = {3, 4, 5}\nprint("بدون تكرار:", a)\nprint("المشترك:", a & b)\nprint("الكل:", a | b)',
                "output": "بدون تكرار: {1, 2, 3}\nالمشترك: {3}\nالكل: {1, 2, 3, 4, 5}",
                "tip_ar": "البحث (x in my_set) أسرع بآلاف المرات من البحث في List كبيرة!"
            }
        ],
        "problems": [
            {
                "id": 25,
                "difficulty": "سهل",
                "title_ar": "إزالة الأرقام المكررة في سطر واحد",
                "statement_ar": "لديك القائمة [1, 2, 2, 3, 4, 4, 5]. احذف التكرارات وأرجعها قائمة جديدة.",
                "hint_ar": "حوّلها إلى set ثم إلى list.",
                "solution_code": "nums = [1, 2, 2, 3, 4, 4, 5]\nunique = list(set(nums))\nprint(unique)",
                "output": "[1, 2, 3, 4, 5]",
                "explain_ar": "set() تحذف كل تكرار فوراً بذكاء."
            },
            {
                "id": 26,
                "difficulty": "سهل",
                "title_ar": "المهارات المشتركة بين مبرمجين",
                "statement_ar": "مبرمج 1 يعرف {'Python', 'SQL', 'Git'} ومبرمج 2 يعرف {'Python', 'JS', 'Git'}. اطبع المهارات المشتركة فقط.",
                "hint_ar": "استخدم علامة التقاطع &.",
                "solution_code": "dev1 = {'Python', 'SQL', 'Git'}\ndev2 = {'Python', 'JS', 'Git'}\nprint('المشترك:', dev1 & dev2)",
                "output": "المشترك: {'Python', 'Git'}",
                "explain_ar": "التقاطع & يعيد فقط العناصر الموجودة في المجموعتين معاً."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما الميزة الأساسية للمجموعة (Set) في بايثون؟",
                "options": ["لا تسمح بتكرار العناصر وسريعة جداً في البحث", "تُرتب العناصر أبجدياً دائماً", "لا يمكن الإضافة إليها", "تستخدم مفاتيح وقيم"],
                "answer": "لا تسمح بتكرار العناصر وسريعة جداً في البحث",
                "hint": "تذكّر النادي الحصري الذي يمنع التكرار."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "s = {1, 2, 2, 3, 3, 3}\nprint(len(s))",
                "options": ["3", "6", "1", "خطأ"],
                "answer": "3",
                "hint": "المجموعة تحذف المكرر فيتبقى {1, 2, 3}."
            },
            {
                "kind": "mcq",
                "prompt_ar": "هل يمكن تعديل عنصر داخل Tuple بعد إنشائها؟",
                "options": ["لا، لأنها غير قابلة للتعديل (Immutable)", "نعم، باستخدام append", "نعم، دائماً", "فقط للأرقام"],
                "answer": "لا، لأنها غير قابلة للتعديل (Immutable)",
                "hint": "الـ Tuple مثل اللوح المختوم."
            },
            {
                "kind": "match",
                "prompt_ar": "وصّل كل هيكل بيانات بأقواسه الصحيحة:",
                "pairs": [
                    {"left": "List (قائمة مرنة)", "right": "[1, 2, 3]"},
                    {"left": "Tuple (صف ثابت)", "right": "(1, 2, 3)"},
                    {"left": "Set (مجموعة بلا تكرار)", "right": "{1, 2, 3}"},
                    {"left": "Empty Set (مجموعة فارغة)", "right": "set()"}
                ]
            }
        ]
    },
    {
        "day": 14,
        "section": "data_structures",
        "icon": "📖",
        "title_ar": "القواميس (Dictionaries): مفتاح وقيمة (Key → Value)",
        "title_en": "Dictionaries & Nested Data",
        "duration_min": 35,
        "story_analogy": "القاموس (Dictionary) مثل «دليل الهاتف»! لا تبحث برقم السطر (0, 1, 2)، بل تبحث بالاسم (المفتاح Key) ليظهر لك رقم الهاتف (القيمة Value) فوراً! وهو أهم هيكل بيانات في الويب والـ JSON والـ APIs.",
        "concepts": [
            {
                "name_ar": "إنشاء القاموس والقراءة الآمنة بـ get()",
                "explain_ar": "نكتب {مفتاح: قيمة}. والدالة get() أفضل من [ ] لأنها لا تسبب خطأ إذا كان المفتاح غير موجود!",
                "code": 'user = {"name": "منى", "age": 24, "city": "الرياض"}\nuser["job"] = "محللة بيانات"\nprint(user["name"])\nprint(user.get("phone", "غير مسجل"))',
                "output": "منى\nغير مسجل",
                "tip_ar": "استخدم get(key, default) دائماً لتجنب خطأ KeyError!"
            },
            {
                "name_ar": "التكرار على القاموس بـ items()",
                "explain_ar": "items() تعطيك المفتاح والقيمة معاً في كل لفة.",
                "code": 'prices = {"قهوة": 15, "شاي": 10, "عصير": 20}\nfor item, price in prices.items():\n    print(f"{item}: {price} جنيه")',
                "output": "قهوة: 15 جنيه\nشاي: 10 جنيه\nعصير: 20 جنيه",
                "tip_ar": "لديك أيضاً keys() للمفاتيح فقط، وvalues() للقيم فقط."
            }
        ],
        "problems": [
            {
                "id": 27,
                "difficulty": "متوسط",
                "title_ar": "عدّاد تكرار الكلمات",
                "statement_ar": "لديك القائمة [\"تفاح\", \"موز\", \"تفاح\", \"عنب\", \"موز\", \"تفاح\"]. احسب كم مرة تكررت كل فاكهة في قاموس.",
                "hint_ar": "استخدم counts[w] = counts.get(w, 0) + 1.",
                "solution_code": 'words = ["تفاح", "موز", "تفاح", "عنب", "موز", "تفاح"]\ncounts = {}\nfor w in words:\n    counts[w] = counts.get(w, 0) + 1\nprint(counts)',
                "output": "{'تفاح': 3, 'موز': 2, 'عنب': 1}",
                "explain_ar": "get(w, 0) ترجع 0 في أول مرة نرى فيها الكلمة، ثم نضيف 1."
            },
            {
                "id": 28,
                "difficulty": "سهل",
                "title_ar": "دمج قاموسين",
                "statement_ar": "ادمج القاموسين {'a': 1} و {'b': 2} في قاموس واحد باستخدام عامل الدمج |.",
                "hint_ar": "في بايثون 3.9+ نكتب d1 | d2.",
                "solution_code": "d1 = {'a': 1}\nd2 = {'b': 2}\nmerged = d1 | d2\nprint(merged)",
                "output": "{'a': 1, 'b': 2}",
                "explain_ar": "عامل | يدمج قاموسين في قاموس جديد بأناقة."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": 'd = {"a": 10}\nprint(d.get("b", 0))',
                "options": ["0", "None", "10", "KeyError"],
                "answer": "0",
                "hint": "لأن 'b' غير موجودة، ترجع get القيمة الاحتياطية 0."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الدالة التي تُرجع المفاتيح والقيم معاً للتكرار عليها:",
                "code_before": "for k, v in user.",
                "code_after": "():\n    print(k, v)",
                "answer": "items",
                "options": ["items", "pairs", "all", "entries"],
                "hint": "اسمها items()."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ماذا يحدث لو كتبت d['missing'] وكان المفتاح غير موجود؟",
                "options": ["يحدث خطأ KeyError", "يرجع 0", "يرجع None", "يضيف المفتاح تلقائياً"],
                "answer": "يحدث خطأ KeyError",
                "hint": "لذلك نفضل d.get('missing')."
            },
            {
                "kind": "type",
                "prompt_ar": 'اكتب كود بايثون ينشئ قاموساً اسمه car فيه المفتاح "color" بقيمة "red":',
                "answer": 'car = {"color": "red"}',
                "alt_answers": ["car = {'color': 'red'}", 'car={"color":"red"}'],
                "hint": 'استخدم الأقواس { "key": "value" }'
            }
        ]
    },
    {
        "day": 15,
        "section": "data_structures",
        "icon": "✨",
        "title_ar": "الـ Comprehensions: كتابة القوائم والقواميس في سطر واحد!",
        "title_en": "List, Dict & Set Comprehensions",
        "duration_min": 30,
        "story_analogy": "الـ Comprehension هي «العصا السحرية» الخاصة ببايثون! بدلاً من كتابة 4 أسطر (إنشاء قائمة فارغة + حلقة for + شرط if + append)، تكتبها كلها في سطر واحد واضح وأسرع في التنفيذ!",
        "concepts": [
            {
                "name_ar": "List Comprehension مع شرط if",
                "explain_ar": "الصيغة: [النتيجة for العنصر in المجموعة if الشرط].",
                "code": "squares = [x ** 2 for x in range(1, 6)]\nevens = [x for x in range(1, 11) if x % 2 == 0]\nprint('المربعات:', squares)\nprint('الزوجية:', evens)",
                "output": "المربعات: [1, 4, 9, 16, 25]\nالزوجية: [2, 4, 6, 8, 10]",
                "tip_ar": "اقرأها من اليسار لليمين: خذ x^2 لكل x في المدى من 1 إلى 5."
            },
            {
                "name_ar": "Dict Comprehension",
                "explain_ar": "نفس الفكرة تماماً لكن بين قوسين {مفتاح: قيمة for ...}.",
                "code": 'names = ["علي", "نور", "سارة"]\nlengths = {n: len(n) for n in names}\nprint(lengths)',
                "output": "{'علي': 3, 'نور': 3, 'سارة': 4}",
                "tip_ar": "ممتازة لتحويل البيانات وتنظيف القواميس بسرعة."
            }
        ],
        "problems": [
            {
                "id": 29,
                "difficulty": "سهل",
                "title_ar": "تحويل الأسعار من دولار لجنيه",
                "statement_ar": "لديك أسعار بالدولار [10, 25, 50]. حوّلها بضربها في 50 باستخدام List Comprehension.",
                "hint_ar": "[p * 50 for p in prices]",
                "solution_code": "usd = [10, 25, 50]\negp = [p * 50 for p in usd]\nprint(egp)",
                "output": "[500, 1250, 2500]",
                "explain_ar": "سطر واحد أنيق وأسرع من الحلقة التقليدية."
            },
            {
                "id": 30,
                "difficulty": "متوسط",
                "title_ar": "عكس مفاتيح وقيم القاموس",
                "statement_ar": "لديك {'a': 1, 'b': 2, 'c': 3}. اصنع قاموساً معكوساً {1: 'a', 2: 'b', 3: 'c'} بـ Dict Comprehension.",
                "hint_ar": "{v: k for k, v in d.items()}",
                "solution_code": "d = {'a': 1, 'b': 2, 'c': 3}\nrev = {v: k for k, v in d.items()}\nprint(rev)",
                "output": "{1: 'a', 2: 'b', 3: 'c'}",
                "explain_ar": "بدّلنا موضع المفتاح k والقيمة v داخل Dict Comprehension."
            }
        ],
        "quiz": [
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع هذا الكود؟",
                "code": "res = [x * 10 for x in range(1, 4)]\nprint(res)",
                "options": ["[10, 20, 30]", "[10, 20, 30, 40]", "[0, 10, 20]", "[1, 2, 3]"],
                "answer": "[10, 20, 30]",
                "hint": "range(1, 4) هي 1 و 2 و 3 مضروبة في 10."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الشرط لأخذ الأرقام الأكبر من 5 فقط:",
                "code_before": "big = [n for n in nums ",
                "code_after": " n > 5]",
                "answer": "if",
                "options": ["if", "where", "when", "filter"],
                "hint": "نستخدم if في نهاية الـ comprehension."
            },
            {
                "kind": "type",
                "prompt_ar": "اكتب List Comprehension تعطينا [0, 1, 2, 3] باستخدام range(4):",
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
        "story_analogy": "اليوم نربط كل ما تعلمناه في القوائم والقواميس والمجموعات لحل مسائل حقيقية تُسأل في مقابلات العمل: مثل «إيجاد رقمين مجموعهما يساوي هدفاً معيناً (Two Sum)» و«تجميع العناصر المتشابهة» و«الفرز المخصص»!",
        "concepts": [
            {
                "name_ar": "خوارزمية Two Sum الشهيرة بالقاموس",
                "explain_ar": "بدلاً من حلقتين بطيئتين، نحفظ كل رقم مررنا عليه في قاموس ونبحث عن المكمل (target - num) فوراً!",
                "code": "def two_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        need = target - n\n        if need in seen:\n            return [seen[need], i]\n        seen[n] = i\n\nprint(two_sum([2, 7, 11, 15], 9))",
                "output": "[0, 1]",
                "tip_ar": "البحث في القاموس يستغرق O(1) — أي خطوة واحدة فورية مهما كان حجم القائمة!"
            },
            {
                "name_ar": "أداة Counter الجاهزة من collections",
                "explain_ar": "بدلاً من كتابة حلقة للعدّ، Counter تعدّ لك أي شيء وتعطيك الأكثر تكراراً بسطر واحد!",
                "code": 'from collections import Counter\nc = Counter("banana")\nprint(c.most_common(2))',
                "output": "[('a', 3), ('n', 2)]",
                "tip_ar": "مكتبة collections كنز من هياكل البيانات الجاهزة في بايثون."
            }
        ],
        "problems": [
            {
                "id": 31,
                "difficulty": "متوسط",
                "title_ar": "أكثر حرف تكراراً في جملة",
                "statement_ar": "اعرف أكثر حرف تكراراً في كلمة \"programming\" باستخدام Counter.",
                "hint_ar": "استخدم Counter(word).most_common(1)[0].",
                "solution_code": 'from collections import Counter\nword = "programming"\ntop = Counter(word).most_common(1)[0]\nprint("الأكثر تكراراً:", top)',
                "output": "الأكثر تكراراً: ('r', 2)",
                "explain_ar": "most_common(1) تُرجع قائمة بأكثر عنصر تكراراً وعدده."
            },
            {
                "id": 32,
                "difficulty": "متوسط",
                "title_ar": "ترتيب الطلاب حسب الدرجة",
                "statement_ar": "لديك قائمة قواميس للطلاب. رتّبهم من الأعلى درجة للأقل.",
                "hint_ar": "استخدم sorted(students, key=lambda s: s['score'], reverse=True).",
                "solution_code": 'students = [{"name": "علي", "score": 78}, {"name": "ندى", "score": 95}, {"name": "زيد", "score": 84}]\nranked = sorted(students, key=lambda s: s["score"], reverse=True)\nprint([s["name"] for s in ranked])',
                "output": "['ندى', 'زيد', 'علي']",
                "explain_ar": "جمعنا بين sorted و lambda و List Comprehension في 3 أسطر احترافية!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "لماذا نستخدم القاموس (dict) أو المجموعة (set) في البحث السريع بدلاً من القائمة (list)؟",
                "options": ["لأن البحث فيهما فوري O(1) مهما كبر الحجم", "لأنهما يأخذان مساحة أقل دائماً", "لأن list لا تدعم in", "لا يوجد فرق في السرعة"],
                "answer": "لأن البحث فيهما فوري O(1) مهما كبر الحجم",
                "hint": "القائمة تبحث عنصراً تلو الآخر، أما القاموس فيقفز للمفتاح مباشرة."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع Counter('aab')؟",
                "code": "from collections import Counter\nprint(Counter('aab')['a'])",
                "options": ["2", "1", "3", "0"],
                "answer": "2",
                "hint": "حرف 'a' تكرر مرتين."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أي دالة في بايثون تجمع عنصرين من قائمتين معاً في أزواج؟",
                "options": ["zip()", "join()", "merge()", "pair()"],
                "answer": "zip()",
                "hint": "مثل سحّاب الجاكيت (Zipper)!"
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
        "story_analogy": "جملة try / except مثل «شبكة الأمان» تحت لاعب السيرك! إذا حاول المستخدم القسمة على صفر أو كتب حروفاً مكان الرقم، بدلاً من أن ينهار البرنامج ويموت، تلتقطه شبكة except وتُظهر له رسالة لطيفة!",
        "concepts": [
            {
                "name_ar": "try / except / else / finally",
                "explain_ar": "نضع الكود الخطر في try، ونتعامل مع الخطأ في except، وfinally تعمل دائماً في النهاية.",
                "code": 'try:\n    num = int("abc")\nexcept ValueError:\n    print("من فضلك أدخل رقماً صحيحاً!")\nfinally:\n    print("انتهت المحاولة.")',
                "output": "من فضلك أدخل رقماً صحيحاً!\nانتهت المحاولة.",
                "tip_ar": "حدد نوع الخطأ دائماً (مثل ValueError أو ZeroDivisionError) ولا تستخدم except: فارغة."
            },
            {
                "name_ar": "رفع خطأ بنفسك بـ raise",
                "explain_ar": "عندما تريد منع قيمة غير منطقية (مثل عمر بالسالب)، ارفع خطأً واضحاً بـ raise.",
                "code": 'def set_age(age):\n    if age < 0:\n        raise ValueError("العمر لا يمكن أن يكون سالباً!")\n    return age\n\ntry:\n    set_age(-5)\nexcept ValueError as e:\n    print("تم إيقاف الخطأ:", e)',
                "output": "تم إيقاف الخطأ: العمر لا يمكن أن يكون سالباً!",
                "tip_ar": "as e تعطيك نص رسالة الخطأ لطباعته أو تسجيله."
            }
        ],
        "problems": [
            {
                "id": 33,
                "difficulty": "سهل",
                "title_ar": "دالة قسمة آمنة لا تنهار أبداً",
                "statement_ar": "اكتب دالة safe_div(a, b) تقسم a على b، وإذا كانت b تساوي 0 ترجع رسالة \"لا يمكن القسمة على صفر\".",
                "hint_ar": "استخدم try و except ZeroDivisionError.",
                "solution_code": 'def safe_div(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "لا يمكن القسمة على صفر"\n\nprint(safe_div(10, 2))\nprint(safe_div(10, 0))',
                "output": "5.0\nلا يمكن القسمة على صفر",
                "explain_ar": "اصطدنا ZeroDivisionError بأمان دون توقف البرنامج."
            },
            {
                "id": 34,
                "difficulty": "متوسط",
                "title_ar": "قراءة رقم من قاموس بأمان تام",
                "statement_ar": "التقط كلّاً من KeyError و ValueError عند تحويل قيمة من قاموس إلى int.",
                "hint_ar": "يمكنك كتابة except (KeyError, ValueError):",
                "solution_code": 'data = {"price": "غير معروف"}\ntry:\n    val = int(data["price"])\nexcept (KeyError, ValueError) as err:\n    print("خطأ بيانات:", type(err).__name__)',
                "output": "خطأ بيانات: ValueError",
                "explain_ar": "يمكن التقاط عدة أنواع أخطاء معاً داخل أقواس ( )."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما نوع الخطأ عند محاولة قسمة 10 / 0؟",
                "options": ["ZeroDivisionError", "ValueError", "KeyError", "IndexError"],
                "answer": "ZeroDivisionError",
                "hint": "اسمه واضح جداً: خطأ القسمة على صفر."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة التي تنفّذ كودها دائماً سواء حدث خطأ أم لا:",
                "code_before": "try:\n    x = 1\nexcept:\n    pass\n",
                "code_after": ":\n    print('done')",
                "answer": "finally",
                "options": ["finally", "always", "end", "after"],
                "hint": "معناها «أخيراً»."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أي كلمة مفتاحية نستخدمها لإطلاق خطأ متعمّد عند وجود مدخل غير صالح؟",
                "options": ["raise", "throw", "error", "stop"],
                "answer": "raise",
                "hint": "في بايثون نستخدم raise وليس throw."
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
        "story_analogy": "المتغيرات تُمسح لما تقفل البرنامج، لكن الملفات مثل «الدفتر الورقي» الذي تكتب فيه وتغلقه لتجده غداً! واستخدام كلمة with مثل «الباب الأوتوماتيكي» الذي يغلق الملف تلقائياً بعد انتهائك حتى لا تنساه مفتوحاً.",
        "concepts": [
            {
                "name_ar": "الكتابة والقراءة الآمنة بـ with open()",
                "explain_ar": "الأوضاع الأساسية: 'w' للكتابة (تنشئ/تستبدل)، 'a' للإضافة في النهاية، 'r' للقراءة.",
                "code": 'with open("notes.txt", "w", encoding="utf-8") as f:\n    f.write("اليوم 18: تعلمت الملفات!\\n")\n\nwith open("notes.txt", "r", encoding="utf-8") as f:\n    print(f.read())',
                "output": "اليوم 18: تعلمت الملفات!",
                "tip_ar": 'أضف دائماً encoding="utf-8" لكي تُحفظ الحروف العربية بلا أي تشويه!'
            },
            {
                "name_ar": "التعامل مع جداول CSV",
                "explain_ar": "مكتبة csv المدمجة تقرأ وتكتب جداول إكسل (CSV) بسهولة تامة.",
                "code": 'import csv\nrows = [["الاسم", "الدرجة"], ["أحمد", 95], ["ليلى", 98]]\n# csv.writer(f).writerows(rows)\nprint("تم تجهيز", len(rows) - 1, "سجل CSV")',
                "output": "تم تجهيز 2 سجل CSV",
                "tip_ar": "csv.DictReader تقرأ كل صف كقاموس باسم العمود — رائعة لتحليل البيانات!"
            }
        ],
        "problems": [
            {
                "id": 35,
                "difficulty": "سهل",
                "title_ar": "إضافة سطر جديد دون مسح القديم",
                "statement_ar": "ما الوضع (Mode) الصحيح لفتح ملف log.txt لإضافة سطر جديد في نهايته دون مسح السطور السابقة؟",
                "hint_ar": "وضع الإضافة Append يبدأ بحرف a.",
                "solution_code": 'with open("log.txt", "a", encoding="utf-8") as f:\n    f.write("تم تسجيل الدخول بنجاح\\n")',
                "output": "(يُضاف السطر في نهاية log.txt دون حذف القديم)",
                "explain_ar": "الوضع 'w' يمسح المحتوى القديم، بينما 'a' يضيف في آخر الملف."
            },
            {
                "id": 36,
                "difficulty": "متوسط",
                "title_ar": "عدّ السطور غير الفارغة في ملف",
                "statement_ar": "اقرأ سطور نص متعدد الأسطر واحسب عدد السطور التي تحتوي على كلام فعلي فقط.",
                "hint_ar": "استخدم line.strip() للتحقق أن السطر ليس فارغاً.",
                "solution_code": 'content = "سطر 1\\n\\nسطر 2\\n   \\nسطر 3"\nnon_empty = [l for l in content.splitlines() if l.strip()]\nprint("عدد السطور الفعلية:", len(non_empty))',
                "output": "عدد السطور الفعلية: 3",
                "explain_ar": "strip() تحول السطر المليء بالمسافات إلى نص فارغ فتستبعده if."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "لماذا نفضل استخدام with open(...) بدلاً من open(...) وحدها؟",
                "options": ["لأنها تغلق الملف تلقائياً حتى لو حدث خطأ", "لأنها تجعل الملف أكبر", "لأنها تحذف الملف بعد قراءته", "لا يوجد فرق"],
                "answer": "لأنها تغلق الملف تلقائياً حتى لو حدث خطأ",
                "hint": "تذكّر الباب الأوتوماتيكي."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الوضع المناسب للإضافة في نهاية الملف دون مسح محتواه:",
                "code_before": 'with open("data.txt", "',
                "code_after": '", encoding="utf-8") as f:',
                "answer": "a",
                "options": ["a", "w", "r", "x"],
                "hint": "اختصار Append."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أي ترميز (encoding) نستخدمه لحفظ اللغة العربية بشكل صحيح في الملفات؟",
                "options": ["utf-8", "ascii", "latin1", "hex"],
                "answer": "utf-8",
                "hint": "الترميز العالمي الموحد UTF-8."
            }
        ]
    },
    {
        "day": 19,
        "section": "files_errors",
        "icon": "🌐",
        "title_ar": "الـ JSON والتاريخ والوقت (datetime) والـ Regex المبسط",
        "title_en": "JSON, datetime & Regular Expressions",
        "duration_min": 35,
        "story_analogy": "الـ JSON هو «اللغة المشتركة» التي تتحدث بها كل المواقع والتطبيقات مع بعضها — ويشبه قاموس بايثون تماماً! أما datetime فهو ساعتك وتقويمك الذكي، والـ Regex هو «المغناطيس الذكي» الذي يسحب الإيميلات أو الأرقام من وسط نص طويل!",
        "concepts": [
            {
                "name_ar": "تحويل القاموس إلى JSON والعكس",
                "explain_ar": "json.dumps() تحول القاموس لنص JSON، وjson.loads() تحول نص JSON لقاموس بايثون.",
                "code": 'import json\nuser = {"name": "أحمد", "xp": 150}\ntext = json.dumps(user, ensure_ascii=False)\nback = json.loads(text)\nprint(text)\nprint(back["xp"])',
                "output": '{"name": "أحمد", "xp": 150}\n150',
                "tip_ar": "ensure_ascii=False تحفظ الحروف العربية مقروءة بدلاً من رموز \\u0623."
            },
            {
                "name_ar": "التاريخ والوقت بـ datetime",
                "explain_ar": "تعرف وقت الآن وتضيف أو تطرح أياماً باستخدام timedelta.",
                "code": 'from datetime import date, timedelta\ntoday = date(2026, 12, 29)\nafter_30 = today + timedelta(days=30)\nprint("بعد 30 يوماً:", after_30.isoformat())',
                "output": "بعد 30 يوماً: 2027-01-28",
                "tip_ar": "strftime('%Y-%m-%d') تنسّق التاريخ بأي شكل تريده."
            },
            {
                "name_ar": "استخراج الأنماط بـ re (Regex)",
                "explain_ar": "re.findall(r'\\d+', text) تسحب كل الأرقام من أي نص فوراً!",
                "code": 'import re\nmsg = "سعر البيت 250000 دولار والمساحة 1800 قدم"\nprint(re.findall(r"\\d+", msg))',
                "output": "['250000', '1800']",
                "tip_ar": "\\d+ تعني: رقم واحد أو أكثر متتاليين."
            }
        ],
        "problems": [
            {
                "id": 37,
                "difficulty": "سهل",
                "title_ar": "قراءة سعر من نص JSON قادم من API",
                "statement_ar": "لديك نص JSON: '{\"item\": \"Laptop\", \"price\": 1200}'. حوّله لقاموس واطبع السعر.",
                "hint_ar": "استخدم json.loads(...).",
                "solution_code": 'import json\nraw = \'{"item": "Laptop", "price": 1200}\'\ndata = json.loads(raw)\nprint("السعر:", data["price"])',
                "output": "السعر: 1200",
                "explain_ar": "json.loads تحول النص إلى قاموس بايثون حقيقي."
            },
            {
                "id": 38,
                "difficulty": "متوسط",
                "title_ar": "استخراج جميع أرقام التليفون/الأكواد من رسالة",
                "statement_ar": "استخرج كل الأرقام المكونة من 4 خانات من النص \"كود 4821 وتاريخ 2026 ورقم 99\".",
                "hint_ar": "استخدم r'\\b\\d{4}\\b' مع re.findall.",
                "solution_code": 'import re\ntxt = "كود 4821 وتاريخ 2026 ورقم 99"\nprint(re.findall(r"\\b\\d{4}\\b", txt))',
                "output": "['4821', '2026']",
                "explain_ar": "\\d{4} تطابق 4 أرقام بالضبط، فتتجاهل 99."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أي دالة تحوّل نص JSON إلى قاموس بايثون؟",
                "options": ["json.loads()", "json.dumps()", "json.text()", "json.parse()"],
                "answer": "json.loads()",
                "hint": "loads = load string."
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع re.findall(r'\\d+', 'A12 B34')؟",
                "code": "import re\nprint(re.findall(r'\\d+', 'A12 B34'))",
                "options": ["['12', '34']", "['1', '2', '3', '4']", "['A', 'B']", "1234"],
                "answer": "['12', '34']",
                "hint": "\\d+ تجمع الأرقام المتتالية معاً."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل اسم الأداة التي نضيف بها أياماً للتاريخ:",
                "code_before": "from datetime import date, ",
                "code_after": "\nprint(date.today() + timedelta(days=7))",
                "answer": "timedelta",
                "options": ["timedelta", "days", "clock", "span"],
                "hint": "معناها «فرق زمني»."
            }
        ]
    },
    {
        "day": 20,
        "section": "files_errors",
        "icon": "📦",
        "title_ar": "الوحدات والمكتبات (import / pip / venv)",
        "title_en": "Modules, Packages, pip & Virtual Environments",
        "duration_min": 30,
        "story_analogy": "لو كنت تبني بيتاً، لن تصنع الطوب والزجاج بيدك من الصفر — بل تشتريه جاهزاً! في بايثون، كل ملف .py هو «وحدة» (Module)، وpip هو «متجر التطبيقات» الذي تثبت منه مكتبات جاهزة، والـ venv هو «غرفة معزولة» لكل مشروع حتى لا تتضارب مكتباته مع مشروع آخر!",
        "concepts": [
            {
                "name_ar": "طرق الاستيراد import",
                "explain_ar": "تستطيع استيراد المكتبة كلها، أو دالة واحدة منها، أو إعطاءها اسماً مختصراً بـ as.",
                "code": "import math\nfrom random import choice\n\nprint('جذر 81 =', math.sqrt(81))\nprint('اختيار عشوائي:', choice(['بايثون', 'بيانات', 'ذكاء']))",
                "output": "جذر 81 = 9.0\nاختيار عشوائي: بايثون",
                "tip_ar": "استخدم if __name__ == '__main__': في ملفاتك لكي لا يعمل كود الاختبار عند استيراد الملف!"
            },
            {
                "name_ar": "البيئة الافتراضية venv وأداة pip",
                "explain_ar": "أوامر التيرمينال الأساسية لأي مشروع بايثون احترافي:",
                "code": "# 1. إنشاء بيئة معزولة للمشروع:\n# python -m venv .venv\n# 2. تثبيت مكتبة من PyPI:\n# pip install requests\n# 3. حفظ قائمة المكتبات:\n# pip freeze > requirements.txt\nprint('مشروعك الآن منظم باحتراف!')",
                "output": "مشروعك الآن منظم باحتراف!",
                "tip_ar": "لا ترفع مجلد .venv على GitHub — أضفه في .gitignore وارفع requirements.txt فقط."
            }
        ],
        "problems": [
            {
                "id": 39,
                "difficulty": "سهل",
                "title_ar": "لعبة رمي النرد",
                "statement_ar": "استورد randint من random واطبع نتيجة رمي حجر نرد من 1 إلى 6.",
                "hint_ar": "from random import randint ثم randint(1, 6).",
                "solution_code": "from random import randint\nroll = randint(1, 6)\nprint('نتيجة النرد:', roll)",
                "output": "نتيجة النرد: 4 (رقم عشوائي بين 1 و 6)",
                "explain_ar": "randint(1, 6) تشمل الطرفين 1 و 6."
            },
            {
                "id": 40,
                "difficulty": "سهل",
                "title_ar": "حساب مساحة الدائرة بدقة",
                "statement_ar": "استخدم math.pi لحساب مساحة دائرة نصف قطرها 5 (π × r²).",
                "hint_ar": "math.pi * (5 ** 2)",
                "solution_code": "import math\nr = 5\narea = math.pi * (r ** 2)\nprint(f'المساحة: {area:.2f}')",
                "output": "المساحة: 78.54",
                "explain_ar": "مكتبة math المدمجة توفر ثوابت ودوالاً رياضية دقيقة جداً."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما وظيفة الأداة pip في بايثون؟",
                "options": ["تثبيت وإدارة المكتبات الخارجية", "تشغيل الكود", "كتابة تعليقات", "حذف المتغيرات"],
                "answer": "تثبيت وإدارة المكتبات الخارجية",
                "hint": "تخيّلها مثل متجر التطبيقات لمكتبات بايثون."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما فائدة إنشاء بيئة افتراضية (venv) لكل مشروع؟",
                "options": ["عزل مكتبات وإصدارات كل مشروع عن المشاريع الأخرى", "تسريع الإنترنت", "حذف الأخطاء تلقائياً", "تغيير لون الكود"],
                "answer": "عزل مكتبات وإصدارات كل مشروع عن المشاريع الأخرى",
                "hint": "كل مشروع يعيش في غرفته المستقلة."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الشرط الذي يضمن تشغيل الكود فقط عند فتح الملف مباشرة:",
                "code_before": 'if __name__ == "',
                "code_after": '":\n    main()',
                "answer": "__main__",
                "options": ["__main__", "main", "__init__", "__start__"],
                "hint": "يبدأ وينتهي بشرطتين سفليتين."
            }
        ]
    }
]
