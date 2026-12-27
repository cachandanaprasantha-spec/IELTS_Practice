const state = {
  models: [],
  content: null,
  speaking: {
    part: "part1", // part1 | part2 | part3
    topic: null,
    qIndex: 0,
    history: [],
    qaPairs: [],
    recognition: null,
    isRecording: false,
    recStartMs: null,
    totalSpokenMs: 0,
    timerInterval: null,
  },
  grammar: {
    filtered: [],
    idx: 0,
    answered: false,
    score: 0,
    attempts: 0,
  },
  writing: {
    timerInterval: null,
    secondsLeft: 2400,
  },
  listening: {
    filtered: [],
  },
  guide: {
    activeId: null,
    expanded: false,
    query: "",
  },
};

const $ = (id) => document.getElementById(id);

function esc(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function activeModel() {
  return $("model-select").value || "llama3.1:8b";
}

function speakText(text, pitch = 1.0, rate = 1.0, onEnd = null) {
  if (!("speechSynthesis" in window)) {
    if (onEnd) onEnd();
    return;
  }
  const u = new SpeechSynthesisUtterance(text);
  u.lang = "en-GB";
  u.pitch = pitch;
  u.rate = rate;
  if (onEnd) u.onend = onEnd;
  window.speechSynthesis.speak(u);
}

// ==================== INITIALIZATION & TABS ====================
async function init() {
  document.querySelectorAll("#main-tabs .tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#main-tabs .tab").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      $(`tab-${btn.dataset.tab}`).classList.add("active");
      if (btn.dataset.tab === "progress") loadProgress();
    });
  });

  await Promise.all([loadModels(), loadContent()]);
  setupSpeakingEvents();
  setupGrammarEvents();
  setupWritingEvents();
  setupReadingEvents();
  setupListeningEvents();
  setupGuideEvents();
  renderGuideNav();
  $("btn-refresh-progress").addEventListener("click", loadProgress);
}

async function loadModels() {
  const pill = $("ollama-status");
  const sel = $("model-select");
  try {
    const res = await fetch("/api/models");
    const data = await res.json();
    if (data.online && data.models.length > 0) {
      pill.textContent = "Ollama: Online";
      pill.className = "status-pill status-online";
      sel.innerHTML = data.models.map((m) => `<option value="${esc(m)}">${esc(m)}</option>`).join("");
    } else {
      pill.textContent = "Ollama: Offline";
      pill.className = "status-pill status-offline";
      sel.innerHTML = `<option value="llama3.1:8b">llama3.1:8b (offline)</option>`;
    }
  } catch {
    pill.textContent = "Ollama: Error";
    pill.className = "status-pill status-offline";
  }
}

async function loadContent() {
  const res = await fetch("/api/content");
  state.content = await res.json();
  populateSpeakingTopics();
  populateGrammarTopics();
  populateWritingPrompts();
  populateReadingPassages();
  populateListeningScripts();
}

// ==================== 1. SPEAKING STUDIO ====================
function populateSpeakingTopics() {
  const sel = $("speaking-topic-select");
  const partKey = state.speaking.part === "part1" ? "part1" : "part2";
  const list = state.content.speaking[partKey] || [];
  sel.innerHTML = list.map((t, i) => `<option value="${i}">${esc(t.title)}</option>`).join("");
  if (list.length > 0) startSpeakingSession(list[0]);
}

function setupSpeakingEvents() {
  document.querySelectorAll("#speaking-part-group .seg").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#speaking-part-group .seg").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.speaking.part = btn.dataset.part;
      populateSpeakingTopics();
    });
  });

  $("speaking-topic-select").addEventListener("change", (e) => {
    const partKey = state.speaking.part === "part1" ? "part1" : "part2";
    const item = state.content.speaking[partKey][Number(e.target.value)];
    if (item) startSpeakingSession(item);
  });

  $("chk-beginner-hints").addEventListener("change", (e) => {
    $("beginner-hints-box").classList.toggle("hidden", !e.target.checked);
  });

  $("btn-restart-speaking").addEventListener("click", () => {
    if (state.speaking.topic) startSpeakingSession(state.speaking.topic);
  });

  $("btn-gen-speaking").addEventListener("click", async () => {
    const btn = $("btn-gen-speaking");
    btn.disabled = true;
    btn.textContent = "Generating...";
    try {
      const pKey = state.speaking.part === "part1" ? "part1" : "part2";
      const res = await fetch("/api/speaking/generate-topic", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          model: activeModel(),
          part: pKey,
          interest: $("ai-topic-interest").value,
        }),
      });
      const topic = await res.json();
      if (topic && topic.title) {
        state.content.speaking[pKey].unshift(topic);
        const sel = $("speaking-topic-select");
        sel.innerHTML = state.content.speaking[pKey].map((t, i) => `<option value="${i}">${esc(t.title)}</option>`).join("");
        sel.value = "0";
        startSpeakingSession(topic);
      }
    } catch (err) {
      alert("Ollama topic generation failed: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "✨ AI Topic (Ollama)";
    }
  });

  $("btn-send-speaking").addEventListener("click", submitSpeakingAnswer);
  $("speaking-input").addEventListener("input", updateLiveSpeechStats);
  $("btn-replay-question").addEventListener("click", () => {
    const lastExaminer = [...state.speaking.history].reverse().find((m) => m.role === "assistant");
    if (lastExaminer) {
      window.speechSynthesis.cancel();
      speakText(lastExaminer.content);
    }
  });
  $("btn-evaluate-speaking").addEventListener("click", evaluateSpeaking);
  $("btn-mic-toggle").addEventListener("click", toggleMicrophone);
  $("btn-p2-prep").addEventListener("click", () => startPart2Timer(60, "Prep time finished — click 2:00 Speak and begin!"));
  $("btn-p2-talk").addEventListener("click", () => startPart2Timer(120, "2 minutes completed!"));
}

