"""Ollama REST Client & IELTS Examiner / Coach Agent Logic."""

import json
import re
import requests

OLLAMA_BASE_URL = "http://localhost:11434"


def list_models():
    try:
        r = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=3)
        r.raise_for_status()
        data = r.json()
        models = [m["name"] for m in data.get("models", []) if m.get("name")]
        # Prefer llama3.1:8b first if installed for stronger IELTS grading
        models.sort(key=lambda n: (0 if "8b" in n else 1, n))
        return {"online": True, "models": models}
    except Exception as e:
        return {"online": False, "models": [], "error": str(e)}


def _extract_json(text: str):
    text = text.strip()
    try:
        return json.loads(text)
    except Exception:
        pass
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass
    return None


def ollama_chat(model: str, messages: list, expect_json: bool = False, temperature: float = 0.4, timeout: int = 90):
    payload = {
        "model": model or "llama3.1:8b",
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
        "keep_alive": "15m",
    }
    if expect_json:
        payload["format"] = "json"
    r = requests.post(f"{OLLAMA_BASE_URL}/api/chat", json=payload, timeout=timeout)
    r.raise_for_status()
    content = r.json().get("message", {}).get("content", "")
    if expect_json:
        parsed = _extract_json(content)
        return parsed if parsed is not None else {"raw": content}
    return content


def examiner_reply_and_followup(model: str, part: str, topic_title: str, history: list, user_answer: str, next_scripted_q: str | None = None):
    """Generates a natural, encouraging IELTS Examiner transition + follow-up question."""
    system = (
        "You are a friendly, realistic IELTS Academic Speaking Examiner interviewing a beginner-to-intermediate learner. "
        "Keep your reply concise (1-2 natural spoken sentences). React briefly to what the candidate just said "
        "and ask ONE clear follow-up question (or transition smoothly to the next topic question if provided). "
        "Do NOT give grammar corrections yet during the live interview."
    )
    prompt_note = f"Current IELTS Part: {part} ({topic_title}). Candidate just answered: \"{user_answer}\"."
    if next_scripted_q:
        prompt_note += f" Naturally transition into asking this question (you may rephrase slightly to flow smoothly): \"{next_scripted_q}\"."
    else:
        prompt_note += " Ask one logical Part 3 / follow-up question building on their answer."

    msgs = [{"role": "system", "content": system}]
    for h in history[-6:]:
        msgs.append({"role": h["role"], "content": h["content"]})
    msgs.append({"role": "user", "content": prompt_note})
    return ollama_chat(model, msgs, expect_json=False, temperature=0.5, timeout=45)


def evaluate_speaking_session(model: str, part: str, topic_title: str, qa_pairs: list, speech_stats: dict):
    """Evaluates a full Speaking practice turn/session and returns structured Band scores + Band 8 rewrites."""
    transcript_block = "\n".join(
        f"Examiner: {item['question']}\nCandidate: {item['answer']}" for item in qa_pairs
    )
    wpm = speech_stats.get("wpm", 0)
    words = speech_stats.get("wordCount", 0)
    fillers = speech_stats.get("fillerCount", 0)

    prompt = f"""You are a certified IELTS Academic Speaking Examiner and patient tutor for a beginner student.
Evaluate the candidate's spoken responses below.

PART: {part} | TOPIC: {topic_title}
DELIVERY METRICS: Total Words={words}, Estimated Pace={wpm} WPM, Hesitation Fillers Detected={fillers}

TRANSCRIPT:
{transcript_block}

Return ONLY valid JSON with these exact keys:
{{
  "overall_band": 6.0,
  "fluency_coherence": 6.0,
  "lexical_resource": 6.0,
  "grammatical_range": 5.5,
  "pronunciation_clarity": 6.0,
  "strengths": ["2 short bullet strings of what went well"],
  "grammar_fixes": [
    {{"original": "exact weak/wrong phrase from candidate", "corrected": "Band 8 natural spoken fix", "rule": "short beginner explanation"}}
  ],
  "band8_rewrite": "Rewrite the candidate's main answer naturally at IELTS Band 8.0 spoken level using good connectors and stance markers.",
  "useful_phrases": ["3 natural IELTS Speaking phrases/interjections to try next time"]
}}"""

    res = ollama_chat(
        model,
        [{"role": "user", "content": prompt}],
        expect_json=True,
        temperature=0.25,
        timeout=90,
    )
    return res


def evaluate_writing_submission(model: str, task_type: str, prompt_text: str, essay_text: str):
    word_count = len(essay_text.split())
    prompt = f"""You are a strict yet supportive IELTS Academic Writing Examiner.
Evaluate this {task_type} submission (Word count: {word_count}).

PROMPT: {prompt_text}

CANDIDATE ESSAY:
{essay_text}

Check specifically for beginner grammar traps: uncountable nouns (informations/researches), article errors (the education / missing 'a'), comma splices with 'however/therefore', informal interjections (Well,/Wow!/!), and weak vocabulary.

Return ONLY valid JSON:
{{
  "overall_band": 6.0,
  "task_achievement": 6.0,
  "coherence_cohesion": 6.0,
  "lexical_resource": 6.0,
  "grammatical_range": 5.5,
  "word_count_note": "Comment on word count vs 150/250 minimum",
  "top_errors": [
    {{"wrong": "exact phrase from essay", "right": "corrected Band 8 academic phrase", "why": "clear beginner rule"}}
  ],
  "band8_sample_paragraph": "Rewrite one weak paragraph from the candidate's essay at Band 8.0 academic level.",
  "next_focus": "1 concise action priority for the next practice"
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.2, timeout=90)


def generate_ai_grammar_drill(model: str, topic_name: str):
    prompt = f"""Create 1 brand-new IELTS Academic beginner-to-intermediate multiple-choice grammar question for the topic: "{topic_name}".
