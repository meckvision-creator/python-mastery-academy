# -*- coding: utf-8 -*-
"""
40 Categorized Python & Algorithmic Thinking Patterns (Mental Blueprints)
so the learner's brain automatically recognizes which tool/pattern fits any problem
instead of memorizing solutions.
"""

PATTERN_CATEGORIES = [
    {"id": "tools", "title_ar": "1. اختيار الأداة وهيكل البيانات (8 أنماط)"},
    {"id": "loops", "title_ar": "2. أنماط الحلقات وتنظيف البيانات (7 أنماط)"},
    {"id": "arrays", "title_ar": "3. أنماط المصفوفات والنصوص (7 أنماط)"},
    {"id": "search_stack", "title_ar": "4. البحث والمكدّس والفترات (6 أنماط)"},
    {"id": "graphs_trees", "title_ar": "5. القوائم المتصلة والأشجار والشبكات (6 أنماط)"},
    {"id": "dp_design", "title_ar": "6. البرمجة الديناميكية وتصميم الكود (6 أنماط)"},
]

PATTERNS_40 = [
    # 1. Choosing the Right Data Structure / Tool (1-8)
    {
        "id": 1, "cat": "tools", "name_en": "Dynamic List Pattern", "name_ar": "متى أختار القائمة (List)؟",
        "tool_ar": "list [ ]",
        "trigger_ar": "الترتيب مهم + العناصر قد تتكرر + ستضيف أو تحذف أو تعدّل العناصر أثناء التشغيل.",
        "real_example_ar": "سلة تسوق، قائمة مهام يومية، أو خطوات مرتّبة.",
        "template_code": "items = []\nitems.append(new_item)\nlast = items.pop()"
    },
    {
        "id": 2, "cat": "tools", "name_en": "Immutable Tuple Pattern", "name_ar": "متى أختار الصف الثابت (Tuple)؟",
        "tool_ar": "tuple ( )",
        "trigger_ar": "بيانات ثابتة لن تتغير (إحداثيات، ألوان RGB، تاريخ) أو تريد استخدامها كمفتاح داخل قاموس/Set.",
        "real_example_ar": "موقع خريطة (lat, lng) أو إرجاع قيمتين من دالة.",
        "template_code": "point = (30.04, 31.23)\nlat, lng = point  # Unpacking"
    },
    {
        "id": 3, "cat": "tools", "name_en": "Instant Membership Set", "name_ar": "متى أختار المجموعة (Set)؟",
        "tool_ar": "set()",
        "trigger_ar": "تريد إزالة التكرار أو سؤال «هل هذا العنصر موجود؟» آلاف المرات بسرعة فورية O(1).",
        "real_example_ar": "التحقق هل اسم المستخدم محجوز أو هل زرت هذه الصفحة من قبل.",
        "template_code": "seen = set()\nif x in seen:\n    return True\nseen.add(x)"
    },
    {
        "id": 4, "cat": "tools", "name_en": "Key-Value Lookup Dict", "name_ar": "متى أختار القاموس (Dict / HashMap)؟",
        "tool_ar": "dict {k: v}",
        "trigger_ar": "تريد ربط كل عنصر بمعلومة عنه (الاسم → الرقم، الكلمة → عددها، الرقم → موقعه) والوصول فوراً.",
        "real_example_ar": "دليل هاتف، أسعار منتجات، أو حفظ موقع كل رقم في Two Sum.",
        "template_code": "lookup = {}\nval = lookup.get(key, default_val)\nlookup[key] = new_val"
    },
    {
        "id": 5, "cat": "tools", "name_en": "Frequency Counter Pattern", "name_ar": "نمط العدّاد السريع (Counter)",
        "tool_ar": "collections.Counter",
        "trigger_ar": "المسألة تسأل: «كم مرة تكرر كل حرف/كلمة؟» أو «هل الكلمتان Anagram؟» أو «ما الأكثر تكراراً؟».",
        "real_example_ar": "تحليل أكثر الكلمات تكراراً في مقال أو مقارنة حروف كلمتين.",
        "template_code": "from collections import Counter\ncounts = Counter(items)\ntop3 = counts.most_common(3)"
    },
    {
        "id": 6, "cat": "tools", "name_en": "Auto-Bucket defaultdict", "name_ar": "نمط التجميع التلقائي (defaultdict)",
        "tool_ar": "collections.defaultdict(list)",
        "trigger_ar": "تريد تجميع عناصر في مجموعات بدون كتابة if key not in d: d[key] = [] كل مرة.",
        "real_example_ar": "تجميع الموظفين حسب القسم أو الكلمات حسب البصمة (Group Anagrams).",
        "template_code": "from collections import defaultdict\ngroups = defaultdict(list)\nfor x in items:\n    groups[get_key(x)].append(x)"
    },
    {
        "id": 7, "cat": "tools", "name_en": "Fast Queue (FIFO deque)", "name_ar": "متى أختار الطابور السريع (deque)؟",
        "tool_ar": "collections.deque",
        "trigger_ar": "تحتاج «أول من دخل يخرج أولاً» (طابور انتظار) مع حذف سريع O(1) من البداية popleft().",
        "real_example_ar": "طابور طلبات مطعم أو البحث بالعرض BFS في الأشجار والخرائط.",
        "template_code": "from collections import deque\nq = deque([start])\nwhile q:\n    curr = q.popleft()"
    },
    {
        "id": 8, "cat": "tools", "name_en": "Priority Queue (Heap)", "name_ar": "متى أختار الكومة ذات الأولوية (Heap)؟",
        "tool_ar": "heapq",
        "trigger_ar": "تحتاج دائماً سحب «أصغر» أو «أكبر» عنصر بسرعة أثناء إضافة عناصر جديدة (Top K / جدولة مهام).",
        "real_example_ar": "غرفة طوارئ تعالج أخطر حالة أولاً، أو إيجاد أعلى 5 مبيعات.",
        "template_code": "import heapq\nheap = []\nheapq.heappush(heap, val)\nsmallest = heapq.heappop(heap)"
    },

    # 2. Loops & Data Cleaning Patterns (9-15)
    {
        "id": 9, "cat": "loops", "name_en": "Accumulator / Running State", "name_ar": "نمط الحصّالة المتراكمة (Accumulator)",
        "tool_ar": "total = 0 / best = -inf",
        "trigger_ar": "تريد حساب مجموع، عدّاد، أكبر قيمة، أو أصغر قيمة أثناء المرور على البيانات مرة واحدة.",
        "real_example_ar": "جمع فواتير الشهر أو إيجاد أعلى درجة طالب.",
        "template_code": "total = 0\nfor x in nums:\n    total += x"
    },
    {
        "id": 10, "cat": "loops", "name_en": "Filter & Transform", "name_ar": "نمط التصفية والتحويل (Comprehension)",
        "tool_ar": "[f(x) for x in data if cond]",
        "trigger_ar": "لديك قائمة وتريد استخراج عناصر بشرط معين وتعديل شكلها في قائمة جديدة نظيفة.",
        "real_example_ar": "أخذ أسعار المنتجات المتوفرة فقط وتحويلها من دولار لجنيه.",
        "template_code": "clean = [x.strip().lower() for x in raw if x.strip()]"
    },
    {
        "id": 11, "cat": "loops", "name_en": "Guard Clause (Early Return)", "name_ar": "نمط الحارس المبكر (Early Return)",
        "tool_ar": "if not data: return ...",
        "trigger_ar": "في بداية أي Function: تخلّص من الحالات الفارغة أو الخاطئة فوراً لتجنب تداخل الـ if!",
        "real_example_ar": "التحقق أن القائمة ليست فارغة وأن المستخدم مسجّل قبل تنفيذ الحساب.",
        "template_code": "def solve(nums):\n    if not nums:\n        return 0\n    # الكود الأساسي النظيف هنا"
    },
    {
        "id": 12, "cat": "loops", "name_en": "Index + Value (enumerate)", "name_ar": "نمط الموقع والقيمة معاً (enumerate)",
        "tool_ar": "enumerate(items)",
        "trigger_ar": "تحتاج رقم الخانة (index) وقيمة العنصر في نفس الوقت داخل الحلقة.",
        "real_example_ar": "إرجاع موقع الرقم في Two Sum أو ترقيم قائمة مهام.",
        "template_code": "for i, val in enumerate(nums):\n    print(i, val)"
    },
    {
        "id": 13, "cat": "loops", "name_en": "Parallel Iteration (zip)", "name_ar": "نمط المشي المتوازي على قائمتين (zip)",
        "tool_ar": "zip(list1, list2)",
        "trigger_ar": "لديك قائمتان مرتبطتان (مثل الأسماء والدرجات) وتريد المرور عليهما معاً خطوة بخطوة.",
        "real_example_ar": "ربط كل عميل بميزانيته أو مقارنة حرفين من نصين.",
        "template_code": "for name, score in zip(names, scores):\n    print(f'{name}: {score}')"
    },
    {
        "id": 14, "cat": "loops", "name_en": "Custom Key Sorting", "name_ar": "نمط الفرز الذكي بـ key=lambda",
        "tool_ar": "sorted(data, key=lambda x: ...)",
        "trigger_ar": "تريد ترتيب قواميس أو كائنات أو نصوص حسب خاصية محددة (السعر، الطول، التاريخ).",
        "real_example_ar": "ترتيب العقارات من الأرخص للأغلى أو الطلاب حسب الدرجة.",
        "template_code": "ranked = sorted(users, key=lambda u: u['score'], reverse=True)"
    },
    {
        "id": 15, "cat": "loops", "name_en": "Any / All Short-Circuit", "name_ar": "نمط الفحص الجماعي (any / all)",
        "tool_ar": "any(...) / all(...)",
        "trigger_ar": "تسأل: «هل يوجد عنصر واحد على الأقل يحقق الشرط؟» (any) أو «هل كل العناصر تحقق الشرط؟» (all).",
        "real_example_ar": "التحقق هل كلمة المرور تحتوي على رقم واحد على الأقل.",
        "template_code": "has_digit = any(ch.isdigit() for ch in password)\nall_pos = all(n > 0 for n in nums)"
    },

    # 3. Array & String Patterns (16-22)
    {
        "id": 16, "cat": "arrays", "name_en": "Complement Lookup (HashMap)", "name_ar": "نمط البحث عن المكمل (target - x)",
        "tool_ar": "seen = {}",
        "trigger_ar": "تبحث عن عنصرين مجموعهما أو فرقهما يساوي رقماً مستهدفاً (target).",
        "real_example_ar": "مسألة Two Sum الشهيرة.",
        "template_code": "seen = {}\nfor i, x in enumerate(nums):\n    if target - x in seen:\n        return [seen[target - x], i]\n    seen[x] = i"
    },
    {
        "id": 17, "cat": "arrays", "name_en": "Opposite-End Two Pointers", "name_ar": "نمط المؤشرين المتقابلين (يسار ↔ يمين)",
        "tool_ar": "l, r = 0, len(a) - 1",
        "trigger_ar": "القائمة مرتّبة أو تريد مقارنة البداية بالنهاية (Palindrome، Two Sum II، خزان الماء).",
        "real_example_ar": "عكس قائمة في مكانها أو إيجاد زوج أرقام في قائمة مرتّبة.",
        "template_code": "l, r = 0, len(a) - 1\nwhile l < r:\n    # قارن a[l] و a[r]\n    l += 1; r -= 1"
    },
    {
        "id": 18, "cat": "arrays", "name_en": "Fast & Slow Writer (In-Place)", "name_ar": "نمط المؤشر الكاتب والمؤشر القارئ",
        "tool_ar": "write = 0 + for read",
        "trigger_ar": "المسألة تطلب تعديل القائمة «في مكانها» (In-place) بدون إنشاء قائمة جديدة (نقل الأصفار، حذف مكرر).",
        "real_example_ar": "Move Zeroes أو Remove Duplicates from Sorted Array.",
        "template_code": "write = 0\nfor read in range(len(nums)):\n    if keep(nums[read]):\n        nums[write] = nums[read]\n        write += 1"
    },
    {
        "id": 19, "cat": "arrays", "name_en": "Fixed-Size Sliding Window", "name_ar": "النافذة المنزلقة ذات الحجم الثابت k",
        "tool_ar": "window_sum += a[i] - a[i-k]",
        "trigger_ar": "المطلوب أكبر/أصغر مجموع أو متوسط لكل k عناصر متجاورة.",
        "real_example_ar": "أعلى مبيعات في أي 7 أيام متتالية خلال السنة.",
        "template_code": "win = sum(nums[:k])\nbest = win\nfor i in range(k, len(nums)):\n    win += nums[i] - nums[i - k]\n    best = max(best, win)"
    },
    {
        "id": 20, "cat": "arrays", "name_en": "Variable Sliding Window", "name_ar": "النافذة المنزلقة المتغيرة (تتسع وتتقلص)",
        "tool_ar": "l = 0 + for r + while invalid",
        "trigger_ar": "المطلوب «أطول» أو «أقصر» جزء متجاور (Substring/Subarray) يحقق شرطاً معيناً.",
        "real_example_ar": "أطول نص بدون حروف مكررة (LeetCode #3).",
        "template_code": "l = 0\nfor r, val in enumerate(arr):\n    # أضف val للنافذة\n    while not valid():\n        # احذف arr[l] و l += 1\n        l += 1\n    best = max(best, r - l + 1)"
    },
    {
        "id": 21, "cat": "arrays", "name_en": "Prefix Sum / Prefix Product", "name_ar": "نمط المجموع أو الضرب التراكمي (Prefix)",
        "tool_ar": "prefix[r+1] - prefix[l]",
        "trigger_ar": "تريد حساب مجموع أي نطاق [l..r] بسرعة فورية O(1)، أو ضرب كل العناصر ما عدا العنصر الحالي.",
        "real_example_ar": "Product of Array Except Self (#238) أو استعلامات مجموع متكررة.",
        "template_code": "pref = [0]\nfor x in nums:\n    pref.append(pref[-1] + x)\nrange_sum = pref[r + 1] - pref[l]"
    },
    {
        "id": 22, "cat": "arrays", "name_en": "Kadane's Reset Pattern", "name_ar": "نمط تصفير الماضي السالب (Kadane)",
        "tool_ar": "cur = max(x, cur + x)",
        "trigger_ar": "أكبر مجموع لجزء متجاور يحتوي على أرقام موجبة وسالبة.",
        "real_example_ar": "Maximum Subarray (#53).",
        "template_code": "cur = best = nums[0]\nfor x in nums[1:]:\n    cur = max(x, cur + x)\n    best = max(best, cur)"
    },

    # 4. Binary Search, Stack & Intervals (23-28)
    {
        "id": 23, "cat": "search_stack", "name_en": "Classic Binary Search", "name_ar": "البحث الثنائي الكلاسيكي",
        "tool_ar": "l, r + mid = (l+r)//2",
        "trigger_ar": "القائمة مرتّبة (Sorted) وتريد إيجاد عنصر أو موضعه في O(log n).",
        "real_example_ar": "البحث عن رقم صفحة في كتاب أو اسم في دليل مرتب.",
        "template_code": "l, r = 0, len(a) - 1\nwhile l <= r:\n    m = (l + r) // 2\n    if a[m] == target: return m\n    elif a[m] < target: l = m + 1\n    else: r = m - 1"
    },
    {
        "id": 24, "cat": "search_stack", "name_en": "Binary Search on Answer", "name_ar": "البحث الثنائي على «الإجابة نفسها»",
        "tool_ar": "min_ans .. max_ans + can_do(mid)",
        "trigger_ar": "يطلب «أقل سرعة/سعة ممكنة لإنجاز المهمة» حيث لو الرقم mid ينجح فكل ما أكبر منه ينجح أيضاً!",
        "real_example_ar": "أقل سعة شاحنة لنقل طرود في 5 أيام.",
        "template_code": "l, r = min_val, max_val\nwhile l < r:\n    m = (l + r) // 2\n    if can_do(m): r = m\n    else: l = m + 1\nreturn l"
    },
    {
        "id": 25, "cat": "search_stack", "name_en": "Matching Stack (LIFO)", "name_ar": "مكدّس المطابقة (أقواس / Undo)",
        "tool_ar": "stack = [] (append / pop)",
        "trigger_ar": "أقواس متداخلة، وسوم HTML، أو عمليات تراجع (آخر ما دخل يخرج أولاً).",
        "real_example_ar": "Valid Parentheses (#20).",
        "template_code": "stack = []\nfor ch in s:\n    if is_open(ch): stack.append(ch)\n    elif not stack or not matches(stack.pop(), ch): return False"
    },
    {
        "id": 26, "cat": "search_stack", "name_en": "Monotonic Stack", "name_ar": "المكدّس الرتيب (أول عنصر أكبر/أصغر)",
        "tool_ar": "while stack and val > a[stack[-1]]",
        "trigger_ar": "المسألة تسأل: «ما أول يوم أدفأ؟» أو «ما أول عنصر أكبر على يمين كل عنصر؟».",
        "real_example_ar": "Daily Temperatures (#739).",
        "template_code": "stack = []\nfor i, v in enumerate(arr):\n    while stack and v > arr[stack[-1]]:\n        idx = stack.pop()\n        res[idx] = i - idx\n    stack.append(i)"
    },
    {
        "id": 27, "cat": "search_stack", "name_en": "Sort & Merge Intervals", "name_ar": "نمط فرز ودمج الفترات الزمنية",
        "tool_ar": "intervals.sort(key=lambda x: x[0])",
        "trigger_ar": "أي مسألة فيها مواعيد أو فترات [بداية، نهاية] وتداخلات.",
        "real_example_ar": "دمج اجتماعات متداخلة في التقويم (#56).",
        "template_code": "intervals.sort(key=lambda x: x[0])\nmerged = [intervals[0]]\nfor s, e in intervals[1:]:\n    if s <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], e)\n    else: merged.append([s, e])"
    },
    {
        "id": 28, "cat": "search_stack", "name_en": "Top-K Elements (Heap)", "name_ar": "نمط أعلى/أقل K عناصر",
        "tool_ar": "heapq.nlargest / nsmallest",
        "trigger_ar": "تريد أعلى K عناصر أو أقرب K نقاط بدون فرز القائمة كلها.",
        "real_example_ar": "أقرب 3 مطاعم لموقعك أو أعلى 10 عملاء.",
        "template_code": "import heapq\ntop_k = heapq.nlargest(k, items, key=lambda x: x['score'])"
    },

    # 5. Linked List, Trees, Graphs & Backtracking (29-34)
    {
        "id": 29, "cat": "graphs_trees", "name_en": "3-Pointer Linked List Reversal", "name_ar": "عكس القائمة المتصلة بـ 3 مؤشرات",
        "tool_ar": "prev, curr, nxt",
        "trigger_ar": "عكس Linked List أو جزء منها.",
        "real_example_ar": "Reverse Linked List (#206).",
        "template_code": "prev, curr = None, head\nwhile curr:\n    nxt = curr.next\n    curr.next = prev\n    prev, curr = curr, nxt"
    },
    {
        "id": 30, "cat": "graphs_trees", "name_en": "Floyd's Fast & Slow (Tortoise & Hare)", "name_ar": "السلحفاة والأرنب (اكتشاف الحلقة والمنتصف)",
        "tool_ar": "slow = slow.next; fast = fast.next.next",
        "trigger_ar": "اكتشاف هل يوجد حلقة مفرغة (Cycle) أو إيجاد منتصف Linked List في مرور واحد.",
        "real_example_ar": "لو الأرنب قابل السلحفاة مرة ثانية فهناك حلقة مغلقة!",
        "template_code": "slow = fast = head\nwhile fast and fast.next:\n    slow = slow.next\n    fast = fast.next.next\n    if slow == fast: return True"
    },
    {
        "id": 31, "cat": "graphs_trees", "name_en": "Tree DFS (Recursive)", "name_ar": "استكشاف الشجرة بالعمق (DFS Recursion)",
        "tool_ar": "if not root: return ... + dfs(left), dfs(right)",
        "trigger_ar": "حساب عمق شجرة، مجموع فروعها، أو التحقق من تطابق شجرتين.",
        "real_example_ar": "Maximum Depth of Binary Tree (#104).",
        "template_code": "def dfs(node):\n    if not node: return 0\n    return 1 + max(dfs(node.left), dfs(node.right))"
    },
    {
        "id": 32, "cat": "graphs_trees", "name_en": "BFS Level-Order (Shortest Path)", "name_ar": "البحث بالعرض مستوى بمستوى (BFS)",
        "tool_ar": "deque + visited set",
        "trigger_ar": "المطلوب «أقصر طريق» في متاهة/شبكة، أو طباعة الشجرة طابقاً بطابق.",
        "real_example_ar": "أقصر عدد خطوات للخروج من متاهة.",
        "template_code": "from collections import deque\nq, seen = deque([(start, 0)]), {start}\nwhile q:\n    node, dist = q.popleft()\n    for nxt in neighbors(node):\n        if nxt not in seen:\n            seen.add(nxt); q.append((nxt, dist + 1))"
    },
    {
        "id": 33, "cat": "graphs_trees", "name_en": "Grid 4-Direction Flood Fill", "name_ar": "التنقل في خريطة شبكة (4 اتجاهات)",
        "tool_ar": "[(1,0), (-1,0), (0,1), (0,-1)]",
        "trigger_ar": "مصفوفة 2D (خريطة جزر، صورة بيكسل، متاهة) وتحتاج زيارة الجيران المتصلين.",
        "real_example_ar": "Number of Islands (#200) أو أداة التعبئة اللونية (Paint Bucket).",
        "template_code": "for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:\n    nr, nc = r + dr, c + dc\n    if 0 <= nr < rows and 0 <= nc < cols:\n        dfs(nr, nc)"
    },
    {
        "id": 34, "cat": "graphs_trees", "name_en": "Backtracking (Explore All Choices)", "name_ar": "التراجع الذكي (توليد كل الاحتمالات)",
        "tool_ar": "choose → recurse → pop (unchoose)",
        "trigger_ar": "المسألة تطلب «كل المجموعات الممكنة (Subsets)» أو «كل التباديل (Permutations)» أو حل سودوكو.",
        "real_example_ar": "تجربة كل التركيبات الممكنة والرجوع خطوة لو طريق فشل.",
        "template_code": "def backtrack(path, choices):\n    if done(path): res.append(path[:]); return\n    for c in choices:\n        path.append(c)\n        backtrack(path, next_choices)\n        path.pop()"
    },

    # 6. Dynamic Programming & Clean Software Design (35-40)
    {
        "id": 35, "cat": "dp_design", "name_en": "1D Rolling DP", "name_ar": "البرمجة الديناميكية بمتغيرين (Rolling DP)",
        "tool_ar": "a, b = b, next_val",
        "trigger_ar": "الحالة الحالية تعتمد فقط على آخر خطوة أو خطوتين (صعود السلّم، House Robber).",
        "real_example_ar": "Climbing Stairs (#70) و House Robber (#198).",
        "template_code": "prev2, prev1 = 0, 0\nfor x in nums:\n    prev2, prev1 = prev1, max(prev1, prev2 + x)"
    },
    {
        "id": 36, "cat": "dp_design", "name_en": "Bottom-Up DP Table", "name_ar": "بناء جدول الحلول من الأصغر للأكبر",
        "tool_ar": "dp = [default] * (target + 1)",
        "trigger_ar": "تريد أقل عدد عملات أو عدد طرق تكوين مبلغ target من اختيارات متاحة.",
        "real_example_ar": "Coin Change (#322).",
        "template_code": "dp = [float('inf')] * (amount + 1)\ndp[0] = 0\nfor a in range(1, amount + 1):\n    for c in coins:\n        if a >= c: dp[a] = min(dp[a], 1 + dp[a - c])"
    },
    {
        "id": 37, "cat": "dp_design", "name_en": "Top-Down Memoization (@cache)", "name_ar": "التذكّر السحري (Recursion + @cache)",
        "tool_ar": "from functools import cache",
        "trigger_ar": "كتبت دالة Recursion واضحة لكنها بطيئة لأنها تعيد حساب نفس المدخلات — سطر @cache يجعلها صاروخية!",
        "real_example_ar": "تسريع فيبوناتشي من بطء شديد إلى أجزاء من الملي ثانية بسطر واحد!",
        "template_code": "from functools import cache\n@cache\ndef solve(n):\n    if n <= 1: return n\n    return solve(n - 1) + solve(n - 2)"
    },
    {
        "id": 38, "cat": "dp_design", "name_en": "Greedy Choice Pattern", "name_ar": "النمط الجشع (أفضل قرار محلي الآن)",
        "tool_ar": "اختيار الأفضل في كل خطوة",
        "trigger_ar": "أخذ أفضل خيار واضح في كل خطوة يقود مباشرة للحل الأمثل (شراء/بيع الأسهم، اختيار أقل سعر).",
        "real_example_ar": "Best Time to Buy & Sell Stock (#121).",
        "template_code": "min_seen = float('inf')\nbest = 0\nfor p in prices:\n    min_seen = min(min_seen, p)\n    best = max(best, p - min_seen)"
    },
    {
        "id": 39, "cat": "dp_design", "name_en": "When to Extract a Function", "name_ar": "متى أفصل الكود في Function مستقلة؟",
        "tool_ar": "def helper_name(inputs) -> output:",
        "trigger_ar": "عندما تكرر نفس الخطوات مرتين، أو تشعر أن مهمة فرعية لها اسم واضح (مثل is_valid أو calc_tax).",
        "real_example_ar": "تقسيم برنامج كبير إلى 4 دوال صغيرة كل دالة تفعل شيئاً واحداً فقط.",
        "template_code": "def is_valid_email(s: str) -> bool:\n    return '@' in s and '.' in s.split('@')[-1]"
    },
    {
        "id": 40, "cat": "dp_design", "name_en": "When to Create a Class (OOP)", "name_ar": "متى أصنع Class بدلاً من مجرد Function؟",
        "tool_ar": "class / @dataclass",
        "trigger_ar": "عندما يكون لديك «كيان» له بيانات محفوظة (State) + أفعال مرتبطة بهذه البيانات (مثل حساب بنكي، عميل، عربة تسوق).",
        "real_example_ar": "نظام CRM فيه كائنات Lead و MiniCRM بدل تمرير 10 متغيرات لكل دالة.",
        "template_code": "from dataclasses import dataclass\n@dataclass\nclass Lead:\n    name: str\n    budget: int"
    },
]