function startSpeakingSession(topic) {
  stopRecordingIfActive();
  clearInterval(state.speaking.timerInterval);
  window.speechSynthesis?.cancel();

  state.speaking.topic = topic;
  state.speaking.qIndex = 0;
  state.speaking.history = [];
  state.speaking.qaPairs = [];
  state.speaking.totalSpokenMs = 0;

  $("speaking-input").value = "";
  $("speaking-eval-box").classList.add("hidden");
  $("speaking-eval-box").innerHTML = "";
  $("speaking-topic-heading").textContent = topic.title || "IELTS Speaking";
  $("speaking-hints-list").innerHTML = (topic.beginner_hints || ["Speak naturally and support your opinion with 1 concrete example."])
    .map((h) => `<li>${esc(h)}</li>`).join("");
  updateLiveSpeechStats();

  const isPart2 = state.speaking.part === "part2";
  $("part2-cue-box").classList.toggle("hidden", !isPart2);

  let firstQ = "";
  if (state.speaking.part === "part1") {
    firstQ = (topic.questions && topic.questions[0]) || "Tell me a bit about your daily routine.";
    $("speaking-badge").textContent = "PART 1 • QUESTION 1";
  } else if (state.speaking.part === "part2") {
    $("p2-cue-prompt").textContent = topic.cue_card || topic.title;
    $("p2-cue-bullets").innerHTML = (topic.bullets || []).map((b) => `<li>${esc(b)}</li>`).join("");
    $("p2-notes").value = "";
    $("p2-timer-display").textContent = "01:00";
    firstQ = `Please take one minute to prepare if you wish, then speak for 1–2 minutes: ${topic.cue_card || topic.title}`;
    $("speaking-badge").textContent = "PART 2 • LONG TURN CUE CARD";
  } else {
    firstQ = (topic.part3_followups && topic.part3_followups[0]) || `Let's discuss broader social aspects of ${topic.title}. Why does this topic matter today?`;
    $("speaking-badge").textContent = "PART 3 • ABSTRACT DISCUSSION";
  }

  $("speaking-chat-log").innerHTML = "";
  pushChatMessage("assistant", firstQ);
  if ($("chk-auto-speak").checked) speakText(firstQ);
}

function pushChatMessage(role, content) {
  state.speaking.history.push({ role, content });
  const log = $("speaking-chat-log");
  const div = document.createElement("div");
  div.className = `msg ${role === "assistant" ? "msg-examiner" : "msg-candidate"}`;
  div.innerHTML = `<div class="msg-role">${role === "assistant" ? "IELTS Examiner" : "You (Candidate)"}</div><div>${esc(content)}</div>`;
  log.appendChild(div);
  log.scrollTop = log.scrollHeight;
}

function startPart2Timer(seconds, doneMsg) {
  clearInterval(state.speaking.timerInterval);
  let left = seconds;
  const render = () => {
    const m = String(Math.floor(left / 60)).padStart(2, "0");
    const s = String(left % 60).padStart(2, "0");
    $("p2-timer-display").textContent = `${m}:${s}`;
  };
  render();
  state.speaking.timerInterval = setInterval(() => {
    left--;
    render();
    if (left <= 0) {
      clearInterval(state.speaking.timerInterval);
      $("mic-status").textContent = doneMsg;
      if ($("chk-auto-speak").checked) speakText(doneMsg);
    }
  }, 1000);
}

function toggleMicrophone() {
  if (state.speaking.isRecording) {
    stopRecordingIfActive();
    return;
  }
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRec) {
    $("mic-status").textContent = "SpeechRecognition not supported in this browser — please type your answer below.";
    return;
  }
  const rec = new SpeechRec();
  rec.lang = "en-US";
  rec.continuous = true;
  rec.interimResults = true;
  const baseText = $("speaking-input").value.trim();

  rec.onstart = () => {
    state.speaking.isRecording = true;
    state.speaking.recStartMs = Date.now();
    $("btn-mic-toggle").classList.add("recording");
    $("btn-mic-toggle").textContent = "⏹ Stop Mic";
    $("mic-status").textContent = "Listening... speak clearly into your microphone.";
  };

  rec.onresult = (event) => {
    let transcript = "";
    for (let i = 0; i < event.results.length; i++) {
      transcript += event.results[i][0].transcript + " ";
    }
    $("speaking-input").value = (baseText ? baseText + " " : "") + transcript.trim();
    updateLiveSpeechStats();
  };

  rec.onerror = (event) => {
    $("mic-status").textContent = `Mic issue (${event.error}) — you can type freely anytime.`;
    stopRecordingIfActive();
  };

  rec.onend = () => {
    if (state.speaking.isRecording) stopRecordingIfActive();
  };

  state.speaking.recognition = rec;
  rec.start();
}

function stopRecordingIfActive() {
  if (state.speaking.recStartMs) {
    state.speaking.totalSpokenMs += Date.now() - state.speaking.recStartMs;
    state.speaking.recStartMs = null;
  }
  state.speaking.isRecording = false;
  if (state.speaking.recognition) {
    try { state.speaking.recognition.stop(); } catch {}
    state.speaking.recognition = null;
  }
  $("btn-mic-toggle").classList.remove("recording");
  $("btn-mic-toggle").textContent = "🎙️ Start Speaking (Mic)";
  updateLiveSpeechStats();
}