Make it test a real IELTS trap (Task 1, Task 2, Reading, or Listening distractor).

Return ONLY valid JSON:
{{
  "topic": "{topic_name}",
  "q": "The sentence with ______ blank",
  "options": ["option A", "option B", "option C", "option D"],
  "ans": "exact winning option text matching one item in options",
  "exp": "Clear 1-2 sentence beginner explanation of why the answer works and why traps are wrong."
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.6, timeout=120)


def generate_ai_speaking_topic(model: str, part: str, interest: str = ""):
    extra = f" relating to '{interest}'" if interest.strip() else ""
    if part == "part2":
        prompt = f"""Create 1 realistic IELTS Academic Speaking Part 2 Cue Card{extra}.
Return ONLY valid JSON:
{{
  "title": "Short Topic Title",
  "cue_card": "Describe ...",
  "bullets": ["bullet 1", "bullet 2", "bullet 3", "and explain ..."],
  "part3_followups": ["Part 3 abstract question 1", "Part 3 abstract question 2"],
  "beginner_hints": ["1 grammar tip", "2 useful Band 7-8 collocations", "1 natural spoken opener"]
}}"""
    else:
        prompt = f"""Create 1 realistic IELTS Academic Speaking Part 1 topic set with 4 natural examiner questions{extra}.
Return ONLY valid JSON:
{{
  "title": "Short Topic Title",
  "questions": ["Q1", "Q2", "Q3", "Q4"],
  "beginner_hints": ["1 starter phrase", "2 useful collocations", "1 grammar tip"]
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.7, timeout=120)


def generate_ai_writing_prompt(model: str, task_kind: str = "Task 2"):
    is_t1 = "1" in task_kind
    spec = (
        "an IELTS Academic Writing Task 1 data/table/trend prompt with realistic numbers across two years"
        if is_t1
        else "an IELTS Academic Writing Task 2 essay prompt (Opinion, Discussion, or Problem-Solution)"
    )
    prompt = f"""Create 1 authentic {spec}.
Return ONLY valid JSON:
{{
  "type": "{"Task 1 (AI Generated)" if is_t1 else "Task 2 (AI Generated)"}",
  "minutes": {20 if is_t1 else 40},
  "min_words": {150 if is_t1 else 250},
  "prompt": "Full IELTS prompt text",
  "hints": "3 concise beginner structure and Band 8 grammar/vocabulary hints"
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.7, timeout=120)


def generate_ai_reading_passage(model: str, topic_hint: str = ""):
    extra = f" about '{topic_hint}'" if topic_hint.strip() else " on a real academic science, technology, urban planning, or environmental topic"
    prompt = f"""Write 1 short IELTS Academic Reading passage (2 crisp paragraphs, ~170 words total){extra} and 4 questions (3 True/False/Not Given + 1 vocabulary/grammar or word-completion multiple choice).
Return ONLY valid JSON:
{{
  "title": "Short Academic Title",
  "passage": "Paragraph 1...\\n\\nParagraph 2...",
  "questions": [
    {{"id": "ai_rq1", "q": "True / False / Not Given: ...", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "1-sentence evidence from text"}},
    {{"id": "ai_rq2", "q": "True / False / Not Given: ...", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "1-sentence evidence from text"}},
    {{"id": "ai_rq3", "q": "True / False / Not Given: ...", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "1-sentence explanation"}},
    {{"id": "ai_rq4", "q": "Question testing meaning or grammar in context...", "options": ["opt1", "opt2", "opt3", "opt4"], "ans": "opt1", "exp": "1-sentence explanation"}}
  ]
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.6, timeout=120)


def generate_ai_listening_dialogue(model: str, topic_hint: str = ""):
    extra = f" about '{topic_hint}'" if topic_hint.strip() else " (such as university booking, lab prep, campus tour, or seminar planning)"
    prompt = f"""Write 1 realistic 5-to-6-line IELTS Listening dialogue between Speaker A (female) and Speaker B (male){extra}.
Include at least TWO realistic IELTS distractor self-corrections using interjections like 'oh, hang on!', 'oops, sorry!', or 'wait a second' where a date, price, room number, or choice changes.
Return ONLY valid JSON:
{{
  "title": "AI Listening: Short Title",
  "lines": [
    {{"speaker": "A", "voice": "female", "text": "..."}},
    {{"speaker": "B", "voice": "male", "text": "..."}}
  ],
  "questions": [
    {{"id": "ai_lq1", "q": "Question 1 testing a distractor correction?", "options": ["wrong", "correct", "other"], "ans": "correct", "exp": "Explain the distractor cue"}},
    {{"id": "ai_lq2", "q": "Question 2?", "options": ["opt1", "opt2", "opt3"], "ans": "opt1", "exp": "1-sentence explanation"}},
    {{"id": "ai_lq3", "q": "Question 3?", "options": ["opt1", "opt2", "opt3"], "ans": "opt2", "exp": "1-sentence explanation"}}
  ]
}}"""
    return ollama_chat(model, [{"role": "user", "content": prompt}], expect_json=True, temperature=0.65, timeout=120)
