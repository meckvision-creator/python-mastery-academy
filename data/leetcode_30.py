# -*- coding: utf-8 -*-
"""
Algorithmic Thinking Guide (for non-math learners) + 30 Iconic LeetCode Problems
ordered from absolute zero (#1) to advanced (#30), each with step-by-step Arabic
programming-mindset walkthroughs, real-life analogies, annotated Python code,
and pattern-recognition training.
"""

THINKING_GUIDE = {
    "intro_ar": "مفاجأة سارة: التفكير البرمجي ليس «رياضيات معقدة»! إنه مجرد «تنظيم خطوات» تفعلها يومياً بعقلك البشري، ثم ترجمتها لأدوات بايثون البسيطة. أي مبرمج محترف على LeetCode لا يخترع الحل من العدم — بل يعتمد على 8 أنماط (Patterns) متكررة فقط!",
    "five_steps": [
        {
            "step": 1,
            "icon": "🔍",
            "title_ar": "افهم المدخلات والمخرجات (Inputs → Outputs)",
            "desc_ar": "أول شيء تنظر إليه في أي Function هو: ما الـ Parameters الداخلة؟ (هل هي قائمة أرقام؟ نص؟ رقم واحد؟) وما نوع الـ Return المطلوب؟ (رقم؟ True/False؟ قائمة جديدة؟). لا تكتب سطر كود قبل أن تعرف بالضبط ماذا يدخل وماذا يخرج!"
        },
        {
            "step": 2,
            "icon": "🧠",
            "title_ar": "حلّها بمخك كإنسان أولاً (Human First)",
            "desc_ar": "انسَ البرمجة تماماً لـ 30 ثانية! خذ مثالاً صغيراً مثل [2, 7, 11] وحلّه بعينك وورقة وقلم. اسأل نفسك: «إيه اللي عيني ومخي عملوه بالضبط عشان يوصلوا للنتيجة؟»"
        },
        {
            "step": 3,
            "icon": "🗺️",
            "title_ar": "ترجم حركة مخك لنمط بايثون (Pick the Pattern)",
            "desc_ar": "هل احتجت تتذكر عنصراً مررت عليه سابقاً؟ استخدم HashMap (dict) أو Set! هل تقارن أول وآخر القائمة؟ استخدم Two Pointers! هل تبحث في قائمة مرتبة؟ Binary Search! هل «آخر ما دخل يخرج أولاً»؟ Stack!"
        },
        {
            "step": 4,
            "icon": "🐢",
            "title_ar": "ابدأ بالحل البسيط ثم حسّنه (Brute Force → Optimal)",
            "desc_ar": "لا تخجل أبداً من الحل البسيط (حتى لو كان حلقتين for داخل بعض)! بعد أن تفهمه، اسأل سؤالاً واحداً سحرياً: «فين الشغل المكرر اللي أقدر أحفظه في قاموس أو متغير عشان ما أعيدوش؟»"
        },
        {
            "step": 5,
            "icon": "🛡️",
            "title_ar": "اختبر الحالات الغريبة (Edge Cases)",
            "desc_ar": "قبل أن تقول «انتهيت»، اختبر الكود بعينك على: قائمة فارغة []، عنصر واحد فقط [5]، أرقام سالبة، أو عناصر مكررة."
        }
    ],
    "code_xray": [
        {"part": "1. توقيع الدالة def solve(nums, target):", "meaning": "هنا تعرف ما هي الـ Parameters التي تمررها للدالة — مثل مكونات الطبخة الداخلة للخلاط."},
        {"part": "2. متغيرات الحالة (State): seen = {} أو left, right = 0, len(a)-1", "meaning": "هذه هي «الذاكرة المؤقتة» التي تتبع أين وصلنا أثناء تشغيل الخوارزمية."},
        {"part": "3. الحلقة (Loop): for / while", "meaning": "هذه هي «الحركة» — كيف تمشي عين البرنامج على البيانات خطوة بخطوة."},
        {"part": "4. القرار (if) والنتيجة (return):", "meaning": "متى يلتقط البرنامج الإجابة الصحيحة ويتوقف ليرجعها فوراً."}
    ],
    "patterns_map": [
        {"pattern": "HashMap / Set", "when": "عندما تحتاج معرفة «هل رأيت هذا العنصر من قبل؟» أو عدّ التكرارات بسرعة فورية O(1)."},
        {"pattern": "Two Pointers", "when": "عندما تكون القائمة مرتّبة أو تريد مقارنة البداية والنهاية (مثل Palindrome أو عكس قائمة)."},
        {"pattern": "Sliding Window", "when": "عندما يطلب «أطول/أقصر/أكبر جزء متجاور (Subarray/Substring)»."},
        {"pattern": "Stack (المكدّس)", "when": "عندما يكون «آخر شيء دخل يجب أن يخرج أولاً» (مثل الأقواس المتداخلة أو التراجع Undo)."},
        {"pattern": "Binary Search", "when": "عندما تكون القائمة «مرتّبة» وتبحث عن رقم أو حد معين — تقسم القائمة نصفين كل مرة!"},
        {"pattern": "Linked List / Trees / Graphs", "when": "عندما تكون البيانات متصلة ببعضها كسلسلة أو شجرة أو خريطة شبكة (Grid)."},
        {"pattern": "Dynamic Programming (DP)", "when": "عندما يطلب «عدد الطرق» أو «أقل/أكبر تكلفة» وتستطيع بناء الحل الكبير من حلول أصغر محفوظة."}
    ]
}

