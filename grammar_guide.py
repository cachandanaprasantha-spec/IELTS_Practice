"""Combined full grammar lessons for all 25 modules, served at /api/content.

This is the teaching reference behind the "Grammar Lessons" tab. It is deliberately
separate from grammar_lessons.py (the compact rule/traps/patterns sheet shown inside
the drills tab) and from grammar_bank.py (the multiple-choice drills).

Each entry:
    id         module number as a two-digit string, e.g. "01"
    title      module name without the number
    tagline    one-line summary of the core idea
    why        why the module matters for the band score
    sections   list of {heading, teach, examples[], vocab[{word,pos,meaning,example}]}
    band9      model sentences using the module's grammar
    checklist  self-check questions for proofreading
"""

from grammar_guide_01_05 import GRAMMAR_GUIDE_01_05
from grammar_guide_06_10 import GRAMMAR_GUIDE_06_10
from grammar_guide_11_15 import GRAMMAR_GUIDE_11_15
from grammar_guide_16_20 import GRAMMAR_GUIDE_16_20
from grammar_guide_21_25 import GRAMMAR_GUIDE_21_25

GRAMMAR_GUIDE = (
    GRAMMAR_GUIDE_01_05
    + GRAMMAR_GUIDE_06_10
    + GRAMMAR_GUIDE_11_15
    + GRAMMAR_GUIDE_16_20
    + GRAMMAR_GUIDE_21_25
)

GRAMMAR_GUIDE = sorted(GRAMMAR_GUIDE, key=lambda m: m["id"])


def guide_stats():
    """Return counts used by the UI header and by the self-test below."""
    sections = sum(len(m["sections"]) for m in GRAMMAR_GUIDE)
    examples = sum(len(s["examples"]) for m in GRAMMAR_GUIDE for s in m["sections"])
    vocab = sum(len(s["vocab"]) for m in GRAMMAR_GUIDE for s in m["sections"])
    return {
        "modules": len(GRAMMAR_GUIDE),
        "sections": sections,
        "examples": examples,
        "vocab": vocab,
    }


if __name__ == "__main__":
    required_module_keys = ("id", "title", "tagline", "why", "sections", "band9", "checklist")
    required_section_keys = ("heading", "teach", "examples", "vocab")
    required_vocab_keys = ("word", "pos", "meaning", "example")

    problems = []
    seen_ids = set()

    for module in GRAMMAR_GUIDE:
        label = module.get("id", "?")

        for key in required_module_keys:
            if key not in module:
                problems.append("module %s is missing '%s'" % (label, key))

        if label in seen_ids:
            problems.append("duplicate module id %s" % label)
        seen_ids.add(label)

        for section in module.get("sections", []):
            for key in required_section_keys:
                if key not in section:
                    problems.append("module %s section '%s' is missing '%s'"
                                    % (label, section.get("heading", "?"), key))
            if not section.get("examples"):
                problems.append("module %s section '%s' has no examples"
                                % (label, section.get("heading", "?")))
            if not section.get("vocab"):
                problems.append("module %s section '%s' has no vocabulary"
                                % (label, section.get("heading", "?")))
            for entry in section.get("vocab", []):
                for key in required_vocab_keys:
                    if key not in entry:
                        problems.append("module %s vocab '%s' is missing '%s'"
                                        % (label, entry.get("word", "?"), key))

    stats = guide_stats()
    print("modules  : %d" % stats["modules"])
    print("sections : %d" % stats["sections"])
    print("examples : %d" % stats["examples"])
    print("vocabulary: %d" % stats["vocab"])

    if problems:
        print("\nPROBLEMS (%d):" % len(problems))
        for problem in problems:
            print("  - %s" % problem)
    else:
        print("\nAll modules well-formed.")
