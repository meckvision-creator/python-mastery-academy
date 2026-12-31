# -*- coding: utf-8 -*-
"""Days 21 to 30 in natural Egyptian Arabic slang."""

DAYS_21_30 = [
    {
        "day": 21,
        "section": "oop",
        "icon": "🏭",
        "title_ar": "البرمجة الكائنية OOP: الكلاس والكائن (class / __init__ / self)",
        "title_en": "OOP Foundations: Classes, Objects, __init__ & self",
        "duration_min": 40,
        "story_analogy": "تخيّل إن الـ Class هو «قالب الكحك» أو «مخطط العربية»، والـ Object هو «العربية الحقيقية» اللي طلعت من القالب! من قالب واحد اسمه Car نعمل مئات العربيات بألوان وأسعار مختلفة. و__init__ هي لحظة «ولادة الكائن»، وself معناها «أنا — الكائن ده بالذات»!",
        "concepts": [
            {
                "name_ar": "عمل كلاس وصناعة كائنات منه",
                "explain_ar": "بنحط الصفات جوه __init__، والأفعال (الدوال) جوه الكلاس.",
                "code": 'class Robot:\n    def __init__(self, name, battery=100):\n        self.name = name\n        self.battery = battery\n\n    def greet(self):\n        return f"أهلاً، أنا الروبوت {self.name} وبطاريتي {self.battery}%"\n\nr1 = Robot("أطلس")\nr2 = Robot("نوفا", 80)\nprint(r1.greet())\nprint(r2.greet())',
                "output": "أهلاً، أنا الروبوت أطلس وبطاريتي 100%\nأهلاً، أنا الروبوت نوفا وبطاريتي 80%",
                "tip_ar": "أول معامل في أي دالة جوه الكلاس بيكون self، وبايثون بتبعته لوحدها!"
            }
        ],
        "problems": [
            {
                "id": 41,
                "difficulty": "سهل",
                "title_ar": "كلاس حساب بنكي بسيط",
                "statement_ar": "اعمل كلاس BankAccount فيه owner و balance ودالة deposit(amount) تزوّد الرصيد.",
                "hint_ar": "جوه deposit اكتب self.balance += amount.",
                "solution_code": 'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n\nacc = BankAccount("أحمد", 100)\nacc.deposit(50)\nprint(acc.owner, acc.balance)',
                "output": "أحمد 150",
                "explain_ar": "كل حساب ليه رصيده الخاص جوه self.balance."
            },
            {
                "id": 42,
                "difficulty": "سهل",
                "title_ar": "كلاس مستطيل يحسب مساحته",
                "statement_ar": "اعمل كلاس Rectangle بياخد w و h وليه دالة area() ترجع المساحة.",
                "hint_ar": "return self.w * self.h",
                "solution_code": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h\n\nprint(Rectangle(6, 4).area())",
                "output": "24",
                "explain_ar": "جمعنا البيانات والوظيفة في كائن واحد مرتب."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه وظيفة __init__ جوه الكلاس؟",
                "options": ["بتجهّز صفات الكائن أول ما يتعمل", "بتمسح الكائن", "بتطبع الكائن بس", "بتحوله لنص"],
                "answer": "بتجهّز صفات الكائن أول ما يتعمل",
                "hint": "اختصار initialize (التجهيز عند الولادة)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل أول معامل بيشاور على الكائن نفسه جوه الكلاس:",
                "code_before": "class Dog:\n    def bark(",
                "code_after": "):\n        return 'Woof!'",
                "answer": "self",
                "options": ["self", "this", "me", "obj"],
                "hint": "في بايثون اسمه self."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه الفرق بين Class و Object؟",
                "options": ["Class هو القالب، وObject هو النسخة الحقيقية منه", "مفيش فرق", "Object هو القالب", "Class للأرقام بس"],
                "answer": "Class هو القالب، وObject هو النسخة الحقيقية منه",
                "hint": "افتكر قالب الكحك والكحكاية نفسها."
            }
        ]
    },
    {
        "day": 22,
        "section": "oop",
        "icon": "🔐",
        "title_ar": "التغليف (Encapsulation) وحارس البيانات @property",
        "title_en": "Encapsulation, Private Attributes & @property",
        "duration_min": 35,
        "story_analogy": "التغليف عامل زي «خزنة البنك»: مش بنسيب أي حد يعدّل رصيد الحساب مباشرة لـ -9999! بنخبّي المتغير بـ _balance ونحط عليه «بودي جارد» اسمه @property يتأكد إن الرقم سليم قبل ما يتحفظ.",
        "concepts": [
            {
                "name_ar": "حماية البيانات بـ @property و @setter",
                "explain_ar": "بتخليك تقرأ وتعدل الخاصية زي متغير عادي، بس بتعدّي على البودي جارد الأول!",
                "code": 'class Product:\n    def __init__(self, price):\n        self._price = price\n\n    @property\n    def price(self):\n        return self._price\n\n    @price.setter\n    def price(self, val):\n        if val < 0:\n            raise ValueError("السعر مينفعش يكون بالسالب!")\n        self._price = val\n\np = Product(100)\np.price = 120\nprint("السعر الآمن:", p.price)',
                "output": "السعر الآمن: 120",
                "tip_ar": "شرطة واحدة _name معناها «ده خاص بالجوه»، ما تلعبش فيه مباشرة."
            }
        ],
        "problems": [
            {
                "id": 43,
                "difficulty": "متوسط",
                "title_ar": "خاصية محسوبة لوحدها بـ @property",
                "statement_ar": "اعمل كلاس Circle فيه radius وخاصية @property اسمها area ترجع المساحة من غير أقواس (c.area).",
                "hint_ar": "حط @property فوق def area(self):",
                "solution_code": "class Circle:\n    def __init__(self, radius):\n        self.radius = radius\n    @property\n    def area(self):\n        return 3.14 * (self.radius ** 2)\n\nc = Circle(10)\nprint(c.area)",
                "output": "314.0",
                "explain_ar": "بفضل @property بنكتب c.area على طول من غير ()."
            },
            {
                "id": 44,
                "difficulty": "متوسط",
                "title_ar": "سحب أمان من المحفظة",
                "statement_ar": "اعمل دالة withdraw(amount) تمنع السحب لو المبلغ أكبر من الرصيد _balance.",
                "hint_ar": "اتأكد if amount <= self._balance وبعدين اطرحه.",
                "solution_code": 'class Wallet:\n    def __init__(self, balance):\n        self._balance = balance\n    def withdraw(self, amount):\n        if amount > self._balance:\n            return "الرصيد مش مكفّي"\n        self._balance -= amount\n        return self._balance\n\nw = Wallet(100)\nprint(w.withdraw(40), "|", w.withdraw(200))',
                "output": "60 | الرصيد مش مكفّي",
                "explain_ar": "كده الرصيد عمره ما هينزل تحت الصفر."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه فايدة التغليف (Encapsulation)؟",
                "options": ["حماية البيانات والتحكم في طريقة تعديلها", "تكرار الكود", "إبطاء البرنامج", "مسح الدوال"],
                "answer": "حماية البيانات والتحكم في طريقة تعديلها",
                "hint": "افتكر خزنة البنك والبودي جارد."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل المزخرف اللي بيحوّل دالة لخاصية من غير أقواس:",
                "code_before": "@",
                "code_after": "\ndef full_name(self):\n    return self.first + ' ' + self.last",
                "answer": "property",
                "options": ["property", "getter", "field", "attr"],
                "hint": "اسمها @property."
            }
        ]
    },
    {
        "day": 23,
        "section": "oop",
        "icon": "🧬",
        "title_ar": "الوراثة (Inheritance) وتعدد الأشكال (Polymorphism)",
        "title_en": "Inheritance, super() & Polymorphism",
        "duration_min": 40,
        "story_analogy": "الوراثة عاملة زي «الأب والأبناء»: كلاس Animal فيه الأكل والنوم، وكلاس Dog و Cat بيورثوا منه كل حاجة وكل واحد يزود صوته! وتعدد الأشكال معناه لما تقول لأي حيوان speak() الكلب يرد «هاو» والقطة «مياو» بنفس اسم الدالة!",
        "concepts": [
            {
                "name_ar": "الوراثة واستخدام super()",
                "explain_ar": "بنحط اسم الكلاس الأب بين قوسين: class Child(Parent):، وبننده super().__init__() عشان تشغل تجهيز الأب.",
                "code": 'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def speak(self):\n        return "..."\n\nclass Dog(Animal):\n    def speak(self):\n        return f"{self.name}: هاو هاو 🐶"\n\nclass Cat(Animal):\n    def speak(self):\n        return f"{self.name}: مياو 🐱"\n\nfor pet in [Dog("ريكس"), Cat("بسبس")]:\n    print(pet.speak())',
                "output": "ريكس: هاو هاو 🐶\nبسبس: مياو 🐱",
                "tip_ar": "تغيير دالة الأب جوه الابن اسمه Overriding وهو أساس الـ Polymorphism!"
            }
        ],
        "problems": [
            {
                "id": 45,
                "difficulty": "متوسط",
                "title_ar": "موظف ومدير بـ super()",
                "statement_ar": "اعمل كلاس Employee(name, salary) وكلاس Manager يورث منه ويزود bonus.",
                "hint_ar": "استخدم super().__init__(name, salary) جوه Manager.",
                "solution_code": 'class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        super().__init__(name, salary)\n        self.bonus = bonus\n    def total_pay(self):\n        return self.salary + self.bonus\n\nm = Manager("خالد", 15000, 3000)\nprint(m.name, m.total_pay())',
                "output": "خالد 18000",
                "explain_ar": "super() وفّرت علينا إعادة كتابة الاسم والمرتب."
            },
            {
                "id": 46,
                "difficulty": "سهل",
                "title_ar": "التأكد من نوع الكائن بـ isinstance()",
                "statement_ar": "اتأكد هل الكائن d اللي من Dog بيتحسب برضه Animal.",
                "hint_ar": "استخدم isinstance(d, Animal).",
                "solution_code": "class Animal: pass\nclass Dog(Animal): pass\nd = Dog()\nprint(isinstance(d, Dog), isinstance(d, Animal))",
                "output": "True True",
                "explain_ar": "عشان Dog بيورث من Animal، فكل كلب بيتحسب حيوان برضه!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه وظيفة super() جوه الكلاس الابن؟",
                "options": ["بتنده دوال أو __init__ بتاعة الكلاس الأب", "بتمسح الكلاس الأب", "بتعمل ملف جديد", "بتكرر الحلقة"],
                "answer": "بتنده دوال أو __init__ بتاعة الكلاس الأب",
                "hint": "super معناها الأعلى (الأب)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل كلاس ElectricCar عشان يورث من Car:",
                "code_before": "class ElectricCar(",
                "code_after": "):\n    pass",
                "answer": "Car",
                "options": ["Car", "extends Car", "super", "parent"],
                "hint": "بنحط اسم الأب جوه الأقواس على طول."
            },
            {
                "kind": "mcq",
                "prompt_ar": "يعني إيه تعدد الأشكال (Polymorphism)؟",
                "options": ["نفس اسم الدالة بيشتغل بطرق مختلفة حسب نوع الكائن", "كود في ملف واحد", "منع الوراثة", "أرقام بس"],
                "answer": "نفس اسم الدالة بيشتغل بطرق مختلفة حسب نوع الكائن",
                "hint": "زي speak() للكلب والقطة."
            }
        ]
    },
    {
        "day": 24,
        "section": "oop",
        "icon": "🪄",
        "title_ar": "الدوال السحرية (Dunder Methods) والـ @dataclass",
        "title_en": "Magic Methods (__str__, __len__, __eq__) & @dataclass",
        "duration_min": 35,
        "story_analogy": "الدوال السحرية (اللي أولها وآخرها شرطتين زي __str__ و __len__) هي اللي بتخلي الكائنات بتاعتك تطبع بشكل شيك بـ print() وتتقارن بـ ==! والـ @dataclass اختصار عبقري بيكتبلك __init__ والمقارنة لوحده!",
        "concepts": [
            {
                "name_ar": "الدوال السحرية __str__ و __len__",
                "explain_ar": "__str__ بتحدد شكل الكائن في print()، و__len__ بتحدد ناتج len(obj).",
                "code": 'class Playlist:\n    def __init__(self, name, songs):\n        self.name = name\n        self.songs = songs\n    def __str__(self):\n        return f"بلاي ليست {self.name} ({len(self.songs)} أغاني)"\n    def __len__(self):\n        return len(self.songs)\n\np = Playlist("تركيز", ["A", "B", "C"])\nprint(p)\nprint("العدد:", len(p))',
                "output": "بلاي ليست تركيز (3 أغاني)\nالعدد: 3",
                "tip_ar": "Dunder اختصار Double Underscore (شرطتين تحت)."
            },
            {
                "name_ar": "الاختصار الحديث @dataclass",
                "explain_ar": "بدل ما تكتب __init__ طويلة، @dataclass بتكتبهالك تلقائي!",
                "code": 'from dataclasses import dataclass\n\n@dataclass\nclass House:\n    city: str\n    price: int\n\nh1 = House("Austin", 320000)\nh2 = House("Austin", 320000)\nprint(h1)\nprint("زي بعض؟", h1 == h2)',
                "output": "House(city='Austin', price=320000)\nزي بعض؟ True",
                "tip_ar": "@dataclass من أجمل الحاجات في بايثون الحديثة."
            }
        ],
        "problems": [
            {
                "id": 47,
                "difficulty": "سهل",
                "title_ar": "كلاس كتاب بـ @dataclass",
                "statement_ar": "اعمل @dataclass اسمه Book فيه title و pages (افتراضي 100) واطبعه.",
                "hint_ar": "هات dataclass من dataclasses.",
                "solution_code": 'from dataclasses import dataclass\n\n@dataclass\nclass Book:\n    title: str\n    pages: int = 100\n\nprint(Book("بايثون بالمصري", 250))',
                "output": "Book(title='بايثون بالمصري', pages=250)",
                "explain_ar": "وفّرنا 10 سطور كود بفضل @dataclass."
            },
            {
                "id": 48,
                "difficulty": "متوسط",
                "title_ar": "جمع كائنين بـ __add__",
                "statement_ar": "اعمل كلاس Money(amount) يقبل الجمع m1 + m2 باستخدام __add__.",
                "hint_ar": "def __add__(self, other): return Money(self.amount + other.amount)",
                "solution_code": "class Money:\n    def __init__(self, amount):\n        self.amount = amount\n    def __add__(self, other):\n        return Money(self.amount + other.amount)\n    def __str__(self):\n        return f'{self.amount} جنيه'\n\nprint(Money(50) + Money(75))",
                "output": "125 جنيه",
                "explain_ar": "__add__ هي اللي بتشغّل علامة + بين كائنين!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أنهي دالة سحرية بتشتغل لما تعمل print(obj)؟",
                "options": ["__str__", "__init__", "__len__", "__add__"],
                "answer": "__str__",
                "hint": "اختصار string."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه فايدة @dataclass؟",
                "options": ["بتكتب __init__ و __repr__ و __eq__ لوحدها وتوفر كود", "بتحفظ في ملف", "بتمسح الكلاس", "بتشفّر البيانات"],
                "answer": "بتكتب __init__ و __repr__ و __eq__ لوحدها وتوفر كود",
                "hint": "ممتازة لكلاسات تخزين البيانات."
            }
        ]
    },
    {
        "day": 25,
        "section": "advanced",
        "icon": "🌊",
        "title_ar": "المولّدات (Generators بـ yield): توفير الرام 99%!",
        "title_en": "Iterators, Generators & yield",
        "duration_min": 35,
        "story_analogy": "لو بتقرأ ملف فيه مليون سطر: القائمة العادية (List) بتحط المليون سطر كلهم في الرام مرة واحدة فالجهاز يتخنق! إنما الـ Generator بـ yield عامل زي «حنفية الميه»: بينزّلك سطر واحد بس لما تطلبه، فيوفّر الرام كلها!",
        "concepts": [
            {
                "name_ar": "دالة المولّد باستخدام yield",
                "explain_ar": "yield شبه return، بس مش بتقفل الدالة — بتوقفها مؤقت وتكمّل من مكانها المرة الجاية!",
                "code": "def count_up(limit):\n    n = 1\n    while n <= limit:\n        yield n\n        n += 1\n\nfor num in count_up(4):\n    print(num, end=' ')",
                "output": "1 2 3 4 ",
                "tip_ar": "تقدر تعمل Generator سريع بأقواس مدورة: (x*x for x in range(1000000)) من غير استهلاك رام!"
            }
        ],
        "problems": [
            {
                "id": 49,
                "difficulty": "متوسط",
                "title_ar": "مولّد الأرقام الزوجية",
                "statement_ar": "اعمل مولّد even_gen(limit) يطلع الأرقام الزوجية لحد limit باستخدام yield.",
                "hint_ar": "for i in range(0, limit + 1, 2): yield i",
                "solution_code": "def even_gen(limit):\n    for i in range(0, limit + 1, 2):\n        yield i\n\nprint(list(even_gen(8)))",
                "output": "[0, 2, 4, 6, 8]",
                "explain_ar": "بيطلع كل رقم وقت الطلب بس."
            },
            {
                "id": 50,
                "difficulty": "متوسط",
                "title_ar": "مجموع مربعات من غير استهلاك رام",
                "statement_ar": "احسب مجموع مربعات من 1 لـ 1000 بـ Generator Expression جوه sum().",
                "hint_ar": "sum(x * x for x in range(1, 1001))",
                "solution_code": "total = sum(x * x for x in range(1, 1001))\nprint('المجموع:', total)",
                "output": "المجموع: 333833500",
                "explain_ar": "ما عملناش قائمة في الرام أصلاً — حسبناهم واحد واحد!"
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة اللي بتحول الدالة لـ Generator:",
                "code_before": "def gen():\n    ",
                "code_after": " 1\n    yield 2",
                "answer": "yield",
                "options": ["yield", "return", "emit", "next"],
                "hint": "معناها طلّع القيمة واستنى."
            },
            {
                "kind": "mcq",
                "prompt_ar": "إيه أكبر ميزة في الـ Generator مع الملفات الضخمة؟",
                "options": ["بيوفّر الرام لأنه بيطلع عنصر واحد وقت الطلب", "بيعكس البيانات", "بيرتبها", "مش بيشتغل مع for"],
                "answer": "بيوفّر الرام لأنه بيطلع عنصر واحد وقت الطلب",
                "hint": "افتكر حنفية الميه."
            }
        ]
    },
    {
        "day": 26,
        "section": "advanced",
        "icon": "🎁",
        "title_ar": "المُزخرفات (Decorators) والـ Closures",
        "title_en": "Closures & Decorators (@decorator)",
        "duration_min": 40,
        "story_analogy": "الـ Decorator عامل زي «ورق الهدايا»! عندك دالة جاهزة (الهدية)، وعايز تزوّد عليها ميزة — زي إنك تقيس وقتها أو تتأكد إن المستخدم عامل تسجيل دخول — من غير ما تلمس كود الدالة نفسها! تحط فوقها @اسم_المزخرف فتتغلف لوحدها!",
        "concepts": [
            {
                "name_ar": "كتابة Decorator عملي",
                "explain_ar": "المزخرف دالة بتاخد دالة وترجعلك دالة مغلّفة (wrapper) بتشغل كود قبل وبعد الدالة الأصلية.",
                "code": 'def announce(func):\n    def wrapper(*args, **kwargs):\n        print("▶️ يلا نبدأ...")\n        res = func(*args, **kwargs)\n        print("✅ خلصنا يا بطل!")\n        return res\n    return wrapper\n\n@announce\ndef say_hi(name):\n    print(f"أهلاً يا {name}")\n\nsay_hi("أحمد")',
                "output": "▶️ يلا نبدأ...\nأهلاً يا أحمد\n✅ خلصنا يا بطل!",
                "tip_ar": "في المشاريع الكبيرة بنحط @functools.wraps(func) فوق wrapper."
            }
        ],
        "problems": [
            {
                "id": 51,
                "difficulty": "متقدم",
                "title_ar": "مزخرف يكبّر الحروف لوحده",
                "statement_ar": "اعمل Decorator اسمه uppercase يخلي أي دالة ترجع كلام بحروف كبيرة تلقائي.",
                "hint_ar": "جوه wrapper رجّع func(*args, **kwargs).upper().",
                "solution_code": 'def uppercase(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs).upper()\n    return wrapper\n\n@uppercase\ndef greet():\n    return "hello python"\n\nprint(greet())',
                "output": "HELLO PYTHON",
                "explain_ar": "غلفنا الدالة وعدلنا ناتجها من غير ما نلمس greet()."
            },
            {
                "id": 52,
                "difficulty": "متقدم",
                "title_ar": "Closure لصناعة مضاعفات",
                "statement_ar": "اعمل دالة make_multiplier(factor) ترجع دالة تضرب أي رقم في factor.",
                "hint_ar": "الدالة اللي جوه بتفتكر factor حتى بعد ما الدالة اللي برا تخلص!",
                "solution_code": "def make_multiplier(factor):\n    def mult(x):\n        return x * factor\n    return mult\n\ntimes3 = make_multiplier(3)\nprint(times3(10))",
                "output": "30",
                "explain_ar": "إن الدالة اللي جوه تفضل فاكرة factor هو ده الـ Closure."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "إيه وظيفة الـ Decorator (@my_dec)؟",
                "options": ["بيزوّد شغل قبل أو بعد الدالة من غير ما يعدّل جواها", "بيمسح الدالة", "بيحولها لقائمة", "بيكرر الملف"],
                "answer": "بيزوّد شغل قبل أو بعد الدالة من غير ما يعدّل جواها",
                "hint": "افتكر ورق الهدايا."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الرمز اللي بنحطه فوق الدالة عشان نطبق Decorator:",
                "code_before": "",
                "code_after": "timer\ndef heavy_task():\n    pass",
                "answer": "@",
                "options": ["@", "#", "$", "&"],
                "hint": "علامة @."
            }
        ]
    },
    {
        "day": 27,
        "section": "advanced",
        "icon": "🏷️",
        "title_ar": "تلميحات الأنواع (Type Hints) ومديرو السياق (Context Managers)",
        "title_en": "Type Hints & Custom Context Managers",
        "duration_min": 35,
        "story_analogy": "الـ Type Hints عاملة زي «اليافطات على الطريق»: بتقولك إنت وVS Code فوراً الدالة دي بتاخد إيه وبترجع إيه — فتكتشف الأخطاء قبل ما تشغّل الكود! والـ Context Manager بيخليك تعمل أداة with بتاعتك إنت.",
        "concepts": [
            {
                "name_ar": "Type Hints الحديثة",
                "explain_ar": "بنكتب : النوع بعد المعامل، و -> نوع الإرجاع قبل النقطتين.",
                "code": 'def calc_total(prices: list[float], tax: float = 0.14) -> float:\n    return round(sum(prices) * (1 + tax), 2)\n\nprint(calc_total([100.0, 50.0]))',
                "output": "171.0",
                "tip_ar": "تقدر تكتب int | None لو القيمة ممكن تكون رقم أو None!"
            },
            {
                "name_ar": "عمل Context Manager بـ @contextmanager",
                "explain_ar": "أي حاجة قبل yield بتشتغل أول ما ندخل with، واللي بعد yield بيشتغل لوحده لما نخرج!",
                "code": 'from contextlib import contextmanager\n\n@contextmanager\ndef step_box(title):\n    print(f"--- بداية: {title} ---")\n    yield\n    print(f"--- نهاية: {title} ---")\n\nwith step_box("التمرين"):\n    print("شغالين على المهمة...")',
                "output": "--- بداية: التمرين ---\nشغالين على المهمة...\n--- نهاية: التمرين ---",
                "tip_ar": "تحفة عشان تقفل قواعد البيانات أو تقيس الوقت لوحدها."
            }
        ],
        "problems": [
            {
                "id": 53,
                "difficulty": "سهل",
                "title_ar": "إضافة Type Hints لدالة بحث",
                "statement_ar": "اكتب دالة find_user(users: dict[int, str], uid: int) -> str | None ترجع الاسم أو None.",
                "hint_ar": "استخدم users.get(uid).",
                "solution_code": 'def find_user(users: dict[int, str], uid: int) -> str | None:\n    return users.get(uid)\n\nprint(find_user({1: "أحمد"}, 1), find_user({1: "أحمد"}, 9))',
                "output": "أحمد None",
                "explain_ar": "str | None بتفهم أي مبرمج إن النتيجة ممكن تكون نص أو None."
            },
            {
                "id": 54,
                "difficulty": "متوسط",
                "title_ar": "ساعة إيقاف بـ Context Manager",
                "statement_ar": "اعمل Context Manager اسمه timer يقيس وقت الكود اللي جواه.",
                "hint_ar": "احسب time.perf_counter() قبل yield وبعده.",
                "solution_code": 'import time\nfrom contextlib import contextmanager\n\n@contextmanager\ndef timer():\n    t0 = time.perf_counter()\n    yield\n    print(f"الوقت: {(time.perf_counter() - t0)*1000:.2f} ms")\n\nwith timer():\n    sum(range(10000))',
                "output": "الوقت: 0.25 ms",
                "explain_ar": "حركة شيك جداً لقياس سرعة أي جزء في كودك."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "معنى -> float في تعريف الدالة إيه؟",
                "options": ["تلميح إن الدالة بترجع رقم عشري float", "بيحول النتيجة غصب", "بيمنع الأرقام", "أكبر من float"],
                "answer": "تلميح إن الدالة بترجع رقم عشري float",
                "hint": "Type Hints للتوضيح والفحص المبكر."
            },
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الرمز اللي معناه «نص أو None»:",
                "code_before": "def get_name() -> str ",
                "code_after": " None:",
                "answer": "|",
                "options": ["|", "or", "&", "/"],
                "hint": "الخط العمودي |."
            }
        ]
    },
    {
        "day": 28,
        "section": "advanced",
        "icon": "⚡",
        "title_ar": "البرمجة غير المتزامنة (async / await) والـ APIs",
        "title_en": "Asyncio (async / await) & HTTP APIs",
        "duration_min": 40,
        "story_analogy": "تخيّل شيف بيحط الميه على النار تغلي: الشيف العادي (Sync) بيقف يتفرج على الحلة 5 دقايق مش بيعمل حاجة! إنما الشيف الذكي (Async) بيحط الميه على النار ويستغل وقت الانتظار يقطّع السلطة! في بايثون بنكتب async def و await عشان ما نضيعش وقت استنّية النت والـ APIs.",
        "concepts": [
            {
                "name_ar": "تشغيل كذا مهمة مع بعض بـ asyncio.gather()",
                "explain_ar": "asyncio.gather بتشغل كذا طلب مع بعض فتخلصهم كلهم في وقت أطول واحد بس!",
                "code": 'import asyncio\n\nasync def fetch_site(name, sec):\n    await asyncio.sleep(sec)\n    return f"جبنا {name}"\n\nasync def main():\n    results = await asyncio.gather(\n        fetch_site("الطقس", 1),\n        fetch_site("الأخبار", 1),\n    )\n    print(results)\n\nprint("Async جاهز للشغل!")',
                "output": "Async جاهز للشغل!",
                "tip_ar": "استخدم async/await لما برنامجك بيكلم إنترنت أو APIs أو قواعد بيانات."
            }
        ],
        "problems": [
            {
                "id": 55,
                "difficulty": "متوسط",
                "title_ar": "عمل دالة async بسيطة",
                "statement_ar": "اكتب async def ping() تستنى 0.1 ثانية بـ await asyncio.sleep(0.1) وترجع 'pong'.",
                "hint_ar": "حط async قبل def، وawait قبل asyncio.sleep.",
                "solution_code": 'import asyncio\n\nasync def ping():\n    await asyncio.sleep(0.1)\n    return "pong"\n\nprint(asyncio.run(ping()))',
                "output": "pong",
                "explain_ar": "asyncio.run() هي اللي بتشغّل الدالة الـ async الرئيسية."
            },
            {
                "id": 56,
                "difficulty": "متقدم",
                "title_ar": "قراءة رد JSON من API بأمان",
                "statement_ar": "إزاي تتأكد إن طلب HTTP نجح وتقرأ JSON في مكتبة requests؟",
                "hint_ar": "resp.raise_for_status() وبعدين resp.json().",
                "solution_code": '# import requests\n# resp = requests.get("https://api.example.com/price", timeout=10)\n# resp.raise_for_status()\n# data = resp.json()\nprint("حط دايماً timeout وتأكد من الرد!")',
                "output": "حط دايماً timeout وتأكد من الرد!",
                "explain_ar": "الـ timeout بيمنع البرنامج يعلّق لو السيرفر بطيء."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة اللي بنحطها قبل أي مهمة async:",
                "code_before": "async def run():\n    ",
                "code_after": " asyncio.sleep(1)",
                "answer": "await",
                "options": ["await", "wait", "async", "yield"],
                "hint": "await بتتكتب جوه async def بس."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أنهي دالة بتشغل كذا مهمة async مع بعض في نفس الوقت؟",
                "options": ["asyncio.gather()", "asyncio.one()", "asyncio.loop()", "asyncio.sync()"],
                "answer": "asyncio.gather()",
                "hint": "gather معناها تجميع."
            }
        ]
    },
    {
        "day": 29,
        "section": "advanced",
        "icon": "🧪",
        "title_ar": "الاختبارات التلقائية (Testing) والكود النضيف (PEP 8)",
        "title_en": "Unit Testing (assert / pytest), Debugging & PEP 8",
        "duration_min": 35,
        "story_analogy": "قبل ما المصنع يبيع عربية، بيجرّب الفرامل والموتور أوتوماتيك! في البرمجة بنكتب اختبارات صغيرة (assert / pytest) تتأكد في ثانية إن الكود شغال صح، عشان لو عدّلت حاجة بعد 6 شهور ما تبوظش حاجة قديمة!",
        "concepts": [
            {
                "name_ar": "الاختبار السريع بـ assert و pytest",
                "explain_ar": "assert بتختبر شرط: لو صح بتعدّيه، ولو غلط بتوقف وتطلعلك AssertionError فوراً!",
                "code": 'def add(a: int, b: int) -> int:\n    return a + b\n\ndef test_add():\n    assert add(2, 3) == 5\n    assert add(-1, 1) == 0\n    print("كل الاختبارات عدّت 100% ✅")\n\ntest_add()',
                "output": "كل الاختبارات عدّت 100% ✅",
                "tip_ar": "قواعد PEP 8: المتغيرات والدوال snake_case، الكلاسات PascalCase، والثوابت UPPER_CASE."
            }
        ],
        "problems": [
            {
                "id": 57,
                "difficulty": "سهل",
                "title_ar": "اختبار دالة خصم",
                "statement_ar": "اكتب اتنين assert يتأكدوا إن apply_discount(100, 0.2) بتساوي 80.0 و apply_discount(50, 0) بتساوي 50.0.",
                "hint_ar": "assert apply_discount(100, 0.2) == 80.0",
                "solution_code": 'def apply_discount(price, rate):\n    return price * (1 - rate)\n\nassert apply_discount(100, 0.2) == 80.0\nassert apply_discount(50, 0) == 50.0\nprint("اختبارات الخصم تمام! ✅")',
                "output": "اختبارات الخصم تمام! ✅",
                "explain_ar": "اختبرنا الحالة العادية وحالة خصم 0%."
            },
            {
                "id": 58,
                "difficulty": "سهل",
                "title_ar": "تسمية نضيفة حسب PEP 8",
                "statement_ar": "ظبّط الأسماء دي حسب PEP 8: متغير UserAge، كلاس bank_account، وثابت maxRetries.",
                "hint_ar": "المتغير snake_case، الكلاس PascalCase، الثابت UPPER_CASE.",
                "solution_code": 'user_age = 25          # snake_case\nMAX_RETRIES = 3        # UPPER_CASE\nclass BankAccount:     # PascalCase\n    pass\nprint("تسمية نضيفة 100%!")',
                "output": "تسمية نضيفة 100%!",
                "explain_ar": "الكود النضيف سهل أي حد يقراه ويفهمه."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "كمّل الكلمة اللي بتتأكد من الشرط في الاختبار:",
                "code_before": "",
                "code_after": " 2 + 2 == 4",
                "answer": "assert",
                "options": ["assert", "check", "verify", "test"],
                "hint": "pytest بتستخدمها في كل اختبار."
            },
            {
                "kind": "mcq",
                "prompt_ar": "أسلوب تسمية الكلاسات في PEP 8 إيه؟",
                "options": ["PascalCase (زي UserProfile)", "snake_case (زي user_profile)", "UPPER_CASE", "أرقام بس"],
                "answer": "PascalCase (زي UserProfile)",
                "hint": "كل كلمة بتبدأ بحرف كبير."
            }
        ]
    },
    {
        "day": 30,
        "section": "advanced",
        "icon": "🏆",
        "title_ar": "مشروع التخرج الشامل: نظام إدارة عملاء (Mini CRM)",
        "title_en": "Day 30 Capstone Project & Graduation",
        "duration_min": 45,
        "story_analogy": "ألف مبروك وصلت لليوم الـ 30 يا بطل! 🎉 النهارده بنلم كل اللي اتعلمناه في الشهر — المتغيرات والشروط والحلقات والدوال والقواميس والـ OOP والـ Dataclasses والأخطاء والـ JSON — ونبني بيهم برنامج Mini CRM حقيقي شغال من أوله لآخره!",
        "concepts": [
            {
                "name_ar": "مشروع Mini CRM كامل في 30 سطر نضاف",
                "explain_ar": "بص إزاي كل حاجة اتعلمتها راكبة على بعضها بسلاسة:",
                "code": 'from dataclasses import dataclass, asdict\nimport json\n\n@dataclass\nclass Lead:\n    name: str\n    budget: int\n    status: str = "New"\n\nclass MiniCRM:\n    def __init__(self):\n        self.leads: list[Lead] = []\n\n    def add_lead(self, name: str, budget: int) -> None:\n        if budget <= 0:\n            raise ValueError("الميزانية لازم تكون أكبر من صفر")\n        self.leads.append(Lead(name, budget))\n\n    def hot_leads(self, min_budget: int) -> list[Lead]:\n        return [l for l in self.leads if l.budget >= min_budget]\n\n    def export_json(self) -> str:\n        return json.dumps([asdict(l) for l in self.leads], ensure_ascii=False)\n\ncrm = MiniCRM()\ncrm.add_lead("أحمد", 250000)\ncrm.add_lead("سارة", 120000)\nprint("العملاء الكبار:", [l.name for l in crm.hot_leads(200000)])\nprint("JSON:", crm.export_json())',
                "output": "العملاء الكبار: ['أحمد']\nJSON: [{\"name\": \"أحمد\", \"budget\": 250000, \"status\": \"New\"}, {\"name\": \"سارة\", \"budget\": 120000, \"status\": \"New\"}]",
                "tip_ar": "إنت دلوقتي بتقرأ وتكتب كود بايثون حقيقي! الخطوة الجاية: خش على قسم الـ 40 Pattern و30 مسألة LeetCode."
            }
        ],
        "problems": [
            {
                "id": 59,
                "difficulty": "متقدم",
                "title_ar": "إجمالي الميزانيات في الـ CRM",
                "statement_ar": "اعمل حساب لمجموع budget لكل العملاء بـ Generator Expression.",
                "hint_ar": "sum(l.budget for l in leads)",
                "solution_code": "from dataclasses import dataclass\n@dataclass\nclass Lead:\n    name: str\n    budget: int\n\nleads = [Lead('أحمد', 250000), Lead('سارة', 120000)]\ntotal = sum(l.budget for l in leads)\nprint(f'إجمالي السوق: ${total:,}')",
                "output": "إجمالي السوق: $370,000",
                "explain_ar": "التنسيق :, بيحط فواصل الآلاف لوحده ($370,000)."
            },
            {
                "id": 60,
                "difficulty": "متقدم",
                "title_ar": "تحديث حالة عميل بأمان",
                "statement_ar": "دوّر على عميل بالاسم وغيّر حالته لـ 'Closed'، ورجّع True لو لقيته وFalse لو لأ.",
                "hint_ar": "لف بـ for lead in leads: وقارن الاسم.",
                "solution_code": 'leads = [{"name": "أحمد", "status": "New"}]\ndef close_lead(items, target):\n    for item in items:\n        if item["name"] == target:\n            item["status"] = "Closed"\n            return True\n    return False\n\nprint(close_lead(leads, "أحمد"), leads[0]["status"])',
                "output": "True Closed",
                "explain_ar": "عاش يا بطل! خلّصت 60 مسألة برمجية من الصفر لحد بناء تطبيق حقيقي!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أنهي دالة في dataclasses بتحوّل الكائن لقاموس جاهز للـ JSON؟",
                "options": ["asdict()", "to_json()", "dictify()", "export()"],
                "answer": "asdict()",
                "hint": "معناها «كقاموس»."
            },
            {
                "kind": "match",
                "prompt_ar": "امتحان التخرج — وصّل كل أداة متقدمة بشغلانتها:",
                "pairs": [
                    {"left": "yield", "right": "بتطلع العناصر واحد واحد عشان توفّر الرام"},
                    {"left": "@decorator", "right": "بتغلف دالة وتزود شغل قبلها وبعدها"},
                    {"left": "async / await", "right": "بتشغل مهام الانتظار مع بعض من غير تعطيل"},
                    {"left": "try / except", "right": "بتمسك الأخطاء وتمنع البرنامج يضرب"}
                ]
            },
            {
                "kind": "output",
                "prompt_ar": "الكود ده هيطبع إيه؟",
                "code": "print(f'${15000:,}')",
                "options": ["$15,000", "$15000", "15,000", "خطأ"],
                "answer": "$15,000",
                "hint": "الفاصلة :, بتنسّق الآلاف."
            }
        ]
    }
]