LEETCODE_30 = [
    {
        "num": 1, "lc_id": 217, "difficulty": "سهل", "pattern": "HashMap / Set",
        "title_en": "Contains Duplicate", "title_ar": "هل القائمة تحتوي على رقم مكرر؟",
        "example": "Input: nums = [1, 2, 3, 1]  →  Output: True",
        "analogy": "تخيّل أنك تقف على باب حفلة ومعك «كشف حضور» (Set). كل شخص يدخل تسأل الكشف: «هل اسمه مكتوب من قبل؟» لو نعم -> مكرر فوراً! لو لا -> اكتب اسمه.",
        "how_to_think": "أول شيء ننظر إليه: المدخل قائمة nums، والمخرج True أو False. الحل الساذج أن تقارن كل رقم بكل الأرقام الأخرى (بطيء!). لكن بالتفكير البرمجي نسأل: «كيف أتذكر ما رأيته في خطوة واحدة؟» الإجابة دائماً: Set! في بايثون يمكننا أيضاً مقارنة طول len(set(nums)) مع len(nums).",
        "steps_ar": ["أنشئ مجموعة فارغة seen = set()", "مرّ على كل رقم n في nums", "إذا كان n موجوداً في seen أرجع True فوراً", "وإلا أضف n إلى seen، وبعد الحلقة أرجع False"],
        "code": "def contains_duplicate(nums: list[int]) -> bool:\n    seen = set()\n    for n in nums:\n        if n in seen:\n            return True\n        seen.add(n)\n    return False\n\nprint(contains_duplicate([1, 2, 3, 1]))  # True",
        "complexity": "الوقت: O(n) (مرة واحدة على القائمة) | الذاكرة: O(n)"
    },
    {
        "num": 2, "lc_id": 242, "difficulty": "سهل", "pattern": "HashMap / Set",
        "title_en": "Valid Anagram", "title_ar": "هل الكلمتان مكونتان من نفس الحروف؟",
        "example": 'Input: s = "anagram", t = "nagaram"  →  Output: True',
        "analogy": "تخيّل لعبتين من مكعبات الحروف: لو عدد كل حرف في الكلمة الأولى يطابق تماماً عدد كل حرف في الثانية، فهما Anagram!",
        "how_to_think": "ننظر للمدخلين: نصين s و t. أول فحص ذكي (Edge Case): لو طولهما مختلف فمستحيل يكونا Anagram -> أرجع False فوراً! بعدها نعدّ حروف كل كلمة بـ Counter (قاموس عدّاد) ونقارنهما بـ ==.",
        "steps_ar": ["قارن الطولين أولاً", "احسب تكرار كل حرف في s وفي t باستخدام Counter", "أرجع نتيجة المقارنة Counter(s) == Counter(t)"],
        "code": 'from collections import Counter\n\ndef is_anagram(s: str, t: str) -> bool:\n    if len(s) != len(t):\n        return False\n    return Counter(s) == Counter(t)\n\nprint(is_anagram("listen", "silent"))  # True',
        "complexity": "الوقت: O(n) | الذاكرة: O(1) (بحد أقصى 26 حرفاً)"
    },
    {
        "num": 3, "lc_id": 1, "difficulty": "سهل", "pattern": "HashMap / Set",
        "title_en": "Two Sum", "title_ar": "أشهر مسألة في LeetCode: رقمان مجموعهما الهدف",
        "example": "Input: nums = [2, 7, 11, 15], target = 9  →  Output: [0, 1]",
        "analogy": "معك ورقة عليها الرقم 9 (الهدف)، وتمسك ورقة فيها 2. بدلاً من سؤال كل الناس في القاعة، اسأل دفتر الملاحظات (القاموس): «هل مرّ علينا شخص معه الرقم 7 (لأن 9 - 2 = 7)؟»",
        "how_to_think": "المطلوب مواقع (Indices) رقمين مجموعهما target. بدلاً من حلقتين متداخلتين O(n²)، لكل رقم n نحسب «المكمل الناقص» need = target - n. لو need موجود في القاموس seen، وجدنا الحل فوراً! وإلا نحفظ seen[n] = index.",
        "steps_ar": ["أنشئ قاموساً seen = {} يحفظ {الرقم: موقعه}", "مرّ بـ enumerate(nums) لتحصل على i و n معاً", "احسب need = target - n", "لو need في seen أرجع [seen[need], i]، وإلا احفظ seen[n] = i"],
        "code": "def two_sum(nums: list[int], target: int) -> list[int]:\n    seen = {}\n    for i, n in enumerate(nums):\n        need = target - n\n        if need in seen:\n            return [seen[need], i]\n        seen[n] = i\n    return []\n\nprint(two_sum([2, 7, 11, 15], 9))  # [0, 1]",
        "complexity": "الوقت: O(n) | الذاكرة: O(n)"
    },
    {
        "num": 4, "lc_id": 125, "difficulty": "سهل", "pattern": "Two Pointers",
        "title_en": "Valid Palindrome", "title_ar": "التحقق من الجملة المتناظرة",
        "example": 'Input: "A man, a plan, a canal: Panama"  →  Output: True',
        "analogy": "ضع إصبعك الأيسر على أول حرف وإصبعك الأيمن على آخر حرف، واقترب بهما للداخل خطوة بخطوة: لو تطابق كل حرفين حتى يتقابلا، فالجملة متناظرة!",
        "how_to_think": "هنا نحتاج تجاهل المسافات وعلامات الترقيم وحالة الأحرف. ننظف النص أولاً (أو نتخطى غير الحروف بـ isalnum()) ثم نستخدم مؤشرين left = 0 و right = len - 1 يتحركان نحو المنتصف.",
        "steps_ar": ["استخرج الحروف والأرقام فقط بحروف صغيرة", "ضع left = 0 و right = len(clean) - 1", "طالما left < right: لو الحرفان مختلفان أرجع False", "قرّب المؤشرين: left += 1 و right -= 1"],
        "code": 'def is_palindrome(s: str) -> bool:\n    clean = [c.lower() for c in s if c.isalnum()]\n    l, r = 0, len(clean) - 1\n    while l < r:\n        if clean[l] != clean[r]:\n            return False\n        l += 1\n        r -= 1\n    return True\n\nprint(is_palindrome("A man, a plan, a canal: Panama"))  # True',
        "complexity": "الوقت: O(n) | الذاكرة: O(n)"
    },
    {
        "num": 5, "lc_id": 121, "difficulty": "سهل", "pattern": "Sliding Window",
        "title_en": "Best Time to Buy and Sell Stock", "title_ar": "أفضل يوم لشراء سهم وبيعه بأعلى ربح",
        "example": "Input: prices = [7, 1, 5, 3, 6, 4]  →  Output: 5 (اشترِ بـ 1 وبِع بـ 6)",
        "analogy": "أنت تمشي عبر الأيام: في كل يوم تسأل نفسك سؤالين فقط: 1) هل اليوم أرخص سعر رأيته حتى الآن؟ (سجّله كأفضل يوم شراء). 2) لو بعت اليوم، كم سأربح؟ (احتفظ بأكبر ربح!).",
        "how_to_think": "قاعدة زمنية مهمة: لا يمكنك البيع قبل الشراء! لذلك نمشي من اليسار لليمين ونحتفظ بمتغيرين فقط (State): أقل سعر شراء رأيناه min_price، وأكبر ربح حققناه max_profit.",
        "steps_ar": ["ابدأ بـ min_price = float('inf') و max_profit = 0", "مرّ على كل سعر p في prices", "حدّث min_price = min(min_price, p)", "حدّث max_profit = max(max_profit, p - min_price)"],
        "code": "def max_profit(prices: list[int]) -> int:\n    min_price = float('inf')\n    best = 0\n    for p in prices:\n        min_price = min(min_price, p)\n        best = max(best, p - min_price)\n    return best\n\nprint(max_profit([7, 1, 5, 3, 6, 4]))  # 5",
        "complexity": "الوقت: O(n) | الذاكرة: O(1) (متغيران فقط!)"
    },
    {
        "num": 6, "lc_id": 20, "difficulty": "سهل", "pattern": "Stack (المكدّس)",
        "title_en": "Valid Parentheses", "title_ar": "التحقق من توازن الأقواس () [] {}",
        "example": 'Input: s = "({[]})"  →  Output: True',
        "analogy": "تخيّل كومة أطباق (Stack): كل قوس مفتوح نضعه فوق الكومة. وعندما يأتي قوس مغلق، يجب أن يطابق «أعلى طبق» في الكومة ونزيله! في النهاية يجب أن تكون الكومة فارغة.",
        "how_to_think": "كلما رأيت «أقواس متداخلة» أو «تراجع»، فكّر فوراً في Stack (في بايثون هي list عادية بـ append و pop). نضع قاموساً يربط كل قوس مغلق بقوسه المفتوح.",
        "steps_ar": ["جهز قاموس المطابقة pairs = {')':'(', ']':'[', '}':'{'}", "أنشئ stack = []", "لو الحرف قوس مفتوح -> stack.append()", "لو مغلق -> تأكد أن stack ليس فارغاً وأن آخر عنصر يطابقه ثم pop()"],
        "code": 'def is_valid(s: str) -> bool:\n    pairs = {")": "(", "]": "[", "}": "{"}\n    stack = []\n    for ch in s:\n        if ch in pairs:\n            if not stack or stack.pop() != pairs[ch]:\n                return False\n        else:\n            stack.append(ch)\n    return len(stack) == 0\n\nprint(is_valid("({[]})"))  # True',
        "complexity": "الوقت: O(n) | الذاكرة: O(n)"
    },
    {
        "num": 7, "lc_id": 704, "difficulty": "سهل", "pattern": "Binary Search",
        "title_en": "Binary Search", "title_ar": "البحث الثنائي في قائمة مرتّبة",
        "example": "Input: nums = [-1, 0, 3, 5, 9, 12], target = 9  →  Output: 4",
        "analogy": "عندما تبحث عن صفحة 340 في كتاب من 500 صفحة، لا تقلب صفحة صفحة! بل تفتح المنتصف (250)، فتقول: 340 أكبر -> ترمي النصف الأيسر كله وتبحث في النصف الأيمن فقط!",
        "how_to_think": "بمجرد أن تقرأ في المسألة كلمة «Sorted Array (مرتّبة)»، عقلك يضيء فوراً: Binary Search! في كل خطوة نرمي نصف القائمة، فتبحث في مليون عنصر في 20 خطوة فقط!",
        "steps_ar": ["ضع l = 0 و r = len(nums) - 1", "طالما l <= r احسب المنتصف mid = (l + r) // 2", "لو nums[mid] == target أرجع mid", "لو أصغر حرّك l = mid + 1، ولو أكبر حرّك r = mid - 1"],
        "code": "def search(nums: list[int], target: int) -> int:\n    l, r = 0, len(nums) - 1\n    while l <= r:\n        mid = (l + r) // 2\n        if nums[mid] == target:\n            return mid\n        elif nums[mid] < target:\n            l = mid + 1\n        else:\n            r = mid - 1\n    return -1\n\nprint(search([-1, 0, 3, 5, 9, 12], 9))  # 4",
        "complexity": "الوقت: O(log n) سريع جداً! | الذاكرة: O(1)"
    },
    {
        "num": 8, "lc_id": 283, "difficulty": "سهل", "pattern": "Two Pointers",
        "title_en": "Move Zeroes", "title_ar": "نقل كل الأصفار لنهاية القائمة بدون قائمة جديدة",
        "example": "Input: [0, 1, 0, 3, 12]  →  Output: [1, 3, 12, 0, 0]",
        "analogy": "مؤشر بطيء (insert_pos) يحفظ المكان الفارغ التالي للأرقام الحقيقية، ومؤشر سريع (i) يمشي ويجلب كل رقم غير صفري ويبدّله في مكانه!",
        "how_to_think": "المطلوب تعديل القائمة في مكانها (In-place). نستخدم مؤشرين في نفس الاتجاه: كلما وجدنا رقماً ≠ 0 نبدّله مع موضع insert_pos ثم نزيد insert_pos بواحد.",
        "steps_ar": ["ابدأ بـ pos = 0", "مرّ بـ i من 0 لنهاية القائمة", "لو nums[i] != 0 بدّل nums[pos], nums[i] = nums[i], nums[pos] ثم pos += 1"],
        "code": "def move_zeroes(nums: list[int]) -> list[int]:\n    pos = 0\n    for i in range(len(nums)):\n        if nums[i] != 0:\n            nums[pos], nums[i] = nums[i], nums[pos]\n            pos += 1\n    return nums\n\nprint(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 9, "lc_id": 136, "difficulty": "سهل", "pattern": "Bit / Math Trick",
        "title_en": "Single Number", "title_ar": "الرقم الوحيد غير المكرر",
        "example": "Input: [4, 1, 2, 1, 2]  →  Output: 4",
        "analogy": "عامل XOR (^) مثل «الزوجين المتطابقين»: أي رقم XOR نفسه يعطي 0 (يلغيان بعضهما!)، وأي رقم XOR صفر يبقى كما هو. فيتبقى في النهاية الرقم الوحيد الذي بلا توأم!",
        "how_to_think": "يمكن حلها بـ Counter، لكن الحل العبقري بدون ذاكرة إضافية O(1) هو تطبيق ^ على كل العناصر!",
        "steps_ar": ["ابدأ بـ res = 0", "مرّ على كل n في nums وطبّق res ^= n", "أرجع res"],
        "code": "def single_number(nums: list[int]) -> int:\n    res = 0\n    for n in nums:\n        res ^= n\n    return res\n\nprint(single_number([4, 1, 2, 1, 2]))  # 4",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 10, "lc_id": 268, "difficulty": "سهل", "pattern": "Bit / Math Trick",
        "title_en": "Missing Number", "title_ar": "إيجاد الرقم المفقود من 0 إلى n",
        "example": "Input: [3, 0, 1]  →  Output: 2",
        "analogy": "لو معك 4 بطاقات مرقمة 0,1,2,3 فمجموعها المفروض 6. لو حسبت مجموع البطاقات الموجودة فوجدته 4، إذن البطاقة المفقودة هي 6 - 4 = 2!",
        "how_to_think": "بدلاً من الفرز أو البحث، نستخدم قانون مجموع الأرقام من 0 إلى n وهو n*(n+1)//2 ثم نطرح منه sum(nums)!",
        "steps_ar": ["احسب n = len(nums)", "احسب المجموع المتوقع n * (n + 1) // 2", "اطرح sum(nums) فتحصل على الرقم المفقود فوراً"],
        "code": "def missing_number(nums: list[int]) -> int:\n    n = len(nums)\n    return (n * (n + 1) // 2) - sum(nums)\n\nprint(missing_number([3, 0, 1]))  # 2",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 11, "lc_id": 70, "difficulty": "سهل", "pattern": "Dynamic Programming (DP)",
        "title_en": "Climbing Stairs", "title_ar": "كم طريقة لصعود سلّم من n درجات؟",
        "example": "Input: n = 5 (خطوة أو خطوتين في المرة)  →  Output: 8 طرق",
        "analogy": "لكي تصل للدرجة رقم 5، إما أنك جئت من الدرجة 4 (بخطوة) أو من الدرجة 3 (بخطوتين)! إذن عدد طرق الدرجة 5 = طرق(4) + طرق(3) — هذه بالضبط متتالية فيبوناتشي!",
        "how_to_think": "أول مسألة تعلمك الـ Dynamic Programming ببساطة: بدلاً من حساب نفس الدرجة 100 مرة، احتفظ بآخر درجتين فقط (a, b) وتقدّم للأمام!",
        "steps_ar": ["لو n <= 2 أرجع n", "ابدأ بـ a, b = 1, 2", "كرر من 3 إلى n: a, b = b, a + b", "أرجع b"],
        "code": "def climb_stairs(n: int) -> int:\n    if n <= 2:\n        return n\n    a, b = 1, 2\n    for _ in range(3, n + 1):\n        a, b = b, a + b\n    return b\n\nprint(climb_stairs(5))  # 8",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 12, "lc_id": 169, "difficulty": "سهل", "pattern": "HashMap / Set",
        "title_en": "Majority Element", "title_ar": "العنصر الذي يظهر أكثر من نصف القائمة",
        "example": "Input: [2, 2, 1, 1, 1, 2, 2]  →  Output: 2",
        "analogy": "انتخابات! كلما ظهر المرشح الحالي نزيد نقاطه +1، وكلما ظهر منافس نطرح -1. وإذا وصلت نقاطه 0 نبدّل المرشح. لأن صاحب الأغلبية أكثر من النصف، سيبقى هو الفائز في النهاية حتماً!",
        "how_to_think": "تُسمى خوارزمية Boyer-Moore Voting — فكرة عبقرية بمتغيرين فقط (candidate, count) بدون أي قاموس!",
        "steps_ar": ["ابدأ بـ count = 0 و cand = None", "لكل رقم n: لو count == 0 اجعل cand = n", "زِد count بـ 1 لو n == cand وإلا اطرح 1"],
        "code": "def majority_element(nums: list[int]) -> int:\n    cand, count = None, 0\n    for n in nums:\n        if count == 0:\n            cand = n\n        count += 1 if n == cand else -1\n    return cand\n\nprint(majority_element([2, 2, 1, 1, 1, 2, 2]))  # 2",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 13, "lc_id": 49, "difficulty": "متوسط", "pattern": "HashMap / Set",
        "title_en": "Group Anagrams", "title_ar": "تجميع الكلمات المتشابهة الحروف معاً",
        "example": 'Input: ["eat","tea","tan","ate","nat","bat"] → [["eat","tea","ate"],["tan","nat"],["bat"]]',
        "analogy": "كل الكلمات التي لها نفس الحروف إذا رتّبت حروفها أبجدياً ستعطي نفس «البصمة» (eat و tea و ate كلها تصبح 'aet')! نضع كل كلمة في درج بصمتها داخل قاموس.",
        "how_to_think": "السؤال البرمجي الذكي هنا: «ما المفتاح (Key) المشترك الذي يجمع الكلمات المتشابهة؟» الإجابة: الكلمة بعد فرز حروفها ''.join(sorted(word))!",
        "steps_ar": ["أنشئ defaultdict(list)", "لكل كلمة، اصنع المفتاح key = ''.join(sorted(w))", "أضف الكلمة في groups[key]", "أرجع list(groups.values())"],
        "code": 'from collections import defaultdict\n\ndef group_anagrams(strs: list[str]) -> list[list[str]]:\n    groups = defaultdict(list)\n    for w in strs:\n        key = "".join(sorted(w))\n        groups[key].append(w)\n    return list(groups.values())\n\nprint(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))',
        "complexity": "الوقت: O(n * k log k) | الذاكرة: O(n * k)"
    },
    {
        "num": 14, "lc_id": 347, "difficulty": "متوسط", "pattern": "HashMap / Set",
        "title_en": "Top K Frequent Elements", "title_ar": "أكثر K عناصر تكراراً في القائمة",
        "example": "Input: nums = [1,1,1,2,2,3], k = 2  →  Output: [1, 2]",
        "analogy": "عدّ الأصوات أولاً (Counter)، ثم خذ أعلى K مرشحين فائزين!",
        "how_to_think": "المسألة تطلب «الأكثر تكراراً» = فوراً Counter! ودالة most_common(k) في بايثون تعطيك أعلى k عناصر جاهزة.",
        "steps_ar": ["احسب التكرارات بـ Counter(nums)", "استخرج أعلى k عنصر بـ most_common(k)", "أرجع الأرقام فقط بـ List Comprehension"],
        "code": "from collections import Counter\n\ndef top_k_frequent(nums: list[int], k: int) -> list[int]:\n    return [num for num, _ in Counter(nums).most_common(k)]\n\nprint(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]",
        "complexity": "الوقت: O(n log k) | الذاكرة: O(n)"
    },
    {
        "num": 15, "lc_id": 238, "difficulty": "متوسط", "pattern": "Prefix / Suffix",
        "title_en": "Product of Array Except Self", "title_ar": "حاصل ضرب كل العناصر ما عدا العنصر نفسه (بدون قسمة)",
        "example": "Input: [1, 2, 3, 4]  →  Output: [24, 12, 8, 6]",
        "analogy": "لكل عنصر، ناتجه = (حاصل ضرب كل من على يساره) × (حاصل ضرب كل من على يمينه)! نمر مرة من اليسار لليمين ثم مرة من اليمين لليسار.",
        "how_to_think": "لماذا ممنوع القسمة؟ لأن القائمة قد تحتوي على 0! فكرة Prefix × Suffix هي من أقوى أفكار المصفوفات في LeetCode.",
        "steps_ar": ["أنشئ res = [1] * len(nums)", "مرّ من اليسار واحفظ حاصل الضرب السابق في res[i]", "مرّ من اليمين واضرب res[i] في حاصل الضرب اللاحق"],
        "code": "def product_except_self(nums: list[int]) -> list[int]:\n    n = len(nums)\n    res = [1] * n\n    prefix = 1\n    for i in range(n):\n        res[i] = prefix\n        prefix *= nums[i]\n    suffix = 1\n    for i in range(n - 1, -1, -1):\n        res[i] *= suffix\n        suffix *= nums[i]\n    return res\n\nprint(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]",
        "complexity": "الوقت: O(n) | الذاكرة: O(1) إضافية"
    },
    {
        "num": 16, "lc_id": 53, "difficulty": "متوسط", "pattern": "Sliding Window",
        "title_en": "Maximum Subarray (Kadane's Algorithm)", "title_ar": "أكبر مجموع لجزء متجاور من القائمة",
        "example": "Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]  →  Output: 6 ([4, -1, 2, 1])",
        "analogy": "أنت تجمع أرباحاً يومية: إذا أصبح رصيدك المتراكم بالسالب، «ارمِ الماضي وابدأ من جديد» من اليوم الحالي!",
        "how_to_think": "خوارزمية كادين (Kadane) الشهيرة: عند كل رقم n، اسأل: هل أضيفه للمجموع السابق (cur + n) أم أبدأ منه كبداية جديدة (n)؟ نختار الأكبر!",
        "steps_ar": ["ابدأ بـ cur = best = nums[0]", "مرّ على باقي الأرقام nums[1:]", "cur = max(n, cur + n) ثم best = max(best, cur)"],
        "code": "def max_subarray(nums: list[int]) -> int:\n    cur = best = nums[0]\n    for n in nums[1:]:\n        cur = max(n, cur + n)\n        best = max(best, cur)\n    return best\n\nprint(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 17, "lc_id": 3, "difficulty": "متوسط", "pattern": "Sliding Window",
        "title_en": "Longest Substring Without Repeating Characters", "title_ar": "أطول نص فرعي بدون تكرار أي حرف",
        "example": 'Input: "abcabcbb"  →  Output: 3 ("abc")',
        "analogy": "تخيّل نافذة مطاطية تتسع من اليمين كلما دخل حرف جديد، وإذا دخل حرف مكرر تتقلص من اليسار حتى يخرج الحرف المكرر!",
        "how_to_think": "كلما رأيت «أطول جزء متجاور بشرط معين» = Sliding Window! نستخدم set لحروف النافذة ومؤشراً left لبداية النافذة.",
        "steps_ar": ["أنشئ window = set() و left = 0 و best = 0", "مرّ بـ right على كل حرف", "طالما الحرف موجود في window: احذف s[left] وزِد left += 1", "أضف الحرف وحدّث best = max(best, right - left + 1)"],
        "code": 'def length_of_longest_substring(s: str) -> int:\n    window = set()\n    l = best = 0\n    for r, ch in enumerate(s):\n        while ch in window:\n            window.remove(s[l])\n            l += 1\n        window.add(ch)\n        best = max(best, r - l + 1)\n    return best\n\nprint(length_of_longest_substring("abcabcbb"))  # 3',
        "complexity": "الوقت: O(n) | الذاكرة: O(min(n, 26))"
    },
    {
        "num": 18, "lc_id": 167, "difficulty": "متوسط", "pattern": "Two Pointers",
        "title_en": "Two Sum II (Input Array Is Sorted)", "title_ar": "رقمان مجموعهما الهدف في قائمة مرتّبة",
        "example": "Input: [2, 7, 11, 15], target = 9  →  Output: [1, 2]",
        "analogy": "لأن القائمة مرتّبة، نقف عند أصغر رقم (يسار) وأكبر رقم (يمين). لو المجموع أكبر من الهدف نحرّك اليمين لليسار لنصغّره، ولو أصغر نحرّك اليسار لليمين لنكبّره!",
        "how_to_think": "الفرق عن Two Sum الأولى أن القائمة مرتّبة هنا — إذن Two Pointers تحلها بذاكرة O(1) بدون قاموس!",
        "steps_ar": ["l, r = 0, len(nums) - 1", "احسب s = nums[l] + nums[r]", "لو s == target أرجع [l+1, r+1]، لو s < target زِد l، وإلا أنقص r"],
        "code": "def two_sum_sorted(nums: list[int], target: int) -> list[int]:\n    l, r = 0, len(nums) - 1\n    while l < r:\n        s = nums[l] + nums[r]\n        if s == target:\n            return [l + 1, r + 1]\n        elif s < target:\n            l += 1\n        else:\n            r -= 1\n    return []\n\nprint(two_sum_sorted([2, 7, 11, 15], 9))  # [1, 2]",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 19, "lc_id": 15, "difficulty": "متوسط", "pattern": "Two Pointers",
        "title_en": "3Sum", "title_ar": "إيجاد كل الثلاثيات التي مجموعها صفر",
        "example": "Input: [-1, 0, 1, 2, -1, -4]  →  Output: [[-1, -1, 2], [-1, 0, 1]]",
        "analogy": "رتّب القائمة، ثم ثبّت أول رقم، وحل الباقي كأنه مسألة Two Sum II بالمؤشرين!",
        "how_to_think": "هكذا يفكر المبرمج المحترف: يختزل مسألة صعبة (3Sum) إلى مسألة سهلة يعرفها بالفعل (Two Sum II) مع تخطي الأرقام المكررة!",
        "steps_ar": ["رتّب القائمة nums.sort()", "لكل رقم أول nums[i] (مع تخطي المكرر)", "شغّل Two Pointers على الجزء الباقي [i+1 .. end]"],
        "code": "def three_sum(nums: list[int]) -> list[list[int]]:\n    nums.sort()\n    res = []\n    for i, a in enumerate(nums):\n        if i > 0 and a == nums[i - 1]:\n            continue\n        l, r = i + 1, len(nums) - 1\n        while l < r:\n            s = a + nums[l] + nums[r]\n            if s < 0: l += 1\n            elif s > 0: r -= 1\n            else:\n                res.append([a, nums[l], nums[r]])\n                l += 1\n                while l < r and nums[l] == nums[l - 1]: l += 1\n    return res\n\nprint(three_sum([-1, 0, 1, 2, -1, -4]))",
        "complexity": "الوقت: O(n²) | الذاكرة: O(1)"
    },
    {
        "num": 20, "lc_id": 11, "difficulty": "متوسط", "pattern": "Two Pointers",
        "title_en": "Container With Most Water", "title_ar": "أكبر خزان ماء بين عمودين",
        "example": "Input: [1, 8, 6, 2, 5, 4, 8, 3, 7]  →  Output: 49",
        "analogy": "كمية الماء = العرض × ارتفاع العمود الأقصر. نبدأ بأكبر عرض (أول وآخر عمود)، ودائماً نحرّك العمود الأقصر للداخل أملاً في إيجاد عمود أطول!",
        "how_to_think": "تحريك العمود الأطول لن يفيد لأن الماء محكوم بالأقصر دائماً! هذه الفكرة البسيطة تختصر الحل من O(n²) إلى O(n).",
        "steps_ar": ["l, r = 0, len(h) - 1 و best = 0", "احسب المساحة (r - l) * min(h[l], h[r]) وحدّث best", "حرّك المؤشر صاحب الارتفاع الأقل"],
        "code": "def max_area(h: list[int]) -> int:\n    l, r, best = 0, len(h) - 1, 0\n    while l < r:\n        best = max(best, (r - l) * min(h[l], h[r]))\n        if h[l] < h[r]: l += 1\n        else: r -= 1\n    return best\n\nprint(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 21, "lc_id": 128, "difficulty": "متوسط", "pattern": "HashMap / Set",
        "title_en": "Longest Consecutive Sequence", "title_ar": "أطول سلسلة أرقام متتالية بدون فرز",
        "example": "Input: [100, 4, 200, 1, 3, 2]  →  Output: 4 (السلسلة 1, 2, 3, 4)",
        "analogy": "ضع الأرقام في Set. ابدأ العدّ فقط من الرقم الذي «لا يوجد قبله رقم» (أي n - 1 غير موجود) — مثل 1 و 100 و 200!",
        "how_to_think": "الفكرة الذكية: نتحقق if (n - 1) not in s لكي نبدأ العدّ مرة واحدة فقط من رأس كل سلسلة!",
        "steps_ar": ["حوّل القائمة إلى s = set(nums)", "لكل رقم n: لو (n - 1) غير موجود في s فهذه بداية سلسلة!", "عُدّ طالما n + length موجود في s وحدّث الأطول"],
        "code": "def longest_consecutive(nums: list[int]) -> int:\n    s = set(nums)\n    best = 0\n    for n in s:\n        if n - 1 not in s:\n            length = 1\n            while n + length in s:\n                length += 1\n            best = max(best, length)\n    return best\n\nprint(longest_consecutive([100, 4, 200, 1, 3, 2]))  # 4",
        "complexity": "الوقت: O(n) | الذاكرة: O(n)"
    },
    {
        "num": 22, "lc_id": 739, "difficulty": "متوسط", "pattern": "Stack (المكدّس)",
        "title_en": "Daily Temperatures", "title_ar": "كم يوماً ننتظر ليأتي يوم أدفأ؟",
        "example": "Input: [73, 74, 75, 71, 69, 72, 76, 73] → [1, 1, 4, 2, 1, 1, 0, 0]",
        "analogy": "نضع الأيام التي ما زالت تنتظر يوماً أدفأ في كومة (Monotonic Stack). بمجرد أن يأتي يوم حار، يُخرج كل الأيام الأبرد منه من الكومة ويحسب لكل واحد كم يوماً انتظر!",
        "how_to_think": "نمط Monotonic Stack: كلما سألك «ما أول عنصر أكبر مني على اليمين؟» فكّر فوراً في Stack يحفظ مواقع العناصر المنتظرة!",
        "steps_ar": ["res = [0] * len(temps) و stack = []", "لكل يوم (i, t): طالما stack غير فارغ و t > temps[stack[-1]]", "أخرج prev = stack.pop() واحفظ res[prev] = i - prev", "أضف i إلى stack"],
        "code": "def daily_temperatures(temps: list[int]) -> list[int]:\n    res = [0] * len(temps)\n    stack = []\n    for i, t in enumerate(temps):\n        while stack and t > temps[stack[-1]]:\n            prev = stack.pop()\n            res[prev] = i - prev\n        stack.append(i)\n    return res\n\nprint(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))",
        "complexity": "الوقت: O(n) | الذاكرة: O(n)"
    },
    {
        "num": 23, "lc_id": 56, "difficulty": "متوسط", "pattern": "Intervals",
        "title_en": "Merge Intervals", "title_ar": "دمج الفترات الزمنية المتداخلة",
        "example": "Input: [[1,3],[2,6],[8,10],[15,18]]  →  Output: [[1,6],[8,10],[15,18]]",
        "analogy": "تخيّل جدول اجتماعاتك: رتّب الاجتماعات حسب وقت البداية. إذا بدأ اجتماع قبل أن ينتهي السابق، ادمجهما معاً!",
        "how_to_think": "القاعدة الذهبية لأي مسألة فترات (Intervals): رتّبها أولاً حسب وقت البداية intervals.sort(key=lambda x: x[0])! بعدها يصبح الدمج مجرد مقارنة نهاية آخر فترة ببداية الفترة الجديدة.",
        "steps_ar": ["رتّب الفترات حسب البداية", "ابدأ بـ merged = [intervals[0]]", "لكل فترة [s, e]: لو s <= merged[-1][1] وسّع النهاية بـ max()، وإلا أضفها"],
        "code": "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:\n    intervals.sort(key=lambda x: x[0])\n    merged = [intervals[0]]\n    for s, e in intervals[1:]:\n        if s <= merged[-1][1]:\n            merged[-1][1] = max(merged[-1][1], e)\n        else:\n            merged.append([s, e])\n    return merged\n\nprint(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))",
        "complexity": "الوقت: O(n log n) | الذاكرة: O(n)"
    },
    {
        "num": 24, "lc_id": 33, "difficulty": "متوسط", "pattern": "Binary Search",
        "title_en": "Search in Rotated Sorted Array", "title_ar": "البحث في قائمة مرتّبة لكنها مُدارة",
        "example": "Input: [4, 5, 6, 7, 0, 1, 2], target = 0  →  Output: 4",
        "analogy": "عندما تقسم القائمة من المنتصف، ستجد دائماً أن «أحد النصفين مرتّب تماماً»! افحص هل الهدف داخل النصف المرتّب أم في النصف الآخر.",
        "how_to_think": "نفس Binary Search العادي، مع خطوة واحدة إضافية: نعرف أي نصف مرتّب (بمقارنة nums[l] <= nums[mid]) ثم نقرر يمين أم يسار.",
        "steps_ar": ["احسب mid", "لو nums[l] <= nums[mid] فالنصف الأيسر مرتّب: افحص هل target بينهما", "وإلا فالنصف الأيمن مرتّب: افحص هل target بينهما"],
        "code": "def search_rotated(nums: list[int], target: int) -> int:\n    l, r = 0, len(nums) - 1\n    while l <= r:\n        m = (l + r) // 2\n        if nums[m] == target: return m\n        if nums[l] <= nums[m]:\n            if nums[l] <= target < nums[m]: r = m - 1\n            else: l = m + 1\n        else:\n            if nums[m] < target <= nums[r]: l = m + 1\n            else: r = m - 1\n    return -1\n\nprint(search_rotated([4, 5, 6, 7, 0, 1, 2], 0))  # 4",
        "complexity": "الوقت: O(log n) | الذاكرة: O(1)"
    },
    {
        "num": 25, "lc_id": 206, "difficulty": "سهل", "pattern": "Linked List / Trees / Graphs",
        "title_en": "Reverse Linked List", "title_ar": "عكس قائمة متصلة (Linked List)",
        "example": "Input: 1 -> 2 -> 3 -> None  →  Output: 3 -> 2 -> 1 -> None",
        "analogy": "تخيّل قطاراً من عربات كل عربة تمسك يد التي أمامها. لعكس القطار: احفظ العربة التالية أولاً، ثم اجعل العربة الحالية تمسك يد التي خلفها (prev)، وتقدّم خطوة!",
        "how_to_think": "السر في Linked List هو 3 متغيرات فقط: prev (السابق)، curr (الحالي)، nxt (التالي قبل أن نقطع الرابط).",
        "steps_ar": ["prev = None, curr = head", "طالما curr موجود: احفظ nxt = curr.next", "اعكس السهم: curr.next = prev", "تقدّم: prev = curr ثم curr = nxt"],
        "code": "class Node:\n    def __init__(self, val, nxt=None):\n        self.val, self.next = val, nxt\n\ndef reverse_list(head):\n    prev, curr = None, head\n    while curr:\n        nxt = curr.next\n        curr.next = prev\n        prev, curr = curr, nxt\n    return prev\n\nh = reverse_list(Node(1, Node(2, Node(3))))\nprint(h.val, h.next.val, h.next.next.val)  # 3 2 1",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 26, "lc_id": 104, "difficulty": "سهل", "pattern": "Linked List / Trees / Graphs",
        "title_en": "Maximum Depth of Binary Tree", "title_ar": "حساب أقصى عمق لشجرة ثنائية",
        "example": "Input: شجرة من 3 مستويات  →  Output: 3",
        "analogy": "عمق أي شجرة = 1 (الجذر الحالي) + أكبر عمق بين فرعها الأيسر وفرعها الأيمن! وإذا لم توجد شجرة فالعمق 0.",
        "how_to_think": "الشجر (Trees) هو أجمل مكان للـ Recursion! سطران فقط يحلان المسألة بأناقة مذهلة.",
        "steps_ar": ["شرط التوقف: لو root is None أرجع 0", "أرجع 1 + max(max_depth(root.left), max_depth(root.right))"],
        "code": "class TreeNode:\n    def __init__(self, val, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n\ndef max_depth(root) -> int:\n    if not root:\n        return 0\n    return 1 + max(max_depth(root.left), max_depth(root.right))\n\ntree = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))\nprint(max_depth(tree))  # 3",
        "complexity": "الوقت: O(n) | الذاكرة: O(h)"
    },
    {
        "num": 27, "lc_id": 200, "difficulty": "متوسط", "pattern": "Linked List / Trees / Graphs",
        "title_en": "Number of Islands (DFS Grid)", "title_ar": "عدّ الجزر في خريطة شبكة (1 يابسة، 0 ماء)",
        "example": 'Input: [["1","1","0"],["1","0","0"],["0","0","1"]]  →  Output: 2',
        "analogy": "امشِ على الخريطة: كلما وجدت يابسة ('1')، زِد عدّاد الجزر +1، ثم «أغرق» هذه الجزيرة كلها (حوّل كل جيرانها المتصلين إلى '0') حتى لا تعدّها مرتين!",
        "how_to_think": "مسألة الشبكات (Grid) = بحث في العمق DFS في 4 اتجاهات (أعلى، أسفل، يمين، يسار).",
        "steps_ar": ["مرّ على كل خلية (r, c)", "لو grid[r][c] == '1': زِد islands += 1 واستدعِ dfs(r, c)", "دالة dfs تحوّل الخلية لـ '0' وتنادي نفسها على الجيران الأربعة"],
        "code": 'def num_islands(grid: list[list[str]]) -> int:\n    rows, cols, count = len(grid), len(grid[0]), 0\n    def dfs(r, c):\n        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":\n            return\n        grid[r][c] = "0"\n        for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:\n            dfs(r + dr, c + dc)\n    for r in range(rows):\n        for c in range(cols):\n            if grid[r][c] == "1":\n                count += 1\n                dfs(r, c)\n    return count\n\nprint(num_islands([["1","1","0"],["1","0","0"],["0","0","1"]]))  # 2',
        "complexity": "الوقت: O(rows × cols) | الذاكرة: O(rows × cols)"
    },
    {
        "num": 28, "lc_id": 198, "difficulty": "متوسط", "pattern": "Dynamic Programming (DP)",
        "title_en": "House Robber", "title_ar": "أقصى مبلغ بدون اختيار بيتين متجاورين",
        "example": "Input: [2, 7, 9, 3, 1]  →  Output: 12 (2 + 9 + 1)",
        "analogy": "أمام كل بيت لديك خياران فقط: إما تأخذ هذا البيت + أفضل مجموع حتى قبل السابق (rob1 + n)، أو تتخطاه وتحتفظ بأفضل مجموع حتى السابق (rob2)!",
        "how_to_think": "هذا هو جوهر البرمجة الديناميكية (DP): تلخيص كل التاريخ السابق في قرار بسيط بين خيارين max(rob1 + n, rob2).",
        "steps_ar": ["ابدأ بـ rob1, rob2 = 0, 0", "لكل رقم n: temp = max(rob1 + n, rob2)", "حدّث rob1 = rob2 و rob2 = temp"],
        "code": "def rob(nums: list[int]) -> int:\n    rob1 = rob2 = 0\n    for n in nums:\n        rob1, rob2 = rob2, max(rob1 + n, rob2)\n    return rob2\n\nprint(rob([2, 7, 9, 3, 1]))  # 12",
        "complexity": "الوقت: O(n) | الذاكرة: O(1)"
    },
    {
        "num": 29, "lc_id": 322, "difficulty": "متوسط", "pattern": "Dynamic Programming (DP)",
        "title_en": "Coin Change", "title_ar": "أقل عدد عملات لتكوين مبلغ معين",
        "example": "Input: coins = [1, 2, 5], amount = 11  →  Output: 3 (5 + 5 + 1)",
        "analogy": "نبني جدولاً صغيراً يحسب أقل عدد عملات للمبلغ 0، ثم 1، ثم 2... حتى نصل لـ 11! لكل مبلغ a نجرب كل عملة c: الحل هو 1 + dp[a - c].",
        "how_to_think": "مثال كلاسيكي للـ Bottom-Up DP: حلّ المسألة للأرقام الصغيرة 1..amount واحفظ الإجابة في قائمة dp لتبني عليها الكبير.",
        "steps_ar": ["أنشئ dp = [amount + 1] * (amount + 1) واجعل dp[0] = 0", "لكل مبلغ a من 1 إلى amount: جرب كل عملة c <= a", "حدّث dp[a] = min(dp[a], 1 + dp[a - c])"],
        "code": "def coin_change(coins: list[int], amount: int) -> int:\n    dp = [amount + 1] * (amount + 1)\n    dp[0] = 0\n    for a in range(1, amount + 1):\n        for c in coins:\n            if a - c >= 0:\n                dp[a] = min(dp[a], 1 + dp[a - c])\n    return dp[amount] if dp[amount] <= amount else -1\n\nprint(coin_change([1, 2, 5], 11))  # 3",
        "complexity": "الوقت: O(amount × coins) | الذاكرة: O(amount)"
    },
    {
        "num": 30, "lc_id": 42, "difficulty": "متقدم", "pattern": "Two Pointers",
        "title_en": "Trapping Rain Water (Hard Boss!)", "title_ar": "تحدي المحترفين: حساب كمية مياه الأمطار المحبوسة",
        "example": "Input: [0,1,0,2,1,0,1,3,2,1,2,1]  →  Output: 6 وحدات ماء",
        "analogy": "الماء فوق أي عمود يتحدد بـ «أقصر جدار» بين أعلى جدار على يساره وأعلى جدار على يمينه! نمشي بمؤشرين من الطرفين ونجمع الماء فوق الجانب الأقصر خطوة بخطوة.",
        "how_to_think": "رغم أنها مصنفة Hard على LeetCode، ستكتشف أنها مجرد تطوير مباشر لمسألة Container With Most Water التي تعلمتها في المسألة #20!",
        "steps_ar": ["l, r = 0, len(h) - 1 و left_max, right_max = h[l], h[r]", "طالما l < r: حرّك الجانب صاحب الـ max الأقل", "أضف (max_side - h[pos]) إلى total_water"],
        "code": "def trap(h: list[int]) -> int:\n    if not h: return 0\n    l, r = 0, len(h) - 1\n    l_max, r_max, water = h[l], h[r], 0\n    while l < r:\n        if l_max < r_max:\n            l += 1\n            l_max = max(l_max, h[l])\n            water += l_max - h[l]\n        else:\n            r -= 1\n            r_max = max(r_max, h[r])\n            water += r_max - h[r]\n    return water\n\nprint(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6",
        "complexity": "الوقت: O(n) | الذاكرة: O(1) — حل مستوى Google!"
    }
]

