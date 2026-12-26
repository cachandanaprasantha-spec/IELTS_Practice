/* IELTS Themed Lessons — standalone page.
   Fetches /api/lessons and renders vocabulary (with pronunciation), phrases,
   grammar drills, reading, listening (browser text-to-speech) and speaking. */

(function () {
  "use strict";

  var state = { lessons: [], current: 0, tab: "vocabulary" };

  // ---------- helpers ----------
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  // ---------- speech synthesis ----------
  var synth = window.speechSynthesis || null;
  var voices = [];
  var voiceFemale = null, voiceMale = null, voiceDefault = null;

  function pickVoices() {
    if (!synth) return;
    voices = synth.getVoices() || [];
    var en = voices.filter(function (v) { return /^en(-|_|$)/i.test(v.lang); });
    var pool = en.length ? en : voices;
    voiceDefault = pool[0] || null;
    // Heuristic gender guess from voice names (varies by OS/browser).
    var femaleHints = /(female|zira|susan|samantha|victoria|karen|moira|tessa|fiona|serena|hazel|libby|sonia|aria|jenny|catherine|linda|heera|google uk english female)/i;
    var maleHints = /(male|david|mark|daniel|george|james|ryan|guy|tom|arthur|oliver|alex|fred|google uk english male)/i;
    pool.forEach(function (v) {
      if (!voiceFemale && femaleHints.test(v.name)) voiceFemale = v;
      if (!voiceMale && maleHints.test(v.name)) voiceMale = v;
    });
    if (!voiceFemale) voiceFemale = pool[0] || null;
    if (!voiceMale) voiceMale = pool[1] || pool[0] || null;
    var status = $("voice-status");
    if (status) status.textContent = synth ? "🔊 speech ready" : "";
  }

  if (synth) {
    pickVoices();
    if (typeof synth.onvoiceschanged !== "undefined") synth.onvoiceschanged = pickVoices;
  } else {
    var vs = $("voice-status");
    if (vs) vs.textContent = "speech not supported in this browser";
  }

  function stopSpeaking() { if (synth) { try { synth.cancel(); } catch (e) {} } }

  function speak(text, opts) {
    if (!synth || !text) return;
    opts = opts || {};
    stopSpeaking();
    var u = new SpeechSynthesisUtterance(String(text));
    var v = opts.gender === "male" ? voiceMale : opts.gender === "female" ? voiceFemale : voiceDefault;
    if (v) { u.voice = v; u.lang = v.lang; } else { u.lang = "en-GB"; }
    u.rate = opts.rate || 0.95;
    u.pitch = opts.pitch != null ? opts.pitch : (opts.gender === "male" ? 0.85 : opts.gender === "female" ? 1.1 : 1);
    if (opts.onend) u.onend = opts.onend;
    synth.speak(u);
  }

  function speakerButton(text, opts, cls) {
    var b = el("button", "speaker-btn" + (cls ? " " + cls : ""), "🔊");
    b.type = "button";
    b.setAttribute("aria-label", "Listen: " + text);
    b.title = "Listen";
    b.addEventListener("click", function (e) { e.stopPropagation(); speak(text, opts); });
    return b;
  }

  // Reveal-on-click Band 9 sample answer (hidden by default so it doesn't spoil
  // your own attempt). Includes buttons to hear it read aloud and to stop.
  function modelBlock(answer, speakOpts) {
    var wrap = el("div", "model-wrap");
    var toggle = el("button", "model-toggle", "💡 Show Band 9 answer");
    toggle.type = "button";

    var body = el("div", "model-answer hidden");
    var head = el("div", "model-head");
    head.appendChild(el("span", "band9-badge", "Band 9 model"));
    head.appendChild(speakerButton(answer, speakOpts || { rate: 0.95 }, "sm"));
    var stop = el("button", "speaker-btn sm stop", "⏹");
    stop.type = "button";
    stop.title = "Stop";
    stop.setAttribute("aria-label", "Stop speaking");
    stop.addEventListener("click", function (e) { e.stopPropagation(); stopSpeaking(); });
    head.appendChild(stop);
    body.appendChild(head);

    String(answer).split(/\n\n+/).forEach(function (para) {
      if (para.trim()) body.appendChild(el("p", "model-para", esc(para.trim())));
    });

    toggle.addEventListener("click", function () {
      var hidden = body.classList.toggle("hidden");
      toggle.textContent = hidden ? "💡 Show Band 9 answer" : "🙈 Hide model answer";
      if (hidden) stopSpeaking();
    });

    wrap.appendChild(toggle);
    wrap.appendChild(body);
    return wrap;
  }

  // ---------- sidebar ----------
  function renderSidebar() {
    var wrap = $("lesson-cards");
    wrap.innerHTML = "";
    state.lessons.forEach(function (lesson, i) {
      var chip = el("button", "lesson-chip" + (i === state.current ? " active" : ""));
      chip.type = "button";
      chip.innerHTML = '<span class="ic">' + esc(lesson.icon || "📘") + '</span><span class="tt">' + esc(lesson.title) + "</span>";
      chip.addEventListener("click", function () { selectLesson(i); });
      wrap.appendChild(chip);
    });
  }

  function selectLesson(i) {
    stopSpeaking();
    var n = state.lessons.length;
    if (!n) return;
    // Wrap around so Prev/Next always move to a valid lesson.
    state.current = ((i % n) + n) % n;
    state.tab = "vocabulary";
    renderSidebar();
    $("welcome").classList.add("hidden");
    $("lesson-view").classList.remove("hidden");
    var lesson = state.lessons[state.current];
    $("lesson-icon").textContent = lesson.icon || "📘";
    $("lesson-title").textContent = lesson.title;
    $("lesson-blurb").textContent = lesson.blurb || "";
    updateNav();
    document.querySelectorAll(".tab").forEach(function (t) {
      t.classList.toggle("active", t.getAttribute("data-tab") === "vocabulary");
    });
    renderPanel();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function updateNav() {
    var pos = $("nav-pos");
    if (pos) pos.textContent = (state.current + 1) + " / " + state.lessons.length;
  }

  function wireNav() {
    var prev = $("nav-prev"), next = $("nav-next");
    if (prev) prev.addEventListener("click", function () { selectLesson(state.current - 1); });
    if (next) next.addEventListener("click", function () { selectLesson(state.current + 1); });
    // Keyboard: Alt+Left / Alt+Right switch lessons while a lesson is open.
    document.addEventListener("keydown", function (e) {
      if (!e.altKey || $("lesson-view").classList.contains("hidden")) return;
      if (e.key === "ArrowLeft") { e.preventDefault(); selectLesson(state.current - 1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); selectLesson(state.current + 1); }
    });
  }

  // ---------- panels ----------
  function renderPanel() {
    stopSpeaking();
    var lesson = state.lessons[state.current];
    var panel = $("panel");
    panel.innerHTML = "";
    switch (state.tab) {
      case "vocabulary": panel.appendChild(renderVocab(lesson)); break;
      case "phrases": panel.appendChild(renderPhrases(lesson)); break;
      case "grammar": panel.appendChild(renderGrammar(lesson)); break;
      case "reading": panel.appendChild(renderReading(lesson)); break;
      case "listening": panel.appendChild(renderListening(lesson)); break;
      case "speaking": panel.appendChild(renderSpeaking(lesson)); break;
    }
  }

  function renderVocab(lesson) {
    var frag = document.createDocumentFragment();
    frag.appendChild(el("p", "section-note", "Click 🔊 on any word to hear it. IPA shows the exact sounds; the plain spelling is an easy guide to stress (CAPITALS = stressed syllable)."));
    var grid = el("div", "grid");
    (lesson.vocabulary || []).forEach(function (w) {
      var card = el("div", "card");
      var term = el("div", "vocab-term");
      term.appendChild(speakerButton(w.term, { rate: 0.85 }));
      term.appendChild(el("span", "word", esc(w.term)));
      if (w.pos) term.appendChild(el("span", "pos", esc(w.pos)));
      card.appendChild(term);
      var pron = el("div");
      if (w.ipa) pron.appendChild(el("span", "ipa", esc(w.ipa) + " "));
      if (w.respell) pron.appendChild(el("span", "respell", "(" + esc(w.respell) + ")"));
      card.appendChild(pron);
      card.appendChild(el("div", "vocab-meaning", esc(w.meaning)));
      if (w.example) {
        var ex = el("div", "vocab-example");
        ex.appendChild(speakerButton(w.example, { rate: 0.9 }, "sm"));
        ex.appendChild(document.createTextNode(" " + w.example));
        card.appendChild(ex);
      }
      grid.appendChild(card);
    });
    frag.appendChild(grid);
    return frag;
  }

  function renderPhrases(lesson) {
    var card = el("div", "card");
    card.appendChild(el("p", "section-note", "High-value chunks and collocations. Use these to sound more natural and idiomatic."));
    (lesson.phrases || []).forEach(function (p) {
      var item = el("div", "phrase-item");
      var head = el("div");
      head.appendChild(speakerButton(p.phrase, { rate: 0.9 }, "sm"));
      head.appendChild(document.createTextNode(" "));
      head.appendChild(el("span", "ph", esc(p.phrase)));
      head.appendChild(el("span", "mn", " — " + esc(p.meaning)));
      item.appendChild(head);
      if (p.example) item.appendChild(el("div", "vocab-example", esc(p.example)));
      card.appendChild(item);
    });
    return card;
  }

  // Shared interactive question list -> returns {node, getScore}
  function buildQuestions(questions, scoreLabel) {
    var wrap = el("div");
    var answered = 0, correct = 0;
    var pill = el("div", "score-pill", scoreLabel + ": 0 / " + questions.length);
    questions.forEach(function (q) {
      var block = el("div", "q-block");
      var qt = el("div", "q-text");
      qt.appendChild(speakerButton(q.q, { rate: 0.95 }, "sm"));
      qt.appendChild(document.createTextNode(" " + q.q));
      block.appendChild(qt);
      var opts = el("div", "options");
      var fb = el("div", "feedback");
      var done = false;
      q.options.forEach(function (optText) {
        var b = el("button", "opt", esc(optText));
        b.type = "button";
        b.addEventListener("click", function () {
          if (done) return;
          done = true;
          answered++;
          var isRight = optText === q.ans;
          if (isRight) { correct++; b.classList.add("correct"); }
          else {
            b.classList.add("wrong");
            Array.prototype.forEach.call(opts.children, function (c) {
              if (c.textContent === q.ans) c.classList.add("correct");
            });
          }
          Array.prototype.forEach.call(opts.children, function (c) { c.disabled = true; });
          fb.className = "feedback show " + (isRight ? "ok" : "no");
          fb.textContent = (isRight ? "✓ Correct. " : "✗ Answer: " + q.ans + ". ") + (q.exp || "");
          pill.textContent = scoreLabel + ": " + correct + " / " + questions.length;
        });
        opts.appendChild(b);
      });
      block.appendChild(opts);
      block.appendChild(fb);
      wrap.appendChild(block);
    });
    wrap.appendChild(pill);
    return wrap;
  }

  function renderGrammar(lesson) {
    var g = lesson.grammar || {};
    var frag = document.createDocumentFragment();
    var lead = el("div", "lead");
    lead.appendChild(el("h3", null, "Grammar focus: " + esc(g.point || "")));
    lead.appendChild(el("p", null, esc(g.rule || "")));
    if (g.examples && g.examples.length) {
      var ul = el("ul", "examples");
      g.examples.forEach(function (ex) { ul.appendChild(el("li", null, esc(ex))); });
      lead.appendChild(ul);
    }
    frag.appendChild(lead);
    frag.appendChild(el("p", "section-note", "Practice — choose the best option:"));
    if (g.drills && g.drills.length) frag.appendChild(buildQuestions(g.drills, "Grammar score"));
    return frag;
  }

  function renderReading(lesson) {
    var r = lesson.reading || {};
    var frag = document.createDocumentFragment();
    var pass = el("div", "reading-passage");
    pass.appendChild(el("h3", null, esc(r.title || "Reading")));
    (r.passage || "").split("\n\n").forEach(function (para) {
      if (para.trim()) pass.appendChild(el("p", null, esc(para.trim())));
    });
    frag.appendChild(pass);
    frag.appendChild(el("p", "section-note", "Answer the questions based only on the passage above:"));
    if (r.questions && r.questions.length) frag.appendChild(buildQuestions(r.questions, "Reading score"));
    return frag;
  }

  var activePlay = { stop: null };

  function renderListening(lesson) {
    var l = lesson.listening || {};
    var frag = document.createDocumentFragment();

    var player = el("div", "player");
    var playBtn = el("button", "btn", "▶ Play audio");
    playBtn.type = "button";
    var stopBtn = el("button", "btn btn-sec", "■ Stop");
    stopBtn.type = "button"; stopBtn.disabled = true;
    var tsBtn = el("button", "btn btn-sec", "Show transcript");
    tsBtn.type = "button";
    var note = el("span", "section-note", "Listen first with the transcript hidden, like the real test.");
    note.style.margin = "0";
    if (!synth) { playBtn.disabled = true; playBtn.textContent = "Audio not supported"; }
    player.appendChild(playBtn);
    player.appendChild(stopBtn);
    player.appendChild(tsBtn);
    player.appendChild(note);
    frag.appendChild(player);

    var title = el("div", "section-note", "🎧 " + esc(l.title || ""));
    frag.appendChild(title);

    var transcript = el("div", "transcript hidden");
    var lineNodes = [];
    (l.lines || []).forEach(function (ln, idx) {
      var line = el("div", "line");
      line.innerHTML = '<span class="spk">' + esc(ln.speaker || "") + ":</span> " + esc(ln.text);
      transcript.appendChild(line);
      lineNodes.push(line);
    });
    frag.appendChild(transcript);

    tsBtn.addEventListener("click", function () {
      var hidden = transcript.classList.toggle("hidden");
      tsBtn.textContent = hidden ? "Show transcript" : "Hide transcript";
    });

    function clearHighlight() { lineNodes.forEach(function (n) { n.classList.remove("active"); }); }

    function play() {
      if (!synth) return;
      stopSpeaking();
      var lines = l.lines || [];
      var i = 0;
      playBtn.disabled = true; stopBtn.disabled = false;
      var stopped = false;
      activePlay.stop = function () { stopped = true; stopSpeaking(); clearHighlight(); playBtn.disabled = false; stopBtn.disabled = true; };
      function next() {
        if (stopped) return;
        if (i >= lines.length) { clearHighlight(); playBtn.disabled = false; stopBtn.disabled = true; return; }
        var ln = lines[i];
        clearHighlight();
        lineNodes[i].classList.add("active");
        var gender = (ln.voice === "male") ? "male" : (ln.voice === "female") ? "female" : null;
        speak(ln.text, { gender: gender, rate: 0.92, onend: function () { i++; setTimeout(next, 250); } });
      }
      next();
    }

    playBtn.addEventListener("click", play);
    stopBtn.addEventListener("click", function () { if (activePlay.stop) activePlay.stop(); });

    frag.appendChild(el("p", "section-note", "Now answer the questions:"));
    if (l.questions && l.questions.length) frag.appendChild(buildQuestions(l.questions, "Listening score"));
    return frag;
  }

  function renderSpeaking(lesson) {
    var s = lesson.speaking || {};
    var frag = document.createDocumentFragment();
    frag.appendChild(el("p", "section-note", "Practise aloud first. Tap 🔊 to hear a question like an examiner, answer using the vocabulary and phrases from this lesson, then reveal the Band 9 model answer to compare."));

    var p1samples = s.part1_samples || [];
    var p3samples = s.part3_samples || [];

    if (s.part1 && s.part1.length) {
      var p1 = el("div", "speak-section");
      p1.appendChild(el("h3", null, "Part 1 — Interview questions"));
      var ul1 = el("ul", "q-list");
      s.part1.forEach(function (q, idx) {
        var li = el("li");
        var row = el("div", "q-row");
        row.appendChild(speakerButton(q, { gender: "female", rate: 0.95 }, "sm"));
        row.appendChild(el("span", "q-text", esc(q)));
        li.appendChild(row);
        if (p1samples[idx]) li.appendChild(modelBlock(p1samples[idx], { rate: 0.98 }));
        ul1.appendChild(li);
      });
      p1.appendChild(ul1);
      frag.appendChild(p1);
    }

    if (s.part2) {
      var p2 = el("div", "speak-section");
      p2.appendChild(el("h3", null, "Part 2 — Cue card (speak for 1–2 minutes)"));
      var cue = el("div", "cue");
      cue.appendChild(speakerButton(s.part2.cue_card, { gender: "female", rate: 0.95 }, "sm"));
      cue.appendChild(el("span", null, " <strong>" + esc(s.part2.cue_card) + "</strong>"));
      var bl = el("ul");
      (s.part2.bullets || []).forEach(function (b) { bl.appendChild(el("li", null, esc(b))); });
      cue.appendChild(bl);
      p2.appendChild(cue);
      if (s.part2_sample) {
        p2.appendChild(modelBlock(s.part2_sample, { rate: 0.98 }));
      }
      frag.appendChild(p2);
    }

    if (s.part3 && s.part3.length) {
      var p3 = el("div", "speak-section");
      p3.appendChild(el("h3", null, "Part 3 — Discussion questions"));
      var ul3 = el("ul", "q-list");
      s.part3.forEach(function (q, idx) {
        var li = el("li");
        var row3 = el("div", "q-row");
        row3.appendChild(speakerButton(q, { gender: "male", rate: 0.95 }, "sm"));
        row3.appendChild(el("span", "q-text", esc(q)));
        li.appendChild(row3);
        if (p3samples[idx]) li.appendChild(modelBlock(p3samples[idx], { rate: 0.98 }));
        ul3.appendChild(li);
      });
      p3.appendChild(ul3);
      frag.appendChild(p3);
    }

    if (s.useful_language && s.useful_language.length) {
      var ul = el("div", "speak-section");
      ul.appendChild(el("h3", null, "Useful language for a Band 7–8 answer"));
      var list = el("ul", "useful");
      s.useful_language.forEach(function (u) {
        var li = el("li");
        li.appendChild(speakerButton(u, { rate: 0.95 }, "sm"));
        li.appendChild(document.createTextNode(" " + u));
        list.appendChild(li);
      });
      ul.appendChild(list);
      frag.appendChild(ul);
    }
    return frag;
  }

  // ---------- tabs ----------
  function wireTabs() {
    document.querySelectorAll(".tab").forEach(function (t) {
      t.addEventListener("click", function () {
        document.querySelectorAll(".tab").forEach(function (x) { x.classList.remove("active"); });
        t.classList.add("active");
        state.tab = t.getAttribute("data-tab");
        renderPanel();
      });
    });
  }

  // ---------- boot ----------
  function boot() {
    wireTabs();
    wireNav();
    fetch("/api/lessons")
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (data) {
        state.lessons = (data && data.lessons) || [];
        renderSidebar();
        var wc = $("welcome-count");
        if (wc) wc.textContent = state.lessons.length + " topic lessons available — more can be added in the same format.";
        if (state.lessons.length) {
          // Do not auto-open; let the user choose. Sidebar is ready.
        }
      })
      .catch(function (err) {
        $("welcome").innerHTML = '<h1>Could not load lessons</h1><p class="muted">The server returned an error (' + esc(err.message) + '). Make sure the IELTS server is running, then refresh.</p>';
      });
  }

  // Stop speech when leaving the page.
  window.addEventListener("beforeunload", stopSpeaking);
  document.addEventListener("DOMContentLoaded", boot);
})();