function countFillers(text) {
  const matches = text.toLowerCase().match(/\b(um+|uh+|er+|ah+|like|basically|actually)\b/g);
  return matches ? matches.length : 0;
}

function updateLiveSpeechStats() {
  const current = $("speaking-input").value.trim();
  const allCandidateText = [
    ...state.speaking.qaPairs.map((q) => q.answer),
    current,
  ].filter(Boolean).join(" ");
  const words = allCandidateText ? allCandidateText.trim().split(/\s+/).length : 0;
  const mins = Math.max(0.25, state.speaking.totalSpokenMs / 60000);
  const wpm = state.speaking.totalSpokenMs > 2000 ? Math.round(words / mins) : (words > 0 ? "~120" : 0);
  $("stat-words").textContent = words;
  $("stat-wpm").textContent = wpm;
  $("stat-fillers").textContent = countFillers(allCandidateText);
}

async function submitSpeakingAnswer() {
  stopRecordingIfActive();
  const answer = $("speaking-input").value.trim();
  if (!answer) return;

  const lastExaminer = [...state.speaking.history].reverse().find((m) => m.role === "assistant");
  state.speaking.qaPairs.push({ question: lastExaminer ? lastExaminer.content : "", answer });
  pushChatMessage("user", answer);
  $("speaking-input").value = "";
  updateLiveSpeechStats();

  state.speaking.qIndex++;
  const topic = state.speaking.topic;
  let nextScripted = null;
  if (state.speaking.part === "part1" && topic.questions && state.speaking.qIndex < topic.questions.length) {
    nextScripted = topic.questions[state.speaking.qIndex];
    $("speaking-badge").textContent = `PART 1 • QUESTION ${state.speaking.qIndex + 1}`;
  } else if (state.speaking.part === "part2") {
    nextScripted = (topic.part3_followups && topic.part3_followups[state.speaking.qIndex - 1]) || null;
    $("speaking-badge").textContent = `PART 2/3 FOLLOW-UP ${state.speaking.qIndex}`;
  } else if (state.speaking.part === "part3" && topic.part3_followups && state.speaking.qIndex < topic.part3_followups.length) {
    nextScripted = topic.part3_followups[state.speaking.qIndex];
    $("speaking-badge").textContent = `PART 3 • QUESTION ${state.speaking.qIndex + 1}`;
  }

  const sendBtn = $("btn-send-speaking");
  sendBtn.disabled = true;
  sendBtn.textContent = "Examiner thinking...";
  try {
    const res = await fetch("/api/speaking/reply", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: activeModel(),
        part: state.speaking.part.toUpperCase(),
        topic_title: topic.title,
        history: state.speaking.history.slice(-6),
        user_answer: answer,
        next_question: nextScripted,
      }),
    });
    const data = await res.json();
    const reply = data.reply || nextScripted || "Thank you. Could you elaborate on one real-world example of that?";
    pushChatMessage("assistant", reply);
    if ($("chk-auto-speak").checked) speakText(reply);
  } catch (err) {
    const fallback = nextScripted || "Thank you! Feel free to click 'Finish & Band Score' for detailed feedback.";
    pushChatMessage("assistant", fallback);
  } finally {
    sendBtn.disabled = false;
    sendBtn.textContent = "Send Answer →";
  }
}

