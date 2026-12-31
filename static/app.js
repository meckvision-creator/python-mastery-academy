"use strict";

const STATE_KEY = "py_mastery_academy_state_v1";

const APP = {
  data: null,
  activeTab: "roadmap",
  selectedDay: 1,
  probDiffFilter: "all",
  probSecFilter: "all",
  probSearch: "",
  lcSubTab: "patterns40", // 'patterns40' | 'guide' | 'list'
  lcSelectedNum: null,
  lcPatternFilter: "all",
  lcDiffFilter: "all",
  pat40Cat: "all",
  pat40Search: "",
  quiz: null,
  state: null,
};

function esc(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function todayIso() {
  return new Date().toISOString().slice(0, 10);
}

function defaultState() {
  return {
    xp: 0,
    streak: 1,
    last_date: todayIso(),
    completed_days: [],
    solved_problems: [],
    mastered_leetcode: [],
    mastered_patterns: [],
    day_scores: {},
    section_scores: {},
    mistakes: [],
  };
}

function loadState() {
  try {
    const raw = localStorage.getItem(STATE_KEY);
    if (!raw) return defaultState();
    return { ...defaultState(), ...JSON.parse(raw) };
  } catch {
    return defaultState();
  }
}

function saveState() {
  try {
    localStorage.setItem(STATE_KEY, JSON.stringify(APP.state));
  } catch {}
}

function addXp(amount) {
  const today = todayIso();
  if (APP.state.last_date && APP.state.last_date !== today) {
    const diff = Math.round((new Date(today) - new Date(APP.state.last_date)) / 86400000);
    APP.state.streak = diff === 1 ? (APP.state.streak || 1) + 1 : 1;
  }
  APP.state.last_date = today;
  APP.state.xp = Math.max(0, (APP.state.xp || 0) + amount);
  saveState();
  updateBadges();
}

function showToast(msg) {
  const box = document.getElementById("toast-container");
  if (!box) return;
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  box.appendChild(el);
  setTimeout(() => el.remove(), 2800);
}

function copyCode(text) {
  navigator.clipboard?.writeText(text).then(() => showToast("📋 تم نسخ الكود!"));
}
window.copyCode = copyCode;

function updateBadges() {
  if (!APP.data || !APP.state) return;
  const st = APP.state;
  const doneSet = new Set(st.completed_days || []);
  document.getElementById("stat-streak").textContent = st.streak;
  document.getElementById("stat-xp").textContent = st.xp.toLocaleString();
  document.getElementById("stat-days").textContent = `${doneSet.size}/30`;
  document.getElementById("stat-probs").textContent = `${st.solved_problems.length}/60`;
  document.getElementById("badge-roadmap").textContent = `${doneSet.size}/30`;
  document.getElementById("badge-problems").textContent = `${st.solved_problems.length}/60`;
  const lcBadge = document.getElementById("badge-leetcode");
  if (lcBadge) lcBadge.textContent = `${(st.mastered_leetcode || []).length}/30`;
  document.getElementById("badge-mistakes").textContent = String(st.mistakes.length);

  APP.data.sections.forEach((sec) => {
    const el = document.getElementById(`badge-${sec.id}`);
    if (el) {
      const doneInSec = sec.days.filter((d) => doneSet.has(d)).length;
      el.textContent = `${doneInSec}/${sec.days.length}`;
    }
  });
}

function switchTab(tab) {
  APP.activeTab = tab;
  document.querySelectorAll("#main-nav .nav-item").forEach((b) => {
    b.classList.toggle("active", b.dataset.tab === tab);
  });
  render();
}
window.switchTab = switchTab;

window.openDay = (dayNum) => {
  APP.selectedDay = dayNum;
  APP.activeTab = "day_detail";
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
};

window.toggleDayComplete = (dayNum) => {
  const arr = APP.state.completed_days;
  const idx = arr.indexOf(dayNum);
  if (idx >= 0) {
    arr.splice(idx, 1);
  } else {
    arr.push(dayNum);
    arr.sort((a, b) => a - b);
    addXp(50);
    showToast(`🎉 عاش يا بطل! خلّصت اليوم ${dayNum} وكسبت +50 XP!`);
  }
  saveState();
  updateBadges();
  render();
};

window.toggleProblemSolved = (probId) => {
  const arr = APP.state.solved_problems;
  const idx = arr.indexOf(probId);
  if (idx >= 0) {
    arr.splice(idx, 1);
  } else {
    arr.push(probId);
    addXp(10);
    showToast("💻 +10 XP — عاش! اتسجلت المسألة إنك حلّيتها!");
  }
  saveState();
  updateBadges();
  render();
};

function render() {
  const root = document.getElementById("view-root");
  if (!root || !APP.data) return;

  if (APP.activeTab === "roadmap") return renderRoadmap(root);
  if (APP.activeTab === "day_detail") return renderDayDetail(root, APP.selectedDay);
  if (APP.activeTab.startsWith("sec_")) return renderSectionView(root, APP.activeTab.slice(4));
  if (APP.activeTab === "problems") return renderProblemsView(root);
  if (APP.activeTab === "leetcode") return renderLeetCodeView(root);
  if (APP.activeTab === "cheatsheet") return renderCheatSheet(root);
  if (APP.activeTab === "review") return renderReviewView(root);
}

function renderRoadmap(root) {
  const done = new Set(APP.state.completed_days);
  const cards = APP.data.days
    .map((d) => {
      const sc = APP.state.day_scores[String(d.day)];
      const isDone = done.has(d.day);
      return `
        <div class="day-card ${isDone ? "done" : ""}" onclick="openDay(${d.day})">
          <div class="day-head">
            <span class="tag">${d.icon} اليوم ${d.day}</span>
            <span>${isDone ? "✅ مكتمل" : `⏱️ ${d.duration_min} د`}</span>
          </div>
          <div class="day-title">${esc(d.title_ar)}</div>
          <div class="day-en">${esc(d.title_en)}</div>
          <div style="display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:8px; gap:6px;">
            <small style="color:var(--muted);">${sc ? `🏆 ${sc.best}/${sc.total}` : `${d.problems.length} مسائل • ${d.quiz.length} أسئلة`}</small>
            <button class="btn btn-primary btn-sm" onclick="event.stopPropagation(); startDayQuiz(${d.day})">🚀 اختبار</button>
          </div>
        </div>
      `;
    })
    .join("");

  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>🐍 خارطة طريق إتقان بايثون في 30 يوم</h2>
        <p>امشي بالترتيب من يوم 1 لحد يوم 30 — شرح بالمصري البسيط كأننا بنشرح لطفل عنده 8 سنين، أمثلة من حياتنا، 60 مسألة محلولة، واختبار على كل يوم وعلى كل قسم!</p>
      </div>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <button class="btn btn-gold" onclick="openDay(${Math.min(30, APP.state.completed_days.length + 1)})">▶️ أكمل من يوم ${Math.min(30, APP.state.completed_days.length + 1)}</button>
        <button class="btn btn-outline" onclick="startComprehensiveExam(20)">🏆 امتحان شامل (20 سؤالاً)</button>
      </div>
    </section>
    <div class="days-grid">${cards}</div>
  `;
}

function renderSectionView(root, secId) {
  const sec = APP.data.sections.find((s) => s.id === secId);
  if (!sec) return;
  const days = APP.data.days.filter((d) => d.section === secId);
  const done = new Set(APP.state.completed_days);
  const secScore = APP.state.section_scores[secId];

  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>${sec.icon} القسم ${sec.num}: ${esc(sec.title_ar)}</h2>
        <p>${esc(sec.subtitle_ar)}</p>
      </div>
      <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
        ${secScore ? `<span class="tag tag-easy">أفضل نتيجة: ${secScore.best}/${secScore.total}</span>` : ""}
        <button class="btn btn-gold" onclick="startSectionQuiz('${sec.id}')">🎯 اختبار القسم الكامل</button>
      </div>
    </section>
    <div class="days-grid">
      ${days
        .map((d) => {
          const isDone = done.has(d.day);
          return `
            <div class="day-card ${isDone ? "done" : ""}" onclick="openDay(${d.day})">
              <div class="day-head">
                <span class="tag">${d.icon} اليوم ${d.day}</span>
                <span>${isDone ? "✅ مكتمل" : `⏱️ ${d.duration_min} د`}</span>
              </div>
              <div class="day-title">${esc(d.title_ar)}</div>
              <div class="day-en">${esc(d.title_en)}</div>
              <div style="display:flex; gap:8px; margin-top:auto; padding-top:8px;">
                <button class="btn btn-outline btn-sm" style="flex:1;" onclick="event.stopPropagation(); openDay(${d.day})">📖 الشرح والمسائل</button>
                <button class="btn btn-primary btn-sm" onclick="event.stopPropagation(); startDayQuiz(${d.day})">🚀 اختبار</button>
              </div>
            </div>
          `;
        })
        .join("")}
    </div>
  `;
}

function renderDayDetail(root, dayNum) {
  const d = APP.data.days.find((x) => x.day === dayNum);
  if (!d) return;
  const isDone = APP.state.completed_days.includes(d.day);
  const solvedSet = new Set(APP.state.solved_problems);

  const conceptsHtml = d.concepts
    .map(
      (c, i) => `
      <div class="concept-card">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
          <h4>${i + 1}. ${esc(c.name_ar)}</h4>
          <button class="btn btn-outline btn-sm" onclick="copyCode(${JSON.stringify(c.code)})">📋 نسخ الكود</button>
        </div>
        <p style="margin-bottom:8px;">${esc(c.explain_ar)}</p>
        <div class="code-block">${esc(c.code)}</div>
        <div class="output-box">▶ المخرجات (Output):
${esc(c.output)}</div>
        <div class="tip-box">💡 <strong>ملاحظة ذهبية:</strong> ${esc(c.tip_ar)}</div>
      </div>
    `
    )
    .join("");

  const probsHtml = d.problems
    .map((p) => {
      const solved = solvedSet.has(p.id);
      const diffCls = p.difficulty === "سهل" ? "tag-easy" : p.difficulty === "متوسط" ? "tag-med" : "tag-hard";
      return `
        <div class="concept-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
            <div>
              <span class="tag ${diffCls}">${esc(p.difficulty)}</span>
              <strong style="margin-right:8px; font-size:1.02rem;">مسألة #${p.id}: ${esc(p.title_ar)}</strong>
            </div>
            <button class="btn btn-sm ${solved ? "btn-emerald" : "btn-outline"}" onclick="toggleProblemSolved(${p.id})">
              ${solved ? "✅ تم حلها" : "☑️ حدد كمحلولة (+10 XP)"}
            </button>
          </div>
          <p style="margin-bottom:10px;">${esc(p.statement_ar)}</p>
          <details style="margin-bottom:8px;">
            <summary style="cursor:pointer; color:var(--accent-2); font-weight:700;">💡 إظهار التلميح (Hint)</summary>
            <p style="margin-top:6px; color:var(--muted);">${esc(p.hint_ar)}</p>
          </details>
          <details>
            <summary style="cursor:pointer; color:var(--accent); font-weight:700;">👀 إظهار الحل النموذجي والشرح</summary>
            <div class="code-block">${esc(p.solution_code)}</div>
            <div class="output-box">▶ ${esc(p.output)}</div>
            <p style="font-size:0.9rem; color:#cbd5e1;">${esc(p.explain_ar)}</p>
          </details>
        </div>
      `;
    })
    .join("");

  root.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
      <button class="btn btn-outline btn-sm" onclick="switchTab('roadmap')">← العودة لخارطة الـ 30 يوماً</button>
      <div style="display:flex; gap:8px;">
        ${d.day > 1 ? `<button class="btn btn-outline btn-sm" onclick="openDay(${d.day - 1})">اليوم السابق (${d.day - 1})</button>` : ""}
        ${d.day < 30 ? `<button class="btn btn-outline btn-sm" onclick="openDay(${d.day + 1})">اليوم التالي (${d.day + 1})</button>` : ""}
      </div>
    </div>

    <section class="hero-banner">
      <div>
        <span class="tag" style="margin-bottom:6px;">${d.icon} اليوم ${d.day} من 30 • ⏱️ ${d.duration_min} دقيقة</span>
        <h2>${esc(d.title_ar)}</h2>
        <p style="direction:ltr; text-align:right;">${esc(d.title_en)}</p>
      </div>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <button class="btn btn-gold" onclick="startDayQuiz(${d.day})">🚀 ابدأ اختبار اليوم ${d.day}</button>
        <button class="btn ${isDone ? "btn-emerald" : "btn-outline"}" onclick="toggleDayComplete(${d.day})">
          ${isDone ? "✅ اليوم مكتمل" : "☑️ اعتمد اليوم كمكتمل (+50 XP)"}
        </button>
      </div>
    </section>

    <div class="card">
      <div class="story-box">
        <h4>🧒 الشرح بالمصري البسيط بمثال من حياتنا:</h4>
        <p>${esc(d.story_analogy)}</p>
      </div>
      <h3 style="margin-bottom:12px;">📘 المفاهيم والأكواد المشروحة</h3>
      ${conceptsHtml}
    </div>

    <div class="card">
      <h3 style="margin-bottom:12px;">💻 مسائل عملية محلولة على اليوم ${d.day}</h3>
      ${probsHtml}
    </div>
  `;
}

function renderProblemsView(root) {
  const solvedSet = new Set(APP.state.solved_problems);
  const q = APP.probSearch.trim().toLowerCase();
  const list = APP.data.problems.filter((p) => {
    if (APP.probDiffFilter !== "all" && p.difficulty !== APP.probDiffFilter) return false;
    if (APP.probSecFilter !== "all" && p.section !== APP.probSecFilter) return false;
    if (q && !(p.title_ar.toLowerCase().includes(q) || p.statement_ar.toLowerCase().includes(q))) return false;
    return true;
  });

  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>💻 بنك الـ 60 مسألة برمجية محلولة</h2>
        <p>تدرّب على كتابة الكود بنفسك ثم افتح التلميح أو الحل النموذجي لتثبيت الفهم!</p>
      </div>
      <span class="tag tag-easy">المحلول: ${solvedSet.size} / 60</span>
    </section>

    <div class="card toolbar">
      <input class="input-dark" style="flex:1; min-width:200px;" placeholder="ابحث في المسائل..." value="${esc(APP.probSearch)}"
             oninput="APP.probSearch=this.value; render();" />
      <select class="input-dark" onchange="APP.probDiffFilter=this.value; render();">
        <option value="all" ${APP.probDiffFilter === "all" ? "selected" : ""}>كل المستويات</option>
        <option value="سهل" ${APP.probDiffFilter === "سهل" ? "selected" : ""}>سهل</option>
        <option value="متوسط" ${APP.probDiffFilter === "متوسط" ? "selected" : ""}>متوسط</option>
        <option value="متقدم" ${APP.probDiffFilter === "متقدم" ? "selected" : ""}>متقدم</option>
      </select>
      <select class="input-dark" onchange="APP.probSecFilter=this.value; render();">
        <option value="all">كل الأقسام</option>
        ${APP.data.sections
          .map((s) => `<option value="${s.id}" ${APP.probSecFilter === s.id ? "selected" : ""}>${esc(s.title_ar)}</option>`)
          .join("")}
      </select>
    </div>

    <div class="card">
      ${list
        .map((p) => {
          const solved = solvedSet.has(p.id);
          const diffCls = p.difficulty === "سهل" ? "tag-easy" : p.difficulty === "متوسط" ? "tag-med" : "tag-hard";
          return `
            <div class="concept-card">
              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
                <div>
                  <span class="tag ${diffCls}">${esc(p.difficulty)}</span>
                  <span class="tag" style="margin-right:4px;">اليوم ${p.day}</span>
                  <strong style="margin-right:8px;">#${p.id} ${esc(p.title_ar)}</strong>
                </div>
                <button class="btn btn-sm ${solved ? "btn-emerald" : "btn-outline"}" onclick="toggleProblemSolved(${p.id})">
                  ${solved ? "✅ محلولة" : "☑️ حللتها (+10 XP)"}
                </button>
              </div>
              <p style="margin-bottom:8px;">${esc(p.statement_ar)}</p>
              <details>
                <summary style="cursor:pointer; color:var(--accent); font-weight:700;">👀 إظهار الحل والشرح</summary>
                <div class="code-block">${esc(p.solution_code)}</div>
                <div class="output-box">▶ ${esc(p.output)}</div>
                <p style="font-size:0.88rem; color:var(--muted);">${esc(p.explain_ar)}</p>
              </details>
            </div>
          `;
        })
        .join("")}
    </div>
  `;
}

function renderCheatSheet(root) {
  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>⚡ المرجع السريع لأشهر أوامر بايثون (Cheat Sheet)</h2>
        <p>ملخص سريع لأهم الصيغ التي ستحتاجها يومياً أثناء كتابة الكود.</p>
      </div>
    </section>
    <div class="card">
      ${APP.data.cheat_sheet
        .map(
          (row) => `
          <div class="concept-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <div>
              <span class="tag" style="margin-bottom:4px;">${esc(row.cat)}</span>
              <p style="font-weight:700;">${esc(row.desc)}</p>
            </div>
            <div class="code-block" style="margin:0; padding:8px 12px;">${esc(row.cmd)}</div>
          </div>
        `
        )
        .join("")}
    </div>
  `;
}

function renderReviewView(root) {
  const mistakes = APP.state.mistakes || [];
  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>🧠 بنك الأخطاء الذكي والامتحان الشامل</h2>
        <p>أي سؤال تخطئ فيه يُحفظ هنا تلقائياً لتراجعه وتتقنه، كما يمكنك توليد امتحان شامل على أي قسم أو على كل الـ 30 يوماً!</p>
      </div>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <button class="btn btn-gold" onclick="startComprehensiveExam(20)">🏆 امتحان شامل (20 سؤالاً)</button>
        ${mistakes.length ? `<button class="btn btn-primary" onclick="startMistakesQuiz()">🔁 راجع أخطاءك (${mistakes.length})</button>` : ""}
      </div>
    </section>

    <div class="card">
      <h3 style="margin-bottom:12px;">📌 الأخطاء المحفوظة (${mistakes.length})</h3>
      ${
        mistakes.length === 0
          ? `<p style="color:var(--muted);">ممتاز! لا توجد أخطاء معلّقة حالياً. ابدأ باختبار أي يوم أو قسم.</p>`
          : mistakes
              .map(
                (m, idx) => `
                <div class="concept-card" style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                  <div>
                    <strong>${esc(m.prompt_ar)}</strong>
                    <div style="color:#6ee7b7; font-size:0.9rem; margin-top:4px;">الإجابة الصحيحة: <code>${esc(m.answer)}</code></div>
                  </div>
                  <button class="btn btn-outline btn-sm" onclick="removeMistake(${idx})">✅ أتقنتها</button>
                </div>
              `
              )
              .join("")
      }
    </div>
  `;
}

window.removeMistake = (idx) => {
  APP.state.mistakes.splice(idx, 1);
  addXp(10);
  saveState();
  updateBadges();
  render();
};

window.togglePatternMastered = (pid) => {
  if (!Array.isArray(APP.state.mastered_patterns)) APP.state.mastered_patterns = [];
  const idx = APP.state.mastered_patterns.indexOf(pid);
  if (idx >= 0) APP.state.mastered_patterns.splice(idx, 1);
  else {
    APP.state.mastered_patterns.push(pid);
    addXp(10);
    showToast("🧭 +10 XP — تم تثبيت النمط في ذاكرتك البرمجية!");
  }
  saveState();
  updateBadges();
  render();
};

window.toggleLeetCodeMastered = (num) => {
  if (!Array.isArray(APP.state.mastered_leetcode)) APP.state.mastered_leetcode = [];
  const idx = APP.state.mastered_leetcode.indexOf(num);
  if (idx >= 0) {
    APP.state.mastered_leetcode.splice(idx, 1);
  } else {
    APP.state.mastered_leetcode.push(num);
    addXp(15);
    showToast("🧩 +15 XP — تم إتقان طريقة التفكير البرمجي لهذه المسألة!");
  }
  saveState();
  updateBadges();
  render();
};

window.startPatternQuiz = () => {
  const qs = APP.data?.leetcode?.pattern_quiz || [];
  if (!qs.length) return;
  launchQuiz({
    title: "اختبار اختيار النمط البرمجي الصحيح (Pattern Quiz)",
    mode: "section",
    key: "leetcode_patterns",
    questions: shuffle(qs),
  });
};

function renderLeetCodeView(root) {
  const lc = APP.data?.leetcode;
  if (!lc) return;
  const mastered = new Set(APP.state.mastered_leetcode || []);
  const masteredPats = new Set(APP.state.mastered_patterns || []);

  if (APP.lcSelectedNum !== null) {
    const p = lc.problems.find((x) => x.num === APP.lcSelectedNum);
    if (p) {
      const isDone = mastered.has(p.num);
      const diffCls = p.difficulty === "سهل" ? "tag-easy" : p.difficulty === "متوسط" ? "tag-med" : "tag-hard";
      root.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
          <button class="btn btn-outline btn-sm" onclick="APP.lcSelectedNum=null; render();">← العودة لقائمة الـ 30 مسألة</button>
          <div style="display:flex; gap:8px;">
            ${p.num > 1 ? `<button class="btn btn-outline btn-sm" onclick="APP.lcSelectedNum=${p.num - 1}; render();">المسألة السابقة (#${p.num - 1})</button>` : ""}
            ${p.num < 30 ? `<button class="btn btn-outline btn-sm" onclick="APP.lcSelectedNum=${p.num + 1}; render();">المسألة التالية (#${p.num + 1})</button>` : ""}
          </div>
        </div>

        <section class="hero-banner">
          <div>
            <div style="display:flex; gap:6px; flex-wrap:wrap; margin-bottom:6px;">
              <span class="tag">مسألة ${p.num} من 30</span>
              <span class="tag">LeetCode #${p.lc_id}</span>
              <span class="tag ${diffCls}">${esc(p.difficulty)}</span>
              <span class="tag" style="background:rgba(250,204,21,0.18); color:#fde047;">النمط: ${esc(p.pattern)}</span>
            </div>
            <h2>${esc(p.title_ar)}</h2>
            <p style="direction:ltr; text-align:right;">${esc(p.title_en)}</p>
          </div>
          <button class="btn ${isDone ? "btn-emerald" : "btn-gold"}" onclick="toggleLeetCodeMastered(${p.num})">
            ${isDone ? "✅ فهمت طريقة التفكير" : "☑️ فهمت طريقة التفكير (+15 XP)"}
          </button>
        </section>

        <div class="card">
          <div class="output-box" style="margin-bottom:14px;">📌 مثال حي: ${esc(p.example)}</div>

          <div class="story-box">
            <h4>🧒 التشبيه من الحياة اليومية (بدون رياضيات معقدة):</h4>
            <p>${esc(p.analogy)}</p>
          </div>

          <div class="concept-card">
            <h4>🧠 إزاي تبص عليها وتفكر فيها كمبرمج؟</h4>
            <p>${esc(p.how_to_think)}</p>
          </div>

          <div class="concept-card">
            <h4>📋 خطوات الخوارزمية (Algorithm) بالترتيب:</h4>
            <ol style="padding-right:22px; display:flex; flex-direction:column; gap:6px; margin-top:6px;">
              ${p.steps_ar.map((st) => `<li>${esc(st)}</li>`).join("")}
            </ol>
          </div>

          <div class="concept-card">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <h4>💻 الحل الاحترافي في بايثون:</h4>
              <button class="btn btn-outline btn-sm" onclick="copyCode(${JSON.stringify(p.code)})">📋 نسخ الكود</button>
            </div>
            <div class="code-block">${esc(p.code)}</div>
            <div class="tip-box">⏱️ <strong>الأداء والذاكرة:</strong> ${esc(p.complexity)}</div>
          </div>
        </div>
      `;
      window.scrollTo({ top: 0, behavior: "smooth" });
      return;
    }
  }

  const patterns = [...new Set(lc.problems.map((x) => x.pattern))];
  const filtered = lc.problems.filter((p) => {
    if (APP.lcPatternFilter !== "all" && p.pattern !== APP.lcPatternFilter) return false;
    if (APP.lcDiffFilter !== "all" && p.difficulty !== APP.lcDiffFilter) return false;
    return true;
  });

  root.innerHTML = `
    <section class="hero-banner">
      <div>
        <h2>🧩 التفكير البرمجي و30 مسألة LeetCode من الصفر للاحتراف</h2>
        <p>${esc(lc.guide.intro_ar)}</p>
      </div>
      <div style="display:flex; gap:10px; flex-wrap:wrap; align-items:center;">
        <span class="tag tag-easy">فهمت: ${mastered.size} / 30</span>
        <button class="btn btn-gold" onclick="startPatternQuiz()">🎯 اختبر اختيارك للنمط</button>
      </div>
    </section>

    <div class="card toolbar">
      <button class="btn ${APP.lcSubTab === "patterns40" ? "btn-primary" : "btn-outline"}" onclick="APP.lcSubTab='patterns40'; render();">
        🧭 1. مكتبة الـ 40 Pattern الذهبية (${masteredPats.size}/40)
      </button>
      <button class="btn ${APP.lcSubTab === "guide" ? "btn-primary" : "btn-outline"}" onclick="APP.lcSubTab='guide'; render();">
        🧠 2. دليل إزاي تفكر وتقرأ الكود
      </button>
      <button class="btn ${APP.lcSubTab === "list" ? "btn-primary" : "btn-outline"}" onclick="APP.lcSubTab='list'; render();">
        🔥 3. الـ 30 مسألة LeetCode المشروحة (${mastered.size}/30)
      </button>
    </div>

    ${
      APP.lcSubTab === "patterns40"
        ? (() => {
            const pats = lc.patterns_40 || [];
            const cats = lc.pattern_categories || [];
            const pq = APP.pat40Search.trim().toLowerCase();
            const shown = pats.filter((pt) => {
              if (APP.pat40Cat !== "all" && pt.cat !== APP.pat40Cat) return false;
              if (pq && !(pt.name_ar.toLowerCase().includes(pq) || pt.name_en.toLowerCase().includes(pq) || pt.trigger_ar.toLowerCase().includes(pq) || pt.tool_ar.toLowerCase().includes(pq))) return false;
              return true;
            });
            return `
              <div class="card toolbar">
                <input class="input-dark" style="flex:1; min-width:200px;" placeholder="ابحث عن نمط أو أداة (مثل List, Set, Stack, DP, Function)..." value="${esc(APP.pat40Search)}"
                       oninput="APP.pat40Search=this.value; render();" />
                <select class="input-dark" onchange="APP.pat40Cat=this.value; render();">
                  <option value="all" ${APP.pat40Cat === "all" ? "selected" : ""}>كل التصنيفات (40 Pattern)</option>
                  ${cats.map((c) => `<option value="${esc(c.id)}" ${APP.pat40Cat === c.id ? "selected" : ""}>${esc(c.title_ar)}</option>`).join("")}
                </select>
              </div>
              <div class="card">
                ${shown
                  .map((pt) => {
                    const ok = masteredPats.has(pt.id);
                    return `
                      <div class="concept-card" style="${ok ? "border-color:rgba(16,185,129,0.55);" : ""}">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
                          <div>
                            <span class="tag">Pattern #${pt.id}</span>
                            <span class="tag" style="background:rgba(250,204,21,0.18); color:#fde047; margin-right:4px; direction:ltr;">${esc(pt.tool_ar)}</span>
                            <strong style="margin-right:8px; font-size:1.05rem;">${esc(pt.name_ar)}</strong>
                            <small style="color:var(--muted); margin-right:6px;">(${esc(pt.name_en)})</small>
                          </div>
                          <div style="display:flex; gap:6px;">
                            <button class="btn btn-outline btn-sm" onclick="copyCode(${JSON.stringify(pt.template_code)})">📋 نسخ القالب</button>
                            <button class="btn btn-sm ${ok ? "btn-emerald" : "btn-outline"}" onclick="togglePatternMastered(${pt.id})">
                              ${ok ? "✅ مثبت في دماغي" : "☑️ فهمته (+10 XP)"}
                            </button>
                          </div>
                        </div>
                        <p style="margin-bottom:6px;"><strong>🚨 متى يضيء هذا النمط؟</strong> ${esc(pt.trigger_ar)}</p>
                        <p style="font-size:0.88rem; color:var(--muted); margin-bottom:8px;"><strong>💡 مثال واقعي:</strong> ${esc(pt.real_example_ar)}</p>
                        <div class="code-block" style="margin-bottom:0;">${esc(pt.template_code)}</div>
                      </div>
                    `;
                  })
                  .join("")}
              </div>
            `;
          })()
        : APP.lcSubTab === "guide"
        ? `
      <div class="card">
        <h3 style="margin-bottom:12px;">🗺️ الخطوات الـ 5 الثابتة لفك أي مسألة برمجية (بدون ما تحب الرياضة!)</h3>
        ${lc.guide.five_steps
          .map(
            (s) => `
          <div class="concept-card">
            <h4>${s.icon} الخطوة ${s.step}: ${esc(s.title_ar)}</h4>
            <p>${esc(s.desc_ar)}</p>
          </div>
        `
          )
          .join("")}
      </div>

      <div class="card">
        <h3 style="margin-bottom:12px;">🔬 أشعة X: إزاي تقرأ أي Function أو كود في 10 ثواني؟</h3>
        ${lc.guide.code_xray
          .map(
            (x) => `
          <div class="concept-card">
            <div class="code-block" style="margin-top:0;">${esc(x.part)}</div>
            <p>${esc(x.meaning)}</p>
          </div>
        `
          )
          .join("")}
      </div>

      <div class="card">
        <h3 style="margin-bottom:12px;">🧭 خريطة الـ 7 أنماط (Patterns) — متى تستخدم كل أداة؟</h3>
        ${lc.guide.patterns_map
          .map(
            (pm) => `
          <div class="concept-card" style="display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap;">
            <span class="tag" style="font-size:0.86rem;">${esc(pm.pattern)}</span>
            <p style="flex:1; min-width:220px;">${esc(pm.when)}</p>
          </div>
        `
          )
          .join("")}
        <button class="btn btn-gold" style="margin-top:8px;" onclick="APP.lcSubTab='list'; render();">
          🚀 جاهز الآن! افتح الـ 30 مسألة LeetCode ←
        </button>
      </div>
    `
        : `
      <div class="card toolbar">
        <select class="input-dark" onchange="APP.lcDiffFilter=this.value; render();">
          <option value="all" ${APP.lcDiffFilter === "all" ? "selected" : ""}>كل المستويات (30 مسألة)</option>
          <option value="سهل" ${APP.lcDiffFilter === "سهل" ? "selected" : ""}>سهل (البداية)</option>
          <option value="متوسط" ${APP.lcDiffFilter === "متوسط" ? "selected" : ""}>متوسط (الاحتراف)</option>
          <option value="متقدم" ${APP.lcDiffFilter === "متقدم" ? "selected" : ""}>متقدم (تحدي)</option>
        </select>
        <select class="input-dark" onchange="APP.lcPatternFilter=this.value; render();">
          <option value="all">كل الأنماط البرمجية</option>
          ${patterns.map((pt) => `<option value="${esc(pt)}" ${APP.lcPatternFilter === pt ? "selected" : ""}>${esc(pt)}</option>`).join("")}
        </select>
      </div>

      <div class="days-grid">
        ${filtered
          .map((p) => {
            const isDone = mastered.has(p.num);
            const diffCls = p.difficulty === "سهل" ? "tag-easy" : p.difficulty === "متوسط" ? "tag-med" : "tag-hard";
            return `
              <div class="day-card ${isDone ? "done" : ""}" onclick="APP.lcSelectedNum=${p.num}; render();">
                <div class="day-head">
                  <span class="tag">#${p.num} • LC ${p.lc_id}</span>
                  <span class="tag ${diffCls}">${esc(p.difficulty)}</span>
                </div>
                <div class="day-title">${esc(p.title_ar)}</div>
                <div class="day-en">${esc(p.title_en)}</div>
                <div style="display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:8px;">
                  <small style="color:#fde047;">${esc(p.pattern)}</small>
                  <span>${isDone ? "✅" : "📖 افتح الشرح"}</span>
                </div>
              </div>
            `;
          })
          .join("")}
      </div>
    `
    }
  `;
}

/* =========================================================================
   INTERACTIVE QUIZ ENGINE (MCQ, OUTPUT, CLOZE, TYPE, 2-COLUMN MATCHING)
   ========================================================================= */
function launchQuiz({ title, mode, key, questions }) {
  APP.quiz = {
    title,
    mode,
    key,
    questions: questions.map((q) => ({ ...q })),
    idx: 0,
    score: 0,
    answered: false,
    matchState: null,
  };
  document.getElementById("quiz-modal").classList.remove("hidden");
  renderQuizStep();
}

window.closeQuiz = () => {
  document.getElementById("quiz-modal").classList.add("hidden");
  APP.quiz = null;
  render();
};

window.startDayQuiz = (dayNum) => {
  const d = APP.data.days.find((x) => x.day === dayNum);
  if (!d) return;
  launchQuiz({
    title: `اختبار اليوم ${d.day}: ${d.title_ar}`,
    mode: "day",
    key: String(d.day),
    questions: shuffle(d.quiz),
  });
};

window.startSectionQuiz = (secId) => {
  const sec = APP.data.sections.find((s) => s.id === secId);
  if (!sec) return;
  const pool = APP.data.days.filter((d) => d.section === secId).flatMap((d) => d.quiz);
  launchQuiz({
    title: `اختبار القسم: ${sec.title_ar}`,
    mode: "section",
    key: secId,
    questions: shuffle(pool).slice(0, 12),
  });
};

window.startComprehensiveExam = (count = 20) => {
  const pool = APP.data.days.flatMap((d) => d.quiz);
  launchQuiz({
    title: `الامتحان الشامل في بايثون (${count} سؤالاً)`,
    mode: "comprehensive",
    key: "all",
    questions: shuffle(pool).slice(0, count),
  });
};

window.startMistakesQuiz = () => {
  const ms = APP.state.mistakes || [];
  if (!ms.length) return;
  launchQuiz({
    title: "جلسة مراجعة الأخطاء الذكية",
    mode: "mistakes",
    key: "mistakes",
    questions: ms.slice(0, 15),
  });
};

function renderQuizStep() {
  const qz = APP.quiz;
  const body = document.getElementById("quiz-modal-body");
  if (!qz || !body) return;

  if (qz.idx >= qz.questions.length) {
    return renderQuizFinish(body);
  }

  const q = qz.questions[qz.idx];
  const pct = Math.round((qz.idx / qz.questions.length) * 100);
  let inner = "";

  if (q.kind === "mcq" || q.kind === "output" || q.kind === "cloze") {
    const opts = q._shuffledOpts || (q._shuffledOpts = shuffle(q.options));
    const codeSnippet =
      q.kind === "output"
        ? `<div class="code-block">${esc(q.code)}</div>`
        : q.kind === "cloze"
        ? `<div class="code-block">${esc(q.code_before)}<span style="background:rgba(250,204,21,0.28); color:#fde047; padding:0 6px; border-radius:4px;">____</span>${esc(q.code_after)}</div>`
        : "";
    inner = `
      ${codeSnippet}
      <div class="opt-grid">
        ${opts
          .map(
            (opt, i) => `
            <button class="opt-btn" id="qopt-${i}" onclick="answerChoice(${i})">${esc(opt)}</button>
          `
          )
          .join("")}
      </div>
    `;
  } else if (q.kind === "type") {
    inner = `
      <div style="display:flex; flex-direction:column; gap:10px; margin:14px 0;">
        <input id="q-type-input" class="input-dark" style="direction:ltr; font-family:'Fira Code', monospace;"
               placeholder="اكتب كود بايثون هنا..." onkeydown="if(event.key==='Enter') submitTypeAnswer();" />
        <button class="btn btn-primary" onclick="submitTypeAnswer()">تحقق من الإجابة</button>
      </div>
    `;
  } else if (q.kind === "match") {
    if (!qz.matchState) {
      qz.matchState = {
        lefts: shuffle(q.pairs.map((p, idx) => ({ id: idx, text: p.left }))),
        rights: shuffle(q.pairs.map((p, idx) => ({ id: idx, text: p.right }))),
        selLeft: null,
        matchedIds: [],
      };
    }
    const ms = qz.matchState;
    inner = `
      <div class="match-grid">
        <div class="match-col">
          ${ms.lefts
            .map(
              (item) => `
              <button class="match-btn ${ms.matchedIds.includes(item.id) ? "matched" : ms.selLeft === item.id ? "selected" : ""}"
                      onclick="pickMatchLeft(${item.id})" style="direction:ltr;">${esc(item.text)}</button>
            `
            )
            .join("")}
        </div>
        <div class="match-col">
          ${ms.rights
            .map(
              (item) => `
              <button class="match-btn ${ms.matchedIds.includes(item.id) ? "matched" : ""}"
                      onclick="pickMatchRight(${item.id})">${esc(item.text)}</button>
            `
            )
            .join("")}
        </div>
      </div>
    `;
  }

  body.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; gap:10px;">
      <strong>${esc(qz.title)}</strong>
      <button class="btn btn-outline btn-sm" onclick="closeQuiz()">✕ إغلاق</button>
    </div>
    <div class="quiz-progress-bar"><div class="quiz-progress-fill" style="width:${pct}%"></div></div>
    <div style="font-size:0.84rem; color:var(--muted); margin-bottom:6px;">سؤال ${qz.idx + 1} من ${qz.questions.length}</div>
    <h3 style="font-size:1.15rem; margin-bottom:8px;">${esc(q.prompt_ar)}</h3>
    ${inner}
    <div id="quiz-feedback" style="margin-top:12px;"></div>
  `;
}

function recordMistake(q) {
  if (!q.answer) return;
  if (!APP.state.mistakes.some((m) => m.prompt_ar === q.prompt_ar)) {
    APP.state.mistakes.unshift(q);
    if (APP.state.mistakes.length > 60) APP.state.mistakes.length = 60;
    saveState();
    updateBadges();
  }
}

function showQuizFeedback(isRight, correctText, hintText) {
  const fb = document.getElementById("quiz-feedback");
  if (!fb) return;
  fb.innerHTML = `
    <div style="padding:12px 14px; border-radius:12px; margin-bottom:10px;
                background:${isRight ? "rgba(16,185,129,0.18)" : "rgba(248,113,113,0.18)"};
                border:1px solid ${isRight ? "#10b981" : "#f87171"};">
      <strong>${isRight ? "✅ عاش! إجابة صح 100%!" : "❌ لأ مش دي، جرّب تفتكرها"}</strong>
      ${!isRight && correctText ? `<div style="margin-top:4px;">الإجابة الصحيحة: <code>${esc(correctText)}</code></div>` : ""}
      ${hintText ? `<div style="font-size:0.85rem; color:var(--muted); margin-top:4px;">💡 ${esc(hintText)}</div>` : ""}
    </div>
    <button class="btn btn-primary" style="width:100%;" onclick="nextQuizQuestion()">السؤال التالي ←</button>
  `;
}

window.answerChoice = (optIdx) => {
  const qz = APP.quiz;
  if (!qz || qz.answered) return;
  qz.answered = true;
  const q = qz.questions[qz.idx];
  const chosen = q._shuffledOpts[optIdx];
  const isRight = chosen === q.answer;
  if (isRight) qz.score += 1;
  else recordMistake(q);

  q._shuffledOpts.forEach((o, i) => {
    const btn = document.getElementById(`qopt-${i}`);
    if (!btn) return;
    if (o === q.answer) btn.classList.add("correct");
    else if (i === optIdx) btn.classList.add("wrong");
  });
  showQuizFeedback(isRight, q.answer, q.hint);
};

window.submitTypeAnswer = () => {
  const qz = APP.quiz;
  if (!qz || qz.answered) return;
  const inp = document.getElementById("q-type-input");
  if (!inp) return;
  const norm = (s) => String(s || "").trim().replace(/\s+/g, " ");
  const val = norm(inp.value);
  const q = qz.questions[qz.idx];
  const valid = [q.answer, ...(q.alt_answers || [])].map(norm);
  qz.answered = true;
  const isRight = valid.includes(val);
  if (isRight) qz.score += 1;
  else recordMistake(q);
  showQuizFeedback(isRight, q.answer, q.hint);
};

window.pickMatchLeft = (id) => {
  const ms = APP.quiz?.matchState;
  if (!ms || ms.matchedIds.includes(id)) return;
  ms.selLeft = id;
  renderQuizStep();
};

window.pickMatchRight = (id) => {
  const qz = APP.quiz;
  const ms = qz?.matchState;
  if (!ms || ms.selLeft === null || ms.matchedIds.includes(id)) return;
  if (ms.selLeft === id) {
    ms.matchedIds.push(id);
    ms.selLeft = null;
    if (ms.matchedIds.length === ms.lefts.length) {
      qz.score += 1;
      qz.answered = true;
      renderQuizStep();
      showQuizFeedback(true, "", "توصيل مثالي 100%!");
      return;
    }
    renderQuizStep();
  } else {
    showToast("❌ حاول مطابقة الزوج الصحيح!");
    ms.selLeft = null;
    renderQuizStep();
  }
};

window.nextQuizQuestion = () => {
  APP.quiz.idx += 1;
  APP.quiz.answered = false;
  APP.quiz.matchState = null;
  renderQuizStep();
};

function renderQuizFinish(body) {
  const qz = APP.quiz;
  const total = qz.questions.length;
  const pct = Math.round((qz.score / Math.max(1, total)) * 100);
  const xp = qz.score * 15 + (pct >= 70 ? 25 : 10);
  addXp(xp);

  if (qz.mode === "day") {
    const prev = APP.state.day_scores[qz.key];
    APP.state.day_scores[qz.key] = { best: Math.max(prev?.best || 0, qz.score), total };
    if (pct >= 70 && !APP.state.completed_days.includes(Number(qz.key))) {
      APP.state.completed_days.push(Number(qz.key));
      APP.state.completed_days.sort((a, b) => a - b);
    }
  } else if (qz.mode === "section") {
    const prev = APP.state.section_scores[qz.key];
    APP.state.section_scores[qz.key] = { best: Math.max(prev?.best || 0, qz.score), total };
  }
  saveState();
  updateBadges();

  body.innerHTML = `
    <div style="text-align:center; padding:16px 0; display:flex; flex-direction:column; align-items:center; gap:12px;">
      <div style="font-size:3.2rem;">${pct >= 80 ? "🏆" : pct >= 60 ? "👏" : "💪"}</div>
      <h3>انتهى الاختبار: ${esc(qz.title)}</h3>
      <div style="font-size:2rem; font-weight:900; color:#7dd3fc;">${qz.score} / ${total} (${pct}%)</div>
      <div class="tag tag-easy" style="font-size:0.95rem; padding:6px 14px;">⚡ ربحت +${xp} XP!</div>
      <button class="btn btn-primary" onclick="closeQuiz()">العودة للأكاديمية</button>
    </div>
  `;
}

async function bootstrap() {
  APP.state = loadState();
  document.querySelectorAll("#main-nav .nav-item").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });
  try {
    const res = await fetch("/data/curriculum.json");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    APP.data = await res.json();
    updateBadges();
    render();
  } catch (err) {
    console.error(err);
    document.getElementById("view-root").innerHTML = `<div class="card">تعذر تحميل منهج بايثون. يرجى تحديث الصفحة.</div>`;
  }
}

window.addEventListener("DOMContentLoaded", bootstrap);