PATTERN_QUIZ = [
    {
        "kind": "mcq",
        "prompt_ar": "تريد معرفة هل الرقم الموجود أمامك «ظهر من قبل» في القائمة بأسرع وقت O(1). ما أول أداة تفكر فيها؟",
        "options": ["HashMap (dict) أو Set", "حلقتان for داخل بعض", "Binary Search", "Recursion"],
        "answer": "HashMap (dict) أو Set",
        "hint": "الـ Set والقاموس يبحثان في خطوة واحدة فورية."
    },
    {
        "kind": "mcq",
        "prompt_ar": "أعطتك المسألة «قائمة أرقام مرتّبة (Sorted)» وطلبت البحث عن رقم معين بأسرع طريقة. ما النمط الصحيح؟",
        "options": ["Binary Search (البحث الثنائي)", "Stack", "DFS Grid", "Counter"],
        "answer": "Binary Search (البحث الثنائي)",
        "hint": "قائمة مرتّبة + بحث = نقسمها نصفين كل مرة!"
    },
    {
        "kind": "mcq",
        "prompt_ar": "المسألة تطلب «التحقق من توازن الأقواس المتداخلة ()[]{}». ما الهيكل الأنسب؟",
        "options": ["Stack (المكدّس — آخر ما دخل يخرج أولاً)", "Set", "Binary Search", "Prefix Sum"],
        "answer": "Stack (المكدّس — آخر ما دخل يخرج أولاً)",
        "hint": "تذكّر كومة الأطباق."
    },
    {
        "kind": "mcq",
        "prompt_ar": "المسألة تطلب «أطول جزء متجاور (Substring/Subarray)» يحقق شرطاً معيناً. ما النمط الذهبي؟",
        "options": ["Sliding Window (النافذة المنزلقة)", "Linked List", "Tree Recursion", "Sorting"],
        "answer": "Sliding Window (النافذة المنزلقة)",
        "hint": "نافذة تتسع من اليمين وتتقلص من اليسار."
    },
    {
        "kind": "mcq",
        "prompt_ar": "المسألة تسأل: «بكم طريقة يمكنك صعود سلّم؟» أو «ما أقل عدد عملات لتكوين مبلغ؟». ما هذا النمط؟",
        "options": ["Dynamic Programming (البرمجة الديناميكية)", "Two Pointers", "Stack", "Intervals"],
        "answer": "Dynamic Programming (البرمجة الديناميكية)",
        "hint": "بناء الحل الكبير من حلول أصغر محفوظة."
    },
    {
        "kind": "mcq",
        "prompt_ar": "ما أول خطوة يجب أن يفعلها المبرمج قبل كتابة أي سطر كود في مسألة خوارزميات؟",
        "options": ["فهم المدخلات والمخرجات وحل مثال صغير بعقله كإنسان أولاً", "كتابة حلقة for فوراً", "البحث عن معادلات رياضية صعبة", "حفظ الكود عن ظهر قلب"],
        "answer": "فهم المدخلات والمخرجات وحل مثال صغير بعقله كإنسان أولاً",
        "hint": "Human First, Code Second!"
    }
]