async function evaluateSpeaking() {
  stopRecordingIfActive();
  const pending = $("speaking-input").value.trim();
  if (pending) {
    const lastExaminer = [...state.speaking.history].reverse().find((m) => m.role === "assistant");
    state.speaking.qaPairs.push({ question: lastExaminer ? lastExaminer.content : "", answer: pending });
    pushChatMessage("user", pending);
    $("speaking-input").value = "";
  }
  if (state.speaking.qaPairs.length === 0) {
    alert("Please record or type at least one spoken answer first!");
    return;
  }

  const btn = $("btn-evaluate-speaking");
  const box = $("speaking-eval-box");
  btn.disabled = true;
  btn.textContent = "Scoring with Ollama...";
  box.classList.remove("hidden");
  box.innerHTML = "<p>Analyzing fluency, grammar traps (01–09), and vocabulary with local Ollama...</p>";

  try {
    const res = await fetch("/api/speaking/evaluate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: activeModel(),
        part: state.speaking.part.toUpperCase(),
        topic_title: state.speaking.topic?.title || "Speaking",
        qa_pairs: state.speaking.qaPairs,
        speech_stats: {
          wordCount: Number($("stat-words").textContent) || 0,
          wpm: Number($("stat-wpm").textContent) || 0,
          fillerCount: Number($("stat-fillers").textContent) || 0,
        },
      }),
    });
    const r = await res.json();
    const fixes = (r.grammar_fixes || []).map(
      (f) => `<div class="fix-row"><strong>Original:</strong> ${esc(f.original)}<br><strong style="color:#34d399">Band 8 Fix:</strong> ${esc(f.corrected)}<br><small style="color:#94a3b8">${esc(f.rule)}</small></div>`
    ).join("") || "<p>No major grammar slips detected.</p>";

    box.innerHTML = `
      <h3 style="margin:0 0 10px 0;color:#34d399;">IELTS Speaking Assessment</h3>
      <div class="band-grid">
        <div class="band-pill"><strong>${esc(r.overall_band ?? "-")}</strong><span>Overall Band</span></div>
        <div class="band-pill"><strong>${esc(r.fluency_coherence ?? "-")}</strong><span>Fluency</span></div>
        <div class="band-pill"><strong>${esc(r.lexical_resource ?? "-")}</strong><span>Vocabulary</span></div>
        <div class="band-pill"><strong>${esc(r.grammatical_range ?? "-")}</strong><span>Grammar</span></div>
        <div class="band-pill"><strong>${esc(r.pronunciation_clarity ?? "-")}</strong><span>Delivery Clarity*</span></div>
      </div>
      <p class="tiny-note" style="margin-bottom:10px;">*Delivery clarity reflects pace, hesitations, and self-corrections in transcript.</p>
      <strong>Strengths:</strong>
      <ul>${(r.strengths || []).map((s) => `<li>${esc(s)}</li>`).join("")}</ul>
      <strong>Grammar &amp; Phrasing Fixes:</strong>
      ${fixes}
      <strong>Band 8.0 Spoken Model Rewrite:</strong>
      <div class="rewrite-box">${esc(r.band8_rewrite || "")}</div>
      <strong>3 Useful Speaking Phrases for Next Time:</strong>
      <ul>${(r.useful_phrases || []).map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
    `;
  } catch (err) {
    box.innerHTML = `<p style="color:#f87171;">Evaluation error: ${esc(err.message)}</p>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "🎯 Finish & Band Score";
  }
}

// ==================== 2. GRAMMAR LESSONS & DRILLS ====================
function populateGrammarTopics() {
  const topics = [...new Set(state.content.grammar.map((g) => g.topic))];
  const sel = $("grammar-topic-filter");
  sel.innerHTML = `<option value="ALL">All Modules (01–09)</option>` + topics.map((t) => `<option value="${esc(t)}">${esc(t)}</option>`).join("");
  filterGrammar();
}

function renderGrammarLesson(topicKey) {
  const box = $("grammar-lesson-box");
  const lessons = state.content.grammar_lessons || {};
  const keys = Object.keys(lessons);
  const chosenKey = topicKey === "ALL" ? keys[0] : (lessons[topicKey] ? topicKey : keys[0]);
  const lesson = lessons[chosenKey];
  if (!lesson) {
    box.classList.add("hidden");
    return;
  }
  const introNote = topicKey === "ALL"
    ? `<small style="color:#94a3b8;">Showing quick reference for <strong>${esc(chosenKey)}</strong> (select a specific module from the dropdown to switch lesson sheet)</small><br>`
    : "";
  box.innerHTML = `
    ${introNote}
    <strong style="color:#38bdf8;">📘 Module Rule — ${esc(chosenKey)}:</strong> ${esc(lesson.rule)}
    <div class="lesson-grid">
      <div class="lesson-subcard">
        <h4>Common Traps (Band 5 &rarr; Band 8)</h4>
        <ul>${lesson.traps.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>
      </div>
      <div class="lesson-subcard">
        <h4>Real IELTS Patterns</h4>
        <ul>${lesson.patterns.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
      </div>
    </div>
  `;
}

function setupGrammarEvents() {
  $("grammar-topic-filter").addEventListener("change", filterGrammar);
  $("btn-toggle-lesson").addEventListener("click", () => {
    $("grammar-lesson-box").classList.toggle("hidden");
  });
  $("btn-ai-grammar").addEventListener("click", async () => {
    const btn = $("btn-ai-grammar");
    btn.disabled = true;
    btn.textContent = "Generating...";
    const selTopic = $("grammar-topic-filter").value === "ALL" ? "07 - Articles" : $("grammar-topic-filter").value;
    try {
      const res = await fetch("/api/grammar/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model: activeModel(), topic: selTopic }),
      });
      const drill = await res.json();
      if (drill && drill.q && Array.isArray(drill.options)) {
        state.grammar.filtered.unshift(drill);
        state.grammar.idx = 0;
        $("grammar-module-count").textContent = `${state.grammar.filtered.length} Drills Active`;
        renderGrammarQuestion();
      }
    } catch (err) {
      alert("AI drill generation failed: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "✨ Generate New AI Drill";
    }
  });
}

function filterGrammar() {
  const t = $("grammar-topic-filter").value;
  state.grammar.filtered = t === "ALL"
    ? [...state.content.grammar]
    : state.content.grammar.filter((g) => g.topic === t);
  state.grammar.idx = 0;
  $("grammar-module-count").textContent = `${state.grammar.filtered.length} Drills Loaded`;
  renderGrammarLesson(t);
  renderGrammarQuestion();
}

function renderGrammarQuestion() {
  const card = $("grammar-card");
  const item = state.grammar.filtered[state.grammar.idx];
  if (!item) {
    card.innerHTML = "<p>No questions for this filter.</p>";
    return;
  }
  state.grammar.answered = false;
  card.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;">
      <span class="badge-blue">${esc(item.topic)}</span>
      <small style="color:#94a3b8;">Question ${state.grammar.idx + 1} of ${state.grammar.filtered.length}</small>
    </div>
    <p style="font-size:15.5px;font-weight:600;margin:12px 0;">${esc(item.q)}</p>
    <div class="opt-list">
      ${item.options.map((o) => `<button class="opt-btn" data-val="${esc(o)}">${esc(o)}</button>`).join("")}
    </div>
    <div id="grammar-feedback" class="hidden"></div>
    <div style="margin-top:10px;display:flex;justify-content:flex-end;">
      <button id="btn-next-grammar" class="btn btn-primary hidden">Next Question &rarr;</button>
    </div>
  `;

  card.querySelectorAll(".opt-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      if (state.grammar.answered) return;
      state.grammar.answered = true;
      const chosen = btn.dataset.val;
      const ok = chosen === item.ans;
      state.grammar.attempts++;
      if (ok) state.grammar.score++;
      $("grammar-session-score").textContent = `Session Score: ${state.grammar.score} / ${state.grammar.attempts}`;

      btn.classList.add(ok ? "correct" : "wrong");
      card.querySelectorAll(".opt-btn").forEach((b) => {
        if (b.dataset.val === item.ans) b.classList.add("correct");
      });
      const fb = $("grammar-feedback");
      fb.classList.remove("hidden");
      fb.innerHTML = `<div class="rewrite-box" style="border-color:${ok ? "#10b981" : "#ef4444"}">
        <strong>${ok ? "✓ Correct!" : `× Incorrect — Answer: ${esc(item.ans)}`}</strong><br>${esc(item.exp)}
      </div>`;
      $("btn-next-grammar").classList.remove("hidden");
      fetch("/api/grammar/answer", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic: item.topic, is_correct: ok }),
      });
    });
  });

  $("btn-next-grammar").addEventListener("click", () => {
    state.grammar.idx = (state.grammar.idx + 1) % state.grammar.filtered.length;
    renderGrammarQuestion();
  });
}

