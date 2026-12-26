"""Single-command launcher for IELTS Practice Studio (Web UI + Optional CLI mode)."""

import argparse
import threading
import time
import webbrowser
from prompts_bank import SPEAKING_TOPICS, GRAMMAR_DRILLS
from ollama_client import list_models, evaluate_speaking_session
from server import run_server, init_db, save_session, update_grammar_stat


def run_cli_quick_mode():
    init_db()
    info = list_models()
    model = info["models"][0] if info["models"] else "llama3.1:8b"
    print("\n=== IELTS ACADEMIC TERMINAL PRACTICE (OLLAMA) ===")
    print(f"Ollama Online: {info['online']} | Active Model: {model}")
    print("1) Quick Speaking Part 1/2 Coach")
    print("2) Quick Grammar Drill (Modules 01-09)")
    choice = input("Choose [1/2]: ").strip()

    if choice == "2":
        score = 0
        sample = GRAMMAR_DRILLS[:5]
        for idx, item in enumerate(sample, 1):
            print(f"\nQ{idx} [{item['topic']}]: {item['q']}")
            for i, opt in enumerate(item["options"], 1):
                print(f"   {i}. {opt}")
            pick = input("Your choice (1-4): ").strip()
            try:
                chosen = item["options"][int(pick) - 1]
            except Exception:
                chosen = ""
            ok = chosen == item["ans"]
            update_grammar_stat(item["topic"], ok)
            if ok:
                score += 1
                print(f"CORRECT! {item['exp']}")
            else:
                print(f"WRONG (Answer: {item['ans']}). {item['exp']}")
        save_session("grammar", "CLI Quick 5", score=score, max_score=len(sample))
        print(f"\nFinal Score: {score}/{len(sample)}")
    else:
        topic = SPEAKING_TOPICS["part1"][0]
        print(f"\nTopic: {topic['title']}")
        qa_pairs = []
        for q in topic["questions"][:2]:
            print(f"\nExaminer: {q}")
            ans = input("Your spoken answer (type it): ").strip()
            qa_pairs.append({"question": q, "answer": ans})
        print("\nEvaluating with Ollama...")
        res = evaluate_speaking_session(model, "Part 1", topic["title"], qa_pairs, {"wordCount": sum(len(x["answer"].split()) for x in qa_pairs), "wpm": 115, "fillerCount": 0})
        print(f"\nEstimated Band: {res.get('overall_band')} | Band 8 Rewrite:\n{res.get('band8_rewrite')}")
        save_session("speaking", f"CLI: {topic['title']}", band=res.get("overall_band"), details=res)


def main():
    parser = argparse.ArgumentParser(description="IELTS Academic Speaking & Practice Bot (Ollama)")
    parser.add_argument("--port", type=int, default=8090, help="Web UI port (default: 8090)")
    parser.add_argument("--no-browser", action="store_true", help="Do not auto-open browser")
    parser.add_argument("--cli", action="store_true", help="Run interactive terminal practice instead of Web UI")
    args = parser.parse_args()

    if args.cli:
        run_cli_quick_mode()
        return

    if not args.no_browser:
        def _open():
            time.sleep(0.9)
            webbrowser.open(f"http://127.0.0.1:{args.port}")
        threading.Thread(target=_open, daemon=True).start()

    run_server(host="127.0.0.1", port=args.port)


if __name__ == "__main__":
    main()
