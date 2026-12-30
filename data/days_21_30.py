# -*- coding: utf-8 -*-
"""Days 21 to 30: OOP (Classes, Encapsulation, Inheritance, Dunder/Dataclasses) & Advanced Python (Generators, Decorators, Type Hints, Async, Testing & Capstone)."""

DAYS_21_30 = [
    {
        "day": 21,
        "section": "oop",
        "icon": "🏭",
        "title_ar": "البرمجة كائنية التوجه OOP: الكلاسات والكائنات (class / __init__ / self)",
        "title_en": "OOP Foundations: Classes, Objects, __init__ & self",
        "duration_min": 40,
        "story_analogy": "تخيّل أن الـ Class هو «قالب بسكويت» أو «مخطط سيارة»، والـ Object هو «السيارة الحقيقية» التي خرجت من القالب! من قالب واحد اسمه Car نصنع مئات السيارات بألوان وأسعار مختلفة. والدالة __init__ هي لحظة «ولادة الكائن»، وكلمة self تعني «أنا — هذا الكائن بالذات»!",
        "concepts": [
            {
                "name_ar": "إنشاء كلاس وصناعة كائنات منه",
                "explain_ar": "نضع الخصائص (Attributes) داخل __init__، والأفعال (Methods) كدوال داخل الكلاس.",
                "code": 'class Robot:\n    def __init__(self, name, battery=100):\n        self.name = name\n        self.battery = battery\n\n    def greet(self):\n        return f"مرحباً، أنا الروبوت {self.name} وبطاريتي {self.battery}%"\n\nr1 = Robot("أطلس")\nr2 = Robot("نوفا", 80)\nprint(r1.greet())\nprint(r2.greet())',
                "output": "مرحباً، أنا الروبوت أطلس وبطاريتي 100%\nمرحباً، أنا الروبوت نوفا وبطاريتي 80%",
                "tip_ar": "أول معامل في كل دالة داخل الكلاس يكون self، وبايثون تمرره لك تلقائياً!"
            }
        ],
        "problems": [
            {
                "id": 41,
                "difficulty": "سهل",
                "title_ar": "كلاس حساب بنكي بسيط",
                "statement_ar": "اصنع كلاس BankAccount له owner و balance ودالة deposit(amount) تزيد الرصيد.",
                "hint_ar": "داخل deposit اكتب self.balance += amount.",
                "solution_code": 'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n\nacc = BankAccount("أحمد", 100)\nacc.deposit(50)\nprint(acc.owner, acc.balance)',
                "output": "أحمد 150",
                "explain_ar": "كل كائن BankAccount يحتفظ برصيده المستقل داخل self.balance."
            },
            {
                "id": 42,
                "difficulty": "سهل",
                "title_ar": "كلاس مستطيل يحسب مساحته",
                "statement_ar": "اصنع كلاس Rectangle يأخذ w و h وله دالة area() ترجع المساحة.",
                "hint_ar": "return self.w * self.h",
                "solution_code": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h\n\nprint(Rectangle(6, 4).area())",
                "output": "24",
                "explain_ar": "جمعنا البيانات (w, h) والوظيفة (area) في كائن واحد منظم."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما وظيفة الدالة __init__ داخل الكلاس؟",
                "options": ["تهيئة خصائص الكائن فور إنشائه", "حذف الكائن من الذاكرة", "طباعة الكائن فقط", "تحويل الكائن إلى نص"],
                "answer": "تهيئة خصائص الكائن فور إنشائه",
                "hint": "هي اختصار initialize (التهيئة عند الولادة)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل المعامل الأول الذي يشير إلى الكائن نفسه داخل دوال الكلاس:",
                "code_before": "class Dog:\n    def bark(",
                "code_after": "):\n        return 'Woof!'",
                "answer": "self",
                "options": ["self", "this", "me", "obj"],
                "hint": "في بايثون نستخدم self."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الفرق بين Class و Object؟",
                "options": ["Class هو القالب/المخطط، وObject هو النسخة الحقيقية المصنوعة منه", "لا يوجد فرق", "Object هو القالب", "Class للأرقام فقط"],
                "answer": "Class هو القالب/المخطط، وObject هو النسخة الحقيقية المصنوعة منه",
                "hint": "تذكّر قالب البسكويت وقطعة البسكويت."
            }
        ]
    },
    {
        "day": 22,
        "section": "oop",
        "icon": "🔐",
        "title_ar": "التغليف (Encapsulation) والخصائص @property",
        "title_en": "Encapsulation, Private Attributes & @property",
        "duration_min": 35,
        "story_analogy": "التغليف مثل «كبسولة الدواء» أو «خزنة البنك»: لا نترك أي شخص يغيّر رصيد الحساب مباشرة إلى -9999! بل نُخفي المتغير بـ _balance ونضع عليه «حارساً ذكياً» اسمه @property يتحقق من صحة أي رقم قبل حفظه.",
        "concepts": [
            {
                "name_ar": "حماية البيانات بـ @property و @setter",
                "explain_ar": "تسمح لك بقراءة وتعديل الخاصية مثل متغير عادي، لكنها تمر عبر حارس يتحقق من الشروط!",
                "code": 'class Product:\n    def __init__(self, price):\n        self._price = price\n\n    @property\n    def price(self):\n        return self._price\n\n    @price.setter\n    def price(self, val):\n        if val < 0:\n            raise ValueError("السعر لا يمكن أن يكون سالباً!")\n        self._price = val\n\np = Product(100)\np.price = 120\nprint("السعر الآمن:", p.price)',
                "output": "السعر الآمن: 120",
                "tip_ar": "شرطة واحدة _name تعني «خاص بالداخل (Protected)»، وشرطتان __name تخفي الاسم (Name Mangling)."
            }
        ],
        "problems": [
            {
                "id": 43,
                "difficulty": "متوسط",
                "title_ar": "خاصية محسوبة تلقائياً بـ @property",
                "statement_ar": "اصنع كلاس Circle له radius وخاصية @property اسمها area ترجع المساحة بدون أقواس (c.area).",
                "hint_ar": "ضع @property فوق def area(self):",
                "solution_code": "class Circle:\n    def __init__(self, radius):\n        self.radius = radius\n    @property\n    def area(self):\n        return 3.14 * (self.radius ** 2)\n\nc = Circle(10)\nprint(c.area)",
                "output": "314.0",
                "explain_ar": "بفضل @property نقرأ c.area كخاصية نظيفة بدلاً من c.area()."
            },
            {
                "id": 44,
                "difficulty": "متوسط",
                "title_ar": "سحب آمن من الرصيد",
                "statement_ar": "أضف دالة withdraw(amount) تمنع السحب إذا كان المبلغ أكبر من الرصيد _balance.",
                "hint_ar": "تحقق if amount <= self._balance ثم اطرحه.",
                "solution_code": 'class Wallet:\n    def __init__(self, balance):\n        self._balance = balance\n    def withdraw(self, amount):\n        if amount > self._balance:\n            return "رصيد غير كافٍ"\n        self._balance -= amount\n        return self._balance\n\nw = Wallet(100)\nprint(w.withdraw(40), "|", w.withdraw(200))',
                "output": "60 | رصيد غير كافٍ",
                "explain_ar": "التغليف حمى الرصيد من أن يصبح سالباً أبداً."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما الهدف من التغليف (Encapsulation) في OOP؟",
                "options": ["حماية البيانات الداخلية والتحكم في طريقة تعديلها", "تكرار الكود", "إبطاء البرنامج", "إزالة الدوال"],
                "answer": "حماية البيانات الداخلية والتحكم في طريقة تعديلها",
                "hint": "تذكّر خزنة البنك والحارس."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل المزخرف الذي يحوّل دالة داخل الكلاس إلى خاصية تُقرأ بدون أقواس:",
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
        "story_analogy": "الوراثة مثل «الأب والأبناء»: كلاس Animal فيه الأكل والنوم، ثم كلاس Dog و Cat يرثان منه كل شيء ويضيف كل واحد صوته الخاص! وتعدد الأشكال (Polymorphism) يعني أننا نقول لأي حيوان speak() فيرد الكلب بـ Woof والقطة بـ Meow بنفس اسم الدالة!",
        "concepts": [
            {
                "name_ar": "الوراثة واستخدام super()",
                "explain_ar": "نكتب اسم الكلاس الأب بين قوسين: class Child(Parent):، وننادي super().__init__() لتشغيل تهيئة الأب.",
                "code": 'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def speak(self):\n        return "..."\n\nclass Dog(Animal):\n    def speak(self):\n        return f"{self.name}: هاو هاو 🐶"\n\nclass Cat(Animal):\n    def speak(self):\n        return f"{self.name}: مياو 🐱"\n\nfor pet in [Dog("ريكس"), Cat("لونا")]:\n    print(pet.speak())',
                "output": "ريكس: هاو هاو 🐶\nلونا: مياو 🐱",
                "tip_ar": "إعادة كتابة دالة الأب داخل الابن تسمى Overriding وهي أساس الـ Polymorphism!"
            }
        ],
        "problems": [
            {
                "id": 45,
                "difficulty": "متوسط",
                "title_ar": "موظف ومدير باستخدام super()",
                "statement_ar": "اصنع كلاس Employee(name, salary) وكلاس Manager يرث منه ويضيف bonus.",
                "hint_ar": "استخدم super().__init__(name, salary) داخل Manager.",
                "solution_code": 'class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        super().__init__(name, salary)\n        self.bonus = bonus\n    def total_pay(self):\n        return self.salary + self.bonus\n\nm = Manager("خالد", 5000, 1200)\nprint(m.name, m.total_pay())',
                "output": "خالد 6200",
                "explain_ar": "super() وفّرت علينا إعادة كتابة تهيئة الاسم والراتب."
            },
            {
                "id": 46,
                "difficulty": "سهل",
                "title_ar": "التحقق من نوع الكائن بـ isinstance()",
                "statement_ar": "تحقق هل الكائن d المصنوع من Dog يُعتبر أيضاً من نوع Animal.",
                "hint_ar": "استخدم isinstance(d, Animal).",
                "solution_code": "class Animal: pass\nclass Dog(Animal): pass\nd = Dog()\nprint(isinstance(d, Dog), isinstance(d, Animal))",
                "output": "True True",
                "explain_ar": "لأن Dog يرث من Animal، فكل كلب هو أيضاً حيوان!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما وظيفة super() داخل الكلاس الابن؟",
                "options": ["استدعاء دوال أو __init__ الخاصة بالكلاس الأب", "حذف الكلاس الأب", "إنشاء ملف جديد", "تكرار الحلقة"],
                "answer": "استدعاء دوال أو __init__ الخاصة بالكلاس الأب",
                "hint": "super تعني الأعلى (الكلاس الأب)."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل تعريف كلاس ElectricCar لكي يرث من Car:",
                "code_before": "class ElectricCar(",
                "code_after": "):\n    pass",
                "answer": "Car",
                "options": ["Car", "extends Car", "super", "parent"],
                "hint": "نضع اسم الكلاس الأب مباشرة بين الأقواس."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ماذا يعني تعدد الأشكال (Polymorphism)؟",
                "options": ["نفس اسم الدالة يعمل بطرق مختلفة حسب نوع الكائن", "كتابة الكود بملف واحد", "منع الوراثة", "استخدام أرقام فقط"],
                "answer": "نفس اسم الدالة يعمل بطرق مختلفة حسب نوع الكائن",
                "hint": "مثل speak() للكلب والقطة."
            }
        ]
    },
    {
        "day": 24,
        "section": "oop",
        "icon": "🪄",
        "title_ar": "الدوال السحرية (Dunder Methods) والـ Dataclasses",
        "title_en": "Magic Methods (__str__, __len__, __eq__) & @dataclass",
        "duration_min": 35,
        "story_analogy": "الدوال السحرية (التي تبدأ وتنتهي بشرطتين مثل __str__ و __len__) هي التي تجعل كائناتك تتصرف مثل أنواع بايثون الأصلية — فتطبع بشكل جميل بـ print() وتُقارن بـ == وتُقاس بـ len()! والـ @dataclass هي اختصار سحري يكتب لك __init__ و __repr__ و __eq__ تلقائياً!",
        "concepts": [
            {
                "name_ar": "الدوال السحرية __str__ و __len__",
                "explain_ar": "__str__ تحدد شكل الكائن عند طباعته بـ print()، و__len__ تحدد ناتج len(obj).",
                "code": 'class Playlist:\n    def __init__(self, name, songs):\n        self.name = name\n        self.songs = songs\n    def __str__(self):\n        return f"قائمة {self.name} ({len(self.songs)} أغاني)"\n    def __len__(self):\n        return len(self.songs)\n\np = Playlist("تركيز", ["A", "B", "C"])\nprint(p)\nprint("الطول:", len(p))',
                "output": "قائمة تركيز (3 أغاني)\nالطول: 3",
                "tip_ar": "كلمة Dunder هي اختصار Double Underscore (شرطتان سفليتان)."
            },
            {
                "name_ar": "الاختصار الحديث @dataclass",
                "explain_ar": "بدلاً من كتابة __init__ طويلة، @dataclass تكتبها لك تلقائياً مع الطباعة والمقارنة!",
                "code": 'from dataclasses import dataclass\n\n@dataclass\nclass House:\n    city: str\n    price: int\n\nh1 = House("Austin", 320000)\nh2 = House("Austin", 320000)\nprint(h1)\nprint("متطابقان؟", h1 == h2)',
                "output": "House(city='Austin', price=320000)\nمتطابقان؟ True",
                "tip_ar": "@dataclass من أحب ميزات بايثون الحديثة للمشاريع الحقيقية والـ APIs."
            }
        ],
        "problems": [
            {
                "id": 47,
                "difficulty": "سهل",
                "title_ar": "كلاس كتاب بـ @dataclass",
                "statement_ar": "اصنع @dataclass باسم Book يحتوي على title و pages (افتراضي 100) ثم اطبع كائناً منه.",
                "hint_ar": "استورد dataclass من dataclasses.",
                "solution_code": 'from dataclasses import dataclass\n\n@dataclass\nclass Book:\n    title: str\n    pages: int = 100\n\nprint(Book("بايثون للجميع", 250))',
                "output": "Book(title='بايثون للجميع', pages=250)",
                "explain_ar": "وفّرنا 10 أسطر من الكود المكرر بفضل @dataclass."
            },
            {
                "id": 48,
                "difficulty": "متوسط",
                "title_ar": "جمع كائنين بـ __add__",
                "statement_ar": "اصنع كلاس Money(amount) يدعم الجمع m1 + m2 باستخدام __add__.",
                "hint_ar": "def __add__(self, other): return Money(self.amount + other.amount)",
                "solution_code": "class Money:\n    def __init__(self, amount):\n        self.amount = amount\n    def __add__(self, other):\n        return Money(self.amount + other.amount)\n    def __str__(self):\n        return f'${self.amount}'\n\nprint(Money(50) + Money(75))",
                "output": "$125",
                "explain_ar": "__add__ هي التي تشغّل علامة + بين كائنين!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أي دالة سحرية تستدعيها بايثون عند استخدام print(obj)؟",
                "options": ["__str__", "__init__", "__len__", "__add__"],
                "answer": "__str__",
                "hint": "اختصار string."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما فائدة المزخرف @dataclass؟",
                "options": ["يولّد __init__ و __repr__ و __eq__ تلقائياً لتقليل الكود المكرر", "يحفظ الكلاس في ملف", "يحذف الكلاس", "يشفّر البيانات"],
                "answer": "يولّد __init__ و __repr__ و __eq__ تلقائياً لتقليل الكود المكرر",
                "hint": "مثالي لكلاسات تخزين البيانات."
            }
        ]
    },
    {
        "day": 25,
        "section": "advanced",
        "icon": "🌊",
        "title_ar": "المُكرّرات والمولّدات (Iterators & Generators بـ yield)",
        "title_en": "Iterators, Generators & yield",
        "duration_min": 35,
        "story_analogy": "لو أردت قراءة كتاب من مليون سطر: القائمة العادية (List) تضع المليون سطر كلها في ذاكرة الرام دفعة واحدة فتختنق! أما الـ Generator باستخدام yield فمثل «صنبور المياه»: يعطيك سطراً واحداً فقط كلما طلبته، فيوفّر 99% من الذاكرة!",
        "concepts": [
            {
                "name_ar": "دالة المولّد باستخدام yield",
                "explain_ar": "yield تشبه return، لكنها لا تُنهي الدالة بل «توقفها مؤقتاً» وتكمل من مكانها في المرة التالية!",
                "code": "def count_up(limit):\n    n = 1\n    while n <= limit:\n        yield n\n        n += 1\n\nfor num in count_up(4):\n    print(num, end=' ')",
                "output": "1 2 3 4 ",
                "tip_ar": "يمكنك عمل Generator سريع بأقواس دائرية: (x*x for x in range(1000000)) بدون استهلاك رام!"
            }
        ],
        "problems": [
            {
                "id": 49,
                "difficulty": "متوسط",
                "title_ar": "مولّد الأرقام الزوجية",
                "statement_ar": "اكتب مولّداً even_gen(limit) يولّد الأرقام الزوجية حتى limit باستخدام yield.",
                "hint_ar": "for i in range(0, limit + 1, 2): yield i",
                "solution_code": "def even_gen(limit):\n    for i in range(0, limit + 1, 2):\n        yield i\n\nprint(list(even_gen(8)))",
                "output": "[0, 2, 4, 6, 8]",
                "explain_ar": "يولّد كل رقم زوجي عند الطلب فقط."
            },
            {
                "id": 50,
                "difficulty": "متوسط",
                "title_ar": "مجموع مليون مربع بدون استهلاك الذاكرة",
                "statement_ar": "احسب مجموع مربعات الأرقام من 1 إلى 1000 باستخدام Generator Expression داخل sum().",
                "hint_ar": "sum(x * x for x in range(1, 1001))",
                "solution_code": "total = sum(x * x for x in range(1, 1001))\nprint('المجموع:', total)",
                "output": "المجموع: 333833500",
                "explain_ar": "لم يتم إنشاء قائمة في الذاكرة أصلاً — حُسب المجموع عنصراً بعنصر!"
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية التي تحوّل الدالة إلى Generator:",
                "code_before": "def gen():\n    ",
                "code_after": " 1\n    yield 2",
                "answer": "yield",
                "options": ["yield", "return", "emit", "next"],
                "hint": "معناها «أنتِج وتوقف مؤقتاً»."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الميزة الكبرى للـ Generator مقارنة بالـ List عند التعامل مع ملايين السطور؟",
                "options": ["يوفّر الذاكرة (RAM) لأنه ينتج عنصراً واحداً عند الطلب", "يعكس ترتيب البيانات", "يرتب البيانات تلقائياً", "لا يمكن استخدامه في for"],
                "answer": "يوفّر الذاكرة (RAM) لأنه ينتج عنصراً واحداً عند الطلب",
                "hint": "تذكّر صنبور المياه."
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
        "story_analogy": "الـ Decorator مثل «ورق الهدايا»! لديك دالة جاهزة (الهدية)، وتريد إضافة ميزة حولها — مثل قياس سرعة تنفيذها أو التأكد أن المستخدم مسجّل دخول — بدون أن تغيّر كود الدالة نفسها! تضع فوقها @اسم_المزخرف فتتغلف تلقائياً!",
        "concepts": [
            {
                "name_ar": "كتابة Decorator عملي",
                "explain_ar": "المزخرف هو دالة تستقبل دالة وتُرجع دالة مغلّفة (wrapper) تنفّذ كوداً قبل وبعد الدالة الأصلية.",
                "code": 'def announce(func):\n    def wrapper(*args, **kwargs):\n        print("▶️ بدء التشغيل...")\n        res = func(*args, **kwargs)\n        print("✅ تم الانتهاء!")\n        return res\n    return wrapper\n\n@announce\ndef say_hi(name):\n    print(f"أهلاً {name}")\n\nsay_hi("أحمد")',
                "output": "▶️ بدء التشغيل...\nأهلاً أحمد\n✅ تم الانتهاء!",
                "tip_ar": "في المشاريع الكبيرة نضع @functools.wraps(func) فوق wrapper للحفاظ على اسم الدالة الأصلية."
            }
        ],
        "problems": [
            {
                "id": 51,
                "difficulty": "متقدم",
                "title_ar": "مزخرف يحوّل الناتج لحروف كبيرة",
                "statement_ar": "اصنع Decorator اسمه uppercase يجعل أي دالة ترجع نصاً بحروف كبيرة تلقائياً.",
                "hint_ar": "داخل wrapper أرجع func(*args, **kwargs).upper().",
                "solution_code": 'def uppercase(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs).upper()\n    return wrapper\n\n@uppercase\ndef greet():\n    return "hello python"\n\nprint(greet())',
                "output": "HELLO PYTHON",
                "explain_ar": "غلفنا الدالة الأصلية وعدّلنا ناتجها دون لمس سطر واحد داخل greet()."
            },
            {
                "id": 52,
                "difficulty": "متقدم",
                "title_ar": "دالة Closure لصناعة مضاعفات",
                "statement_ar": "اكتب دالة make_multiplier(factor) ترجع دالة تضرب أي رقم في factor.",
                "hint_ar": "الدالة الداخلية تتذكر قيمة factor حتى بعد انتهاء الدالة الخارجية!",
                "solution_code": "def make_multiplier(factor):\n    def mult(x):\n        return x * factor\n    return mult\n\ntimes3 = make_multiplier(3)\nprint(times3(10))",
                "output": "30",
                "explain_ar": "تذكّر الدالة الداخلية لمتغير factor من الدالة الخارجية هو ما يُسمى Closure."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ما وظيفة الـ Decorator (@my_dec) في بايثون؟",
                "options": ["إضافة سلوك قبل أو بعد دالة دون تعديل كودها الداخلي", "حذف الدالة", "تحويل الدالة إلى قائمة", "تكرار الملف"],
                "answer": "إضافة سلوك قبل أو بعد دالة دون تعديل كودها الداخلي",
                "hint": "تذكّر ورق الهدايا الذي يغلف الهدية."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الرمز المستخدم لتطبيق Decorator فوق دالة:",
                "code_before": "",
                "code_after": "timer\ndef heavy_task():\n    pass",
                "answer": "@",
                "options": ["@", "#", "$", "&"],
                "hint": "علامة @ فوق تعريف الدالة."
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
        "story_analogy": "الـ Type Hints مثل «اللافتات الإرشادية على الطريق»: تخبرك أنت ومحرر الأكواد (VS Code) فوراً أن هذه الدالة تتوقع نصاً وترجع رقماً — فتكتشف الأخطاء قبل حتى أن تشغّل الكود! والـ Context Manager هو كيفية صناعة أداة with خاصة بك.",
        "concepts": [
            {
                "name_ar": "Type Hints الحديثة (بايثون 3.10+)",
                "explain_ar": "نضع : نوع بعد المعامل، و -> نوع_الإرجاع قبل النقطتين.",
                "code": 'def calc_total(prices: list[float], tax: float = 0.14) -> float:\n    return round(sum(prices) * (1 + tax), 2)\n\nprint(calc_total([100.0, 50.0]))',
                "output": "171.0",
                "tip_ar": "يمكنك كتابة int | None عندما تقبل القيمة رقماً أو None!"
            },
            {
                "name_ar": "صناعة Context Manager بـ @contextmanager",
                "explain_ar": "أي شيء قبل yield يعمل عند الدخول في with، وأي شيء بعد yield يعمل تلقائياً عند الخروج!",
                "code": 'from contextlib import contextmanager\n\n@contextmanager\ndef step_box(title):\n    print(f"--- بداية: {title} ---")\n    yield\n    print(f"--- نهاية: {title} ---")\n\nwith step_box("التدريب"):\n    print("جاري تنفيذ المهمة...")',
                "output": "--- بداية: التدريب ---\nجاري تنفيذ المهمة...\n--- نهاية: التدريب ---",
                "tip_ar": "ممتازة لإغلاق اتصالات قواعد البيانات وقياس الزمن تلقائياً."
            }
        ],
        "problems": [
            {
                "id": 53,
                "difficulty": "سهل",
                "title_ar": "إضافة Type Hints لدالة بحث",
                "statement_ar": "اكتب توقيع دالة find_user(users: dict[int, str], uid: int) -> str | None ترجع الاسم أو None.",
                "hint_ar": "استخدم users.get(uid).",
                "solution_code": 'def find_user(users: dict[int, str], uid: int) -> str | None:\n    return users.get(uid)\n\nprint(find_user({1: "أحمد"}, 1), find_user({1: "أحمد"}, 9))',
                "output": "أحمد None",
                "explain_ar": "str | None توضح لأي مبرمج أن النتيجة قد تكون نصاً أو None."
            },
            {
                "id": 54,
                "difficulty": "متوسط",
                "title_ar": "مؤقت زمني بـ Context Manager",
                "statement_ar": "اصنع Context Manager باسم timer يقيس الوقت بين بداية ونهاية الكود داخله.",
                "hint_ar": "سجل time.perf_counter() قبل yield وبعده.",
                "solution_code": 'import time\nfrom contextlib import contextmanager\n\n@contextmanager\ndef timer():\n    t0 = time.perf_counter()\n    yield\n    print(f"الزمن: {(time.perf_counter() - t0)*1000:.2f} ms")\n\nwith timer():\n    sum(range(10000))',
                "output": "الزمن: 0.25 ms",
                "explain_ar": "نمط احترافي جداً لقياس أداء أي جزء من كودك."
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "ماذا يعني الرمز -> float في تعريف دالة بايثون؟",
                "options": ["تلميح بأن الدالة تُرجع رقماً عشرياً float", "يحوّل النتيجة تلقائياً لـ float", "يمنع إرجاع الأرقام", "يعني أكبر من float"],
                "answer": "تلميح بأن الدالة تُرجع رقماً عشرياً float",
                "hint": "Type Hints هي تلميحات توثيقية وفحص مسبق."
            },
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الرمز الذي يعني «نص أو None» في بايثون الحديثة:",
                "code_before": "def get_name() -> str ",
                "code_after": " None:",
                "answer": "|",
                "options": ["|", "or", "&", "/"],
                "hint": "الخط العمودي | يعني Union (أو)."
            }
        ]
    },
    {
        "day": 28,
        "section": "advanced",
        "icon": "⚡",
        "title_ar": "البرمجة غير المتزامنة (async / await) والتعامل مع الـ APIs",
        "title_en": "Asyncio (async / await) & HTTP APIs",
        "duration_min": 40,
        "story_analogy": "تخيّل طباخاً يضع الماء على النار ليغلي: الطباخ العادي (Sync) يقف يحدّق في القدر 5 دقائق بدون أن يفعل شيئاً! أما الطباخ الذكي (Async) فيضع الماء على النار ويستغل وقت الانتظار في تقطيع السلطة! في بايثون نكتب async def و await لكي لا نضيّع وقت انتظار الإنترنت والـ APIs.",
        "concepts": [
            {
                "name_ar": "تشغيل مهام متوازية بـ asyncio.gather()",
                "explain_ar": "asyncio.gather تشغّل عدة مهام انتظار في نفس الوقت فتنتهي كلها في زمن أطول مهمة فقط!",
                "code": 'import asyncio\n\nasync def fetch_site(name, sec):\n    await asyncio.sleep(sec)\n    return f"تم جلب {name}"\n\nasync def main():\n    results = await asyncio.gather(\n        fetch_site("الطقس", 1),\n        fetch_site("الأخبار", 1),\n    )\n    print(results)\n\n# asyncio.run(main())  # تنتهي في ثانية واحدة بدلاً من ثانيتين!\nprint("Async جاهز للانطلاق!")',
                "output": "Async جاهز للانطلاق!",
                "tip_ar": "استخدم async/await عندما ينتظر برنامجك شبكة أو API أو قاعدة بيانات (I/O-bound)."
            }
        ],
        "problems": [
            {
                "id": 55,
                "difficulty": "متوسط",
                "title_ar": "تعريف دالة غير متزامنة (Coroutine)",
                "statement_ar": "اكتب دالة async def ping() تنتظر 0.1 ثانية بـ await asyncio.sleep(0.1) ثم ترجع 'pong'.",
                "hint_ar": "ضع async قبل def، وawait قبل asyncio.sleep.",
                "solution_code": 'import asyncio\n\nasync def ping():\n    await asyncio.sleep(0.1)\n    return "pong"\n\nprint(asyncio.run(ping()))',
                "output": "pong",
                "explain_ar": "asyncio.run() هي بوابة تشغيل الدالة غير المتزامنة الرئيسية."
            },
            {
                "id": 56,
                "difficulty": "متقدم",
                "title_ar": "قراءة رد JSON من API",
                "statement_ar": "كيف تتحقق من نجاح طلب HTTP (كود 200) وتقرأ بيانات JSON في مكتبة requests؟",
                "hint_ar": "resp.raise_for_status() ثم resp.json().",
                "solution_code": '# import requests\n# resp = requests.get("https://api.example.com/price", timeout=10)\n# resp.raise_for_status()\n# data = resp.json()\nprint("دائماً ضع timeout وتحقق من status_code!")',
                "output": "دائماً ضع timeout وتحقق من status_code!",
                "explain_ar": "وضع timeout يمنع تعليق البرنامج للأبد إذا بطُؤ السيرفر."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية التي نضعها قبل استدعاء مهمة غير متزامنة:",
                "code_before": "async def run():\n    ",
                "code_after": " asyncio.sleep(1)",
                "answer": "await",
                "options": ["await", "wait", "async", "yield"],
                "hint": "تستخدم await فقط داخل دالة async def."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما الدالة التي تشغّل عدة مهام async في نفس الوقت وتنتظر نتائجها كلها؟",
                "options": ["asyncio.gather()", "asyncio.one()", "asyncio.loop()", "asyncio.sync()"],
                "answer": "asyncio.gather()",
                "hint": "gather معناها «تجميع»."
            }
        ]
    },
    {
        "day": 29,
        "section": "advanced",
        "icon": "🧪",
        "title_ar": "الاختبارات التلقائية (Testing) والكود النظيف (PEP 8)",
        "title_en": "Unit Testing (assert / pytest), Debugging & PEP 8",
        "duration_min": 35,
        "story_analogy": "قبل أن تبيع سيارة، المصنع يختبر الفرامل والمحرك تلقائياً! في البرمجة نكتب اختبارات صغيرة (assert / pytest) تتأكد كل ثانية أن دوالنا تعمل صح، حتى لو عدّلنا الكود بعد 6 شهور لا نكسر شيئاً قديماً!",
        "concepts": [
            {
                "name_ar": "الاختبار السريع بـ assert و pytest",
                "explain_ar": "assert تفحص شرطاً: لو صح تسكت وتكمل، ولو خطأ تطلق AssertionError فوراً!",
                "code": 'def add(a: int, b: int) -> int:\n    return a + b\n\ndef test_add():\n    assert add(2, 3) == 5\n    assert add(-1, 1) == 0\n    print("كل الاختبارات نجحت 100% ✅")\n\ntest_add()',
                "output": "كل الاختبارات نجحت 100% ✅",
                "tip_ar": "قواعد PEP 8 الذهبية: أسماء المتغيرات والدوال snake_case، أسماء الكلاسات PascalCase، والثوابت UPPER_CASE."
            }
        ],
        "problems": [
            {
                "id": 57,
                "difficulty": "سهل",
                "title_ar": "كتابة اختبار لدالة خصم",
                "statement_ar": "اكتب 2 assert للتحقق أن apply_discount(100, 0.2) تساوي 80.0 وأن apply_discount(50, 0) تساوي 50.0.",
                "hint_ar": "assert apply_discount(100, 0.2) == 80.0",
                "solution_code": 'def apply_discount(price, rate):\n    return price * (1 - rate)\n\nassert apply_discount(100, 0.2) == 80.0\nassert apply_discount(50, 0) == 50.0\nprint("نجحت اختبارات الخصم! ✅")',
                "output": "نجحت اختبارات الخصم! ✅",
                "explain_ar": "اختبرنا الحالة العادية وحالة الحافة (خصم 0%)."
            },
            {
                "id": 58,
                "difficulty": "سهل",
                "title_ar": "تسمية احترافية وفق PEP 8",
                "statement_ar": "صحّح الأسماء التالية وفق PEP 8: متغير UserAge، كلاس bank_account، وثابت maxRetries.",
                "hint_ar": "المتغير snake_case، الكلاس PascalCase، الثابت UPPER_CASE.",
                "solution_code": 'user_age = 25          # snake_case\nMAX_RETRIES = 3        # UPPER_CASE\nclass BankAccount:     # PascalCase\n    pass\nprint("تسمية نظيفة 100% وفق PEP 8!")',
                "output": "تسمية نظيفة 100% وفق PEP 8!",
                "explain_ar": "الكود النظيف يُقرأ أكثر بكثير مما يُكتب."
            }
        ],
        "quiz": [
            {
                "kind": "cloze",
                "prompt_ar": "أكمل الكلمة المفتاحية للتحقق من شرط أثناء الاختبار:",
                "code_before": "",
                "code_after": " 2 + 2 == 4",
                "answer": "assert",
                "options": ["assert", "check", "verify", "test"],
                "hint": "تستخدمها pytest في كل اختبار."
            },
            {
                "kind": "mcq",
                "prompt_ar": "ما أسلوب التسمية القياسي لأسماء الكلاسات في PEP 8؟",
                "options": ["PascalCase (مثل UserProfile)", "snake_case (مثل user_profile)", "UPPER_CASE", "أرقام فقط"],
                "answer": "PascalCase (مثل UserProfile)",
                "hint": "كل كلمة تبدأ بحرف كبير بدون شرطة سفلية."
            }
        ]
    },
    {
        "day": 30,
        "section": "advanced",
        "icon": "🏆",
        "title_ar": "المشروع النهائي الشامل: نظام إدارة عملاء ومهام (Mini CRM)",
        "title_en": "Day 30 Capstone Project & Graduation",
        "duration_min": 45,
        "story_analogy": "مبروك وصلت لليوم الـ 30! 🎉 اليوم تجمع كل ما تعلمته في 30 يوماً — المتغيرات، الشروط، الحلقات، الدوال، القواميس، OOP، Dataclasses، معالجة الأخطاء، والـ JSON — لبناء برنامج حقيقي متكامل (Mini CRM) يعمل من الألف إلى الياء!",
        "concepts": [
            {
                "name_ar": "مشروع Mini CRM متكامل بـ 30 سطراً احترافياً",
                "explain_ar": "تأمّل كيف تندمج كل مفاهيم الـ 30 يوماً بسلاسة في مشروع واحد نظيف:",
                "code": 'from dataclasses import dataclass, asdict\nimport json\n\n@dataclass\nclass Lead:\n    name: str\n    budget: int\n    status: str = "New"\n\nclass MiniCRM:\n    def __init__(self):\n        self.leads: list[Lead] = []\n\n    def add_lead(self, name: str, budget: int) -> None:\n        if budget <= 0:\n            raise ValueError("الميزانية يجب أن تكون موجبة")\n        self.leads.append(Lead(name, budget))\n\n    def hot_leads(self, min_budget: int) -> list[Lead]:\n        return [l for l in self.leads if l.budget >= min_budget]\n\n    def export_json(self) -> str:\n        return json.dumps([asdict(l) for l in self.leads], ensure_ascii=False)\n\ncrm = MiniCRM()\ncrm.add_lead("أحمد", 250000)\ncrm.add_lead("سارة", 120000)\nprint("العملاء الكبار:", [l.name for l in crm.hot_leads(200000)])\nprint("JSON:", crm.export_json())',
                "output": "العملاء الكبار: ['أحمد']\nJSON: [{\"name\": \"أحمد\", \"budget\": 250000, \"status\": \"New\"}, {\"name\": \"سارة\", \"budget\": 120000, \"status\": \"New\"}]",
                "tip_ar": "أنت الآن تقرأ وتكتب كود بايثون احترافي حقيقي! الخطوة القادمة: ابنِ 3 مشاريع صغيرة من فكرتك."
            }
        ],
        "problems": [
            {
                "id": 59,
                "difficulty": "متقدم",
                "title_ar": "إضافة إجمالي الميزانيات للـ CRM",
                "statement_ar": "اكتب دالة total_pipeline(leads) تحسب مجموع budget لكل العملاء باستخدام Generator Expression.",
                "hint_ar": "sum(l.budget for l in leads)",
                "solution_code": "from dataclasses import dataclass\n@dataclass\nclass Lead:\n    name: str\n    budget: int\n\nleads = [Lead('أحمد', 250000), Lead('سارة', 120000)]\ntotal = sum(l.budget for l in leads)\nprint(f'إجمالي السوق: ${total:,}')",
                "output": "إجمالي السوق: $370,000",
                "explain_ar": "التنسيق :, يضيف فواصل الآلاف تلقائياً ($370,000)."
            },
            {
                "id": 60,
                "difficulty": "متقدم",
                "title_ar": "تحديث حالة عميل بأمان",
                "statement_ar": "ابحث عن عميل بالاسم وغيّر حالته إلى 'Closed'، وأرجع True إذا وجدته وFalse إذا لم تجده.",
                "hint_ar": "مرّ بـ for lead in leads: وقارن الاسم.",
                "solution_code": 'leads = [{"name": "أحمد", "status": "New"}]\ndef close_lead(items, target):\n    for item in items:\n        if item["name"] == target:\n            item["status"] = "Closed"\n            return True\n    return False\n\nprint(close_lead(leads, "أحمد"), leads[0]["status"])',
                "output": "True Closed",
                "explain_ar": "أنهيت 60 مسألة برمجية من الصفر حتى بناء تطبيق حقيقي!"
            }
        ],
        "quiz": [
            {
                "kind": "mcq",
                "prompt_ar": "أي دالة من مكتبة dataclasses تحوّل كائن dataclass إلى قاموس جاهز للـ JSON؟",
                "options": ["asdict()", "to_json()", "dictify()", "export()"],
                "answer": "asdict()",
                "hint": "معناها «كقاموس»."
            },
            {
                "kind": "match",
                "prompt_ar": "امتحان التخرج — وصّل كل مفهوم متقدم بوظيفته الصحيحة:",
                "pairs": [
                    {"left": "yield", "right": "توليد العناصر واحداً تلو الآخر لتوفير الذاكرة"},
                    {"left": "@decorator", "right": "تغليف دالة لإضافة سلوك قبلها وبعدها"},
                    {"left": "async / await", "right": "تشغيل مهام الانتظار بالتوازي دون تعطيل"},
                    {"left": "try / except", "right": "التقاط الأخطاء ومنع انهيار البرنامج"}
                ]
            },
            {
                "kind": "output",
                "prompt_ar": "ماذا سيطبع f'${15000:,}'؟",
                "code": "print(f'${15000:,}')",
                "options": ["$15,000", "$15000", "15,000", "خطأ"],
                "answer": "$15,000",
                "hint": "الفاصلة :, تنسّق الآلاف."
            }
        ]
    }
]