// ==================== 3. WRITING LAB ====================
function populateWritingPrompts() {
  const sel = $("writing-prompt-select");
  sel.innerHTML = state.content.writing.map((w, i) => `<option value="${i}">${esc(w.type)}</option>`).join("");
  showWritingPrompt(0);
}

function showWritingPrompt(idx) {
  const w = state.content.writing[idx];
  $("writing-prompt-box").innerHTML = `<strong>${esc(w.type)}:</strong> ${esc(w.prompt)}`;
  $("writing-hints-box").innerHTML = `<h4>Band 8 Structure &amp; Grammar Tips</h4><p style="margin:0;font-size:13px;">${esc(w.hints || "Aim for clear overview/thesis, 2 cohesive body paragraphs, and formal vocabulary.")}</p>`;
  $("writing-min-target").textContent = `Minimum: ${w.min_words} words`;
  state.writing.secondsLeft = w.minutes * 60;
  clearInterval(state.writing.timerInterval);
  $("writing-timer-display").textContent = `${String(w.minutes).padStart(2, "0")}:00`;
}

async function generateWritingPrompt(taskKind, btn) {
  btn.disabled = true;
  const orig = btn.textContent;
  btn.textContent = "Generating...";
  try {
    const res = await fetch("/api/writing/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ model: activeModel(), task_kind: taskKind }),
    });
    const item = await res.json();
    if (item && item.prompt) {
      state.content.writing.unshift(item);
      populateWritingPrompts();
      $("writing-prompt-select").value = "0";
      showWritingPrompt(0);
    }
  } catch (err) {
    alert("Writing generation failed: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = orig;
  }
}

function setupWritingEvents() {
  $("writing-prompt-select").addEventListener("change", (e) => showWritingPrompt(Number(e.target.value)));
  $("btn-toggle-whints").addEventListener("click", () => $("writing-hints-box").classList.toggle("hidden"));
  $("btn-ai-writing-t1").addEventListener("click", (e) => generateWritingPrompt("Task 1", e.target));
  $("btn-ai-writing-t2").addEventListener("click", (e) => generateWritingPrompt("Task 2", e.target));
  $("writing-textarea").addEventListener("input", () => {
    const txt = $("writing-textarea").value.trim();
    const wc = txt ? txt.split(/\s+/).length : 0;
    $("writing-word-count").textContent = `Words: ${wc}`;
  });
  $("btn-writing-timer").addEventListener("click", () => {
    clearInterval(state.writing.timerInterval);
    state.writing.timerInterval = setInterval(() => {
      state.writing.secondsLeft = Math.max(0, state.writing.secondsLeft - 1);
      const m = String(Math.floor(state.writing.secondsLeft / 60)).padStart(2, "0");
      const s = String(state.writing.secondsLeft % 60).padStart(2, "0");
      $("writing-timer-display").textContent = `${m}:${s}`;
      if (state.writing.secondsLeft <= 0) clearInterval(state.writing.timerInterval);
    }, 1000);
  });
  $("btn-eval-writing").addEventListener("click", async () => {
    const essay = $("writing-textarea").value.trim();
    if (essay.split(/\s+/).length < 25) {
      alert("Write at least 25 words to evaluate.");
      return;
    }
    const w = state.content.writing[Number($("writing-prompt-select").value)];
    const btn = $("btn-eval-writing");
    const box = $("writing-eval-box");
    btn.disabled = true;
    btn.textContent = "Grading...";
    box.classList.remove("hidden");
    box.innerHTML = "<p>Evaluating Task Achievement, Coherence, Lexical Resource &amp; Grammar...</p>";
    try {
      const res = await fetch("/api/writing/evaluate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model: activeModel(), task_type: w.type, prompt: w.prompt, essay }),
      });
      const r = await res.json();
      box.innerHTML = `
        <div class="band-grid">
          <div class="band-pill"><strong>${esc(r.overall_band ?? "-")}</strong><span>Overall</span></div>
          <div class="band-pill"><strong>${esc(r.task_achievement ?? "-")}</strong><span>Task Score</span></div>
          <div class="band-pill"><strong>${esc(r.coherence_cohesion ?? "-")}</strong><span>Cohesion</span></div>
          <div class="band-pill"><strong>${esc(r.lexical_resource ?? "-")}</strong><span>Lexical</span></div>
          <div class="band-pill"><strong>${esc(r.grammatical_range ?? "-")}</strong><span>Grammar</span></div>
        </div>
        <p>${esc(r.word_count_note || "")}</p>
        ${(r.top_errors || []).map((e) => `<div class="fix-row"><span style="color:#f87171">&times; ${esc(e.wrong)}</span> &rarr; <span style="color:#34d399">&check; ${esc(e.right)}</span><br><small>${esc(e.why)}</small></div>`).join("")}
        <strong>Band 8 Sample Paragraph Rewrite:</strong>
        <div class="rewrite-box">${esc(r.band8_sample_paragraph || "")}</div>
        <p><strong>Next Focus:</strong> ${esc(r.next_focus || "")}</p>
      `;
    } catch (err) {
      box.innerHTML = `<p style="color:#f87171">Error: ${esc(err.message)}</p>`;
    } finally {
      btn.disabled = false;
      btn.textContent = "🎯 Grade Essay with Ollama";
    }
  });
}

// ==================== 4. READING ====================
function populateReadingPassages() {
  const sel = $("reading-select");
  sel.innerHTML = state.content.reading.map((r, i) => `<option value="${i}">${esc(r.title)}</option>`).join("");
  renderReading(0);
}
function setupReadingEvents() {
  $("reading-select").addEventListener("change", (e) => renderReading(Number(e.target.value)));
  $("btn-ai-reading").addEventListener("click", async () => {
    const btn = $("btn-ai-reading");
    btn.disabled = true;
    btn.textContent = "Generating...";
    try {
      const res = await fetch("/api/reading/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model: activeModel(), topic: $("ai-reading-topic").value }),
      });
      const item = await res.json();
      if (item && item.passage && Array.isArray(item.questions)) {
        state.content.reading.unshift(item);
        populateReadingPassages();
        $("reading-select").value = "0";
        renderReading(0);
      }
    } catch (err) {
      alert("Reading generation failed: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "✨ AI Passage (Ollama)";
    }
  });
}
function renderReading(idx) {
  const item = state.content.reading[idx];
  $("reading-passage-box").innerHTML = `<h3>${esc(item.title)}</h3>` + item.passage.split("\n\n").map((p) => `<p>${esc(p)}</p>`).join("");
  const qBox = $("reading-questions-box");
  qBox.innerHTML = item.questions.map((q, qi) => `
    <div class="q-block">
      <strong>${qi + 1}. ${esc(q.q)}</strong>
      ${q.options.map((o) => `<label><input type="radio" name="${esc(q.id)}" value="${esc(o)}"> ${esc(o)}</label>`).join("")}
      <div id="r-exp-${esc(q.id)}" class="tiny-note"></div>
    </div>
  `).join("") + `<div style="display:flex;align-items:center;gap:12px;"><button id="btn-check-reading" class="btn btn-accent">Check Reading Answers</button><strong id="reading-score-out"></strong></div>`;

  $("btn-check-reading").addEventListener("click", () => {
    let score = 0;
    item.questions.forEach((q) => {
      const checked = qBox.querySelector(`input[name="${q.id}"]:checked`);
      const val = checked ? checked.value : "";
      const ok = val === q.ans;
      if (ok) score++;
      $(`r-exp-${q.id}`).innerHTML = `<span style="color:${ok ? "#34d399" : "#f87171"}">${ok ? "✓ Correct" : `× Answer: ${esc(q.ans)}`}</span> — ${esc(q.exp)}`;
    });
    $("reading-score-out").textContent = `Score: ${score} / ${item.questions.length}`;
    fetch("/api/quiz/save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ module: "reading", topic: item.title, score, max_score: item.questions.length }),
    });
  });
}

// ==================== 5. LISTENING DISTRACTOR LAB ====================
function populateListeningScripts() {
  const partFilter = $("listening-part-filter").value || "ALL";
  state.listening.filtered = partFilter === "ALL"
    ? [...state.content.listening]
    : state.content.listening.filter((l) => (l.part || "") === partFilter);
  const sel = $("listening-select");
  sel.innerHTML = state.listening.filtered.map((l, i) => `<option value="${i}">${esc(l.title)}</option>`).join("");
  if (state.listening.filtered.length > 0) renderListening(0);
}
function setupListeningEvents() {
  $("listening-part-filter").addEventListener("change", populateListeningScripts);
  $("listening-select").addEventListener("change", (e) => renderListening(Number(e.target.value)));
  $("btn-play-listening").addEventListener("click", playListeningDialogue);
  $("btn-stop-listening").addEventListener("click", () => window.speechSynthesis?.cancel());
  $("btn-ai-listening").addEventListener("click", async () => {
    const btn = $("btn-ai-listening");
    btn.disabled = true;
    btn.textContent = "Generating...";
    try {
      const res = await fetch("/api/listening/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model: activeModel(), topic: "" }),
      });
      const item = await res.json();
      if (item && Array.isArray(item.lines) && Array.isArray(item.questions)) {
        item.part = "Part 1";
        state.content.listening.unshift(item);
        $("listening-part-filter").value = "ALL";
        populateListeningScripts();
        $("listening-select").value = "0";
        renderListening(0);
      }
    } catch (err) {
      alert("Listening generation failed: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "✨ AI Dialogue";
    }
  });
}
function renderListening(idx) {
  window.speechSynthesis?.cancel();
  const item = state.listening.filtered[idx];
  if (!item) return;
  $("listening-transcript-box").classList.add("hidden");
  const qBox = $("listening-questions-box");
  qBox.innerHTML = item.questions.map((q, qi) => `
    <div class="q-block">
      <strong>${qi + 1}. ${esc(q.q)}</strong>
      ${q.options.map((o) => `<label><input type="radio" name="${esc(q.id)}" value="${esc(o)}"> ${esc(o)}</label>`).join("")}
      <div id="l-exp-${esc(q.id)}" class="tiny-note"></div>
    </div>
  `).join("") + `<div style="display:flex;align-items:center;gap:12px;"><button id="btn-check-listening" class="btn btn-accent">Check Listening Answers &amp; Reveal Script</button><strong id="listening-score-out"></strong></div>`;

  $("btn-check-listening").addEventListener("click", () => {
    let score = 0;
    item.questions.forEach((q) => {
      const checked = qBox.querySelector(`input[name="${q.id}"]:checked`);
      const ok = checked && checked.value === q.ans;
      if (ok) score++;
      $(`l-exp-${q.id}`).innerHTML = `<span style="color:${ok ? "#34d399" : "#f87171"}">${ok ? "✓ Correct" : `× Answer: ${esc(q.ans)}`}</span> — ${esc(q.exp)}`;
    });
    $("listening-score-out").textContent = `Score: ${score} / ${item.questions.length}`;
    const tBox = $("listening-transcript-box");
    tBox.classList.remove("hidden");
    tBox.innerHTML = "<strong>Audio Transcript (Notice the Distractor Interjections!):</strong><br><br>" +
      item.lines.map((ln) => `<p style="margin:4px 0;"><strong>Speaker ${esc(ln.speaker)}:</strong> ${esc(ln.text)}</p>`).join("");
    fetch("/api/quiz/save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ module: "listening", topic: item.title, score, max_score: item.questions.length }),
    });
  });
}

function playListeningDialogue() {
  if (!("speechSynthesis" in window)) {
    alert("Text-to-speech not supported in this browser.");
    return;
  }
  window.speechSynthesis.cancel();
  const item = state.listening.filtered[Number($("listening-select").value)];
  if (!item) return;
  const speed = Number($("listening-speed").value) || 0.98;
  $("listening-status").textContent = `Playing audio dialogue at ${speed}x... listen closely for self-correction traps!`;
  let i = 0;
  function nextLine() {
    if (i >= item.lines.length) {
      $("listening-status").textContent = "Audio finished — select your answers below!";
      return;
    }
    const ln = item.lines[i++];
    const pitch = ln.voice === "female" ? 1.18 : 0.85;
    speakText(ln.text, pitch, speed, nextLine);
  }
  nextLine();
}

// ==================== 6. PROGRESS DASHBOARD ====================
async function loadProgress() {
  const res = await fetch("/api/progress");
  const d = await res.json();
  $("progress-kpis").innerHTML = `
    <div class="kpi-card"><strong>${d.total_sessions}</strong><span>Completed Sessions</span></div>
    <div class="kpi-card"><strong>${d.speaking_avg_band ?? "—"}</strong><span>Avg Speaking Band</span></div>
    <div class="kpi-card"><strong>${d.writing_avg_band ?? "—"}</strong><span>Avg Writing Band</span></div>
  `;
  $("grammar-progress-bars").innerHTML = d.grammar_stats.length
    ? d.grammar_stats.map((g) => {
        const pct = g.attempts ? Math.round((g.correct / g.attempts) * 100) : 0;
        return `<div class="bar-row"><div>${esc(g.topic)} — <strong>${pct}%</strong> (${g.correct}/${g.attempts})</div><div class="bar-track"><div class="bar-fill" style="width:${pct}%"></div></div></div>`;
      }).join("")
    : "<p class='tiny-note'>No grammar drills completed yet.</p>";

  $("recent-sessions-list").innerHTML = d.recent_sessions.length
    ? d.recent_sessions.map((s) => {
        const metric = s.band != null ? `Band ${s.band}` : `${s.score}/${s.max_score}`;
        return `<div class="fix-row"><strong>[${esc(s.module.toUpperCase())}]</strong> ${esc(s.topic)} &bull; <span style="color:#34d399">${esc(metric)}</span> <small style="color:#94a3b8">(${esc(s.created_at)})</small></div>`;
      }).join("")
    : "<p class='tiny-note'>Complete a Speaking, Writing, Reading, or Listening session to track progress here.</p>";
}

// ==================== GRAMMAR LESSONS (full guide, modules 01-25) ====================

function guideModules() {
  return state.content && Array.isArray(state.content.grammar_guide)
    ? state.content.grammar_guide
    : [];
}

// Examples are plain strings. Lines opening with a cross or a tick are colour-coded,
// and an arrow inside a line separates the wrong form from the corrected one.
function renderExample(text) {
  const raw = String(text ?? "");
  let cls = "ex-plain";
  if (raw.trim().startsWith("✗")) cls = "ex-wrong";
  else if (raw.trim().startsWith("✓")) cls = "ex-right";
  return `<li class="${cls}">${esc(raw)}</li>`;
}

function renderVocabRow(v) {
  return `
    <div class="vocab-row">
      <div class="vocab-head">
        <span class="vocab-word">${esc(v.word)}</span>
        <span class="vocab-pos">${esc(v.pos)}</span>
      </div>
      <div class="vocab-meaning">${esc(v.meaning)}</div>
      <div class="vocab-example">${esc(v.example)}</div>
    </div>`;
}

function renderGuideSection(sec, open) {
  return `
    <details class="guide-section" ${open ? "open" : ""}>
      <summary><h4>${esc(sec.heading)}</h4></summary>
      <p class="guide-teach">${esc(sec.teach)}</p>
      <div class="guide-split">
        <div class="guide-examples">
          <h5>Examples <span class="count-pill">${sec.examples.length}</span></h5>
          <ul>${sec.examples.map(renderExample).join("")}</ul>
        </div>
        <div class="guide-vocab">
          <h5>Vocabulary <span class="count-pill">${sec.vocab.length}</span></h5>
          ${sec.vocab.map(renderVocabRow).join("")}
        </div>
      </div>
    </details>`;
}

function renderGuideModule(m) {
  const open = state.guide.expanded;
  return `
    <article class="guide-module" id="guide-m-${esc(m.id)}">
      <header class="guide-module-head">
        <h3><span class="guide-num">${esc(m.id)}</span> ${esc(m.title)}</h3>
        <p class="guide-tagline">${esc(m.tagline)}</p>
        <p class="guide-why"><strong>Why it matters:</strong> ${esc(m.why)}</p>
      </header>
      ${m.sections.map((sec) => renderGuideSection(sec, open)).join("")}
      <div class="guide-grid">
        <div class="lesson-subcard">
          <h4>Band 9 model sentences</h4>
          <ul>${m.band9.map((b) => `<li>${esc(b)}</li>`).join("")}</ul>
        </div>
        <div class="lesson-subcard">
          <h4>Proofreading checklist</h4>
          <ul>${m.checklist.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>
        </div>
      </div>
    </article>`;
}

function renderGuideNav() {
  const nav = $("guide-nav");
  const body = $("guide-body");
  if (!nav || !body) return;

  const modules = guideModules();
  if (modules.length === 0) {
    nav.innerHTML = "";
    body.innerHTML = "<p class='tiny-note'>Grammar lessons could not be loaded. Restart the server and reload the page.</p>";
    return;
  }

  if (!state.guide.activeId) state.guide.activeId = modules[0].id;

  nav.innerHTML = modules.map((m) => {
    const active = m.id === state.guide.activeId ? " active" : "";
    return `<button class="guide-nav-item${active}" data-module="${esc(m.id)}">
              <span class="guide-num">${esc(m.id)}</span>
              <span class="guide-nav-title">${esc(m.title)}</span>
            </button>`;
  }).join("");

  nav.querySelectorAll(".guide-nav-item").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.guide.activeId = btn.dataset.module;
      $("guide-search").value = "";
      state.guide.query = "";
      renderGuideNav();
    });
  });

  const totals = modules.reduce((acc, m) => {
    m.sections.forEach((s) => {
      acc.examples += s.examples.length;
      acc.vocab += s.vocab.length;
      acc.sections += 1;
    });
    return acc;
  }, { sections: 0, examples: 0, vocab: 0 });

  const sub = $("guide-sub");
  if (sub) {
    sub.textContent = `${modules.length} modules · ${totals.sections} sections · `
      + `${totals.examples} worked examples · ${totals.vocab} vocabulary entries.`;
  }

  if (state.guide.query) {
    renderGuideSearch(state.guide.query);
  } else {
    const m = modules.find((x) => x.id === state.guide.activeId) || modules[0];
    body.innerHTML = renderGuideModule(m);
    body.scrollTop = 0;
  }
}

// Search scans headings, teaching notes, examples and vocabulary across all 25 modules
// and shows only the sections that match, so a rule can be found without knowing its module.
function renderGuideSearch(query) {
  const body = $("guide-body");
  const q = query.trim().toLowerCase();
  const hits = [];

  guideModules().forEach((m) => {
    m.sections.forEach((sec) => {
      const haystack = [
        sec.heading,
        sec.teach,
        sec.examples.join(" "),
        sec.vocab.map((v) => `${v.word} ${v.meaning} ${v.example}`).join(" "),
      ].join(" ").toLowerCase();
      if (haystack.includes(q)) hits.push({ module: m, section: sec });
    });
  });

  if (hits.length === 0) {
    body.innerHTML = `<p class='tiny-note'>No match for &ldquo;${esc(query)}&rdquo;.</p>`;
    return;
  }

  body.innerHTML = `
    <p class="guide-results-note">${hits.length} matching section${hits.length === 1 ? "" : "s"} for &ldquo;${esc(query)}&rdquo;</p>
    ${hits.map((h) => `
      <article class="guide-module">
        <header class="guide-module-head compact">
          <h3><span class="guide-num">${esc(h.module.id)}</span> ${esc(h.module.title)}</h3>
        </header>
        ${renderGuideSection(h.section, true)}
      </article>`).join("")}`;
  body.scrollTop = 0;
}

function setupGuideEvents() {
  const search = $("guide-search");
  const expand = $("btn-guide-expand");
  const print = $("btn-guide-print");
  if (!search || !expand || !print) return;

  let debounce = null;
  search.addEventListener("input", () => {
    clearTimeout(debounce);
    debounce = setTimeout(() => {
      state.guide.query = search.value;
      renderGuideNav();
    }, 180);
  });

  expand.addEventListener("click", () => {
    state.guide.expanded = !state.guide.expanded;
    expand.textContent = state.guide.expanded ? "◼ Collapse All" : "⬜ Expand All";
    renderGuideNav();
  });

  // Printing needs every section open, otherwise closed <details> are omitted.
  print.addEventListener("click", () => {
    const wasExpanded = state.guide.expanded;
    state.guide.expanded = true;
    renderGuideNav();
    window.print();
    state.guide.expanded = wasExpanded;
    renderGuideNav();
  });
}

init();
