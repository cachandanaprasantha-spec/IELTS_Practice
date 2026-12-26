"""Structured interactive mini-lessons for all 25 grammar modules (01-25)."""

from grammar_lessons_ext import GRAMMAR_LESSONS_EXT

GRAMMAR_LESSONS = {
    "01 - Nouns": {
        "rule": "Check Countability First: Uncountable nouns (information, research, equipment, advice, evidence, data, congestion, accommodation) NEVER take 'a/an' or plural '-s', and ALWAYS take a singular verb. Use 'fewer / a number of' for plural countables, and 'less / an amount of' for uncountables.",
        "traps": [
            "× many informations / researches → ✓ much information / empirical research",
            "× The number of students HAVE risen → ✓ The number of students HAS risen (statistic = singular)",
            "× 40 percents of peoples → ✓ 40 percent of people",
            "× less cars / amount of tourists → ✓ fewer cars / number of tourists"
        ],
        "patterns": [
            "Task 1: The proportion of [plural noun] + [relative clause] climbed from X% to Y%.",
            "Task 2: [Nominalized NP] (e.g., 'Rapid urbanization') poses a serious threat to [noun].",
            "Speaking: 'What I appreciate most is the balance of green spaces and café culture.'"
        ]
    },
    "02 - Pronouns": {
        "rule": "Match pronouns cleanly in number and case, and never use bare 'This' ambiguously. Use 'that of / those of' in Task 1 comparisons, ', which' for non-defining/whole-clause commentary (never ', that'), and singular verbs after 'everyone, each, neither'.",
        "traps": [
            "× The city upgraded it's buses → ✓ upgraded its buses (no apostrophe!)",
            "× Parks, that cool streets, are vital → ✓ Parks, which cool streets, are vital",
            "× Neither of the charts show growth → ✓ Neither of the charts shows growth",
            "× Rents doubled. This hurt families. → ✓ This steep escalation hurt young families."
        ],
        "patterns": [
            "Task 1: Energy usage in industry far exceeded that of residential households.",
            "Task 2: It is widely acknowledged that... / Those who favour remote work contend...",
            "Reading: Trace plural pronouns (they/them/these) strictly back to plural antecedents."
        ]
    },
    "03 - Verbs": {
        "rule": "Distinguish Intransitive Task 1 verbs (rise/rose/risen, fall, occur — NO object, NEVER passive!) from Transitive verbs (raise/raised, reduce, manufacture). Use Passive Voice (am/is/are + V3 or has been + V3) in Task 1 Process Diagrams & Maps, and Modal Hedging (could, may, might) in Task 2.",
        "traps": [
            "× Solar sales raised / were risen → ✓ Solar sales rose sharply",
            "× A drop was occurred in 2009 → ✓ A sharp drop occurred in 2009",
            "× Avoid to build / by invest → ✓ Avoid building (gerund) / by investing (prep + V-ing)",
            "× Experts suggest cities to ban cars → ✓ suggest banning cars / suggest that cities ban"
        ],
        "patterns": [
            "Task 1 Trend: Exports climbed steadily from 2010, peaking at 45 million tonnes in 2018.",
            "Task 1 Process: Once the sorted glass has been crushed, it is melted in a furnace.",
            "Task 2 Hedging: Subsidizing public transit may significantly curb urban congestion."
        ]
    },
    "04 - Adjectives": {
        "rule": "English adjectives NEVER take plural '-s'. Distinguish '-ing' (cause/source: alarming figures) from '-ed' (feeling/state: concerned citizens). Use 'twice as [adj] as' for Task 1 multipliers (not '*twice higher than'), and use adjectives (not adverbs) after linking verbs (remain steady).",
        "traps": [
            "× importants challenges / more cheaper → ✓ important challenges / much cheaper",
            "× Coal was twice higher than wind → ✓ Coal was twice as high as wind",
            "× very essential / very identical → ✓ absolutely essential / virtually identical",
            "× detrimental for health → ✓ detrimental to health (dependent on, capable of)"
        ],
        "patterns": [
            "Task 1: By far the most dominant source was coal, at nearly twice as high as gas.",
            "Task 2: While AI is undeniably efficient, it remains vulnerable to algorithmic bias.",
            "Speaking: 'It's a remarkably serene, tree-lined neighbourhood with vibrant markets.'"
        ]
    },
    "05 - Adverbs": {
        "rule": "Use '-ly' adverbs to modify action verbs (grew steadily), NEVER split transitive verbs from direct objects (*regulate strictly media), and put a SEMICOLON before conjunctive adverbs (however, therefore, consequently) to prevent comma splices. Use fronted negative inversion (Rarely do..., Not only does...) once per essay for Band 8+.",
        "traps": [
            "× Sales grew dramatic / fastly → ✓ Sales grew dramatically / fast",
            "× Rail is clean, however, fares are high → ✓ Rail is clean; however, fares are high",
            "× Rural clinics hard afford scanners → ✓ Rural clinics can hardly afford scanners",
            "× Not only solar cuts bills... → ✓ Not only does solar cut bills, but it also..."
        ],
        "patterns": [
            "Task 1: Air and rail shares stood at 42% and 28%, respectively.",
            "Task 2: Paradoxically, widening motorways often attracts extra traffic; consequently, delays persist.",
            "Speaking: 'Honestly, I predominantly read e-books, though occasionally I buy paperbacks.'"
        ]
    },
    "07 - Articles": {
        "rule": "Match 'a / an' to the FIRST SPOKEN SOUND (a university /j/, an hour /h silent/, an MBA /em/). Use ZERO article (Ø) for general plural or uncountable truths (Ø Education is vital, Ø cars emit CO2) and 'by + transport' (by train). Use 'THE' for second mention, superlatives, 'of'-phrases, and plural/union countries (the UK, the Netherlands).",
        "traps": [
            "× The education / The technology is vital → ✓ Ø Education / Ø Technology is vital",
            "× an university / a hour / a MBA → ✓ a university / an hour / an MBA",
            "× 40 the percent / by the bus → ✓ 40 percent / by bus",
            "× In United Kingdom / in the Japan → ✓ In the United Kingdom / in Ø Japan"
        ],
        "patterns": [
            "Task 1: The pie chart compares the percentage of energy consumed by Ø agriculture.",
            "Task 2: Ø Public parks improve wellbeing, yet the parks in outer suburbs lack maintenance.",
            "Listening Trap: Respect 'ONE WORD ONLY' — never repeat 'a/the' if already printed before the blank!"
        ]
    },
    "08 - Conjunctions": {
        "rule": "Never write double conjunctions (*Although... but / *Because... so). Distinguish Conjunctions (+ S+V: although, because, whereas) from Prepositions (+ Noun/V-ing: despite, due to, unlike) and Conjunctive Adverbs (; however,). Keep parallel grammar after 'and / not only... but also', and match proximity agreement in 'neither... nor'.",
        "traps": [
            "× Although it rained, but traffic moved → ✓ Although it rained, traffic moved",
            "× Despite of costs / Despite costs rose → ✓ Despite rising costs / Although costs rose",
            "× Coal fell. Whereas solar grew. (fragment) → ✓ Coal fell, whereas solar grew.",
            "× Neither the mayor nor councillors supports → ✓ ...nor councillors support"
        ],
        "patterns": [
            "Task 1: After peaking at 64% in 2012, wheat exports stabilized, whereas corn declined.",
            "Task 2: Unless factories curb emissions, coastal flooding will intensify, nor will seawalls suffice.",
            "Process Reduction: Once dried in the sun, the beans are packed into sacks."
        ]
    },
    "09 - Interjections": {
        "rule": "STRICT REGISTER RULE: Primary and chatty interjections (Wow!, Oops!, Hey!, Well,, Alas!, Believe it or not!) are BANNED in IELTS Academic Writing — convert them into formal stance adverbs (Strikingly, Regrettably, Admittedly, Crucially). Use interjections strategically to catch self-correction distractors in Listening and sound natural in Speaking!",
        "traps": [
            "× Task 2: Well, nowadays many youths... → ✓ Currently, many young adults...",
            "× Task 1: Wow! Solar tripled to 60%! → ✓ Strikingly, solar generation tripled to 60%.",
            "× Listening: Stopping at first number → ✓ Wait 3s for 'oh, hang on / oops, sorry!' pivots",
            "× Speaking: Dead silence or 'uhh... umm...' → ✓ 'Hmm, that's a thought-provoking question...'"
        ],
        "patterns": [
            "Listening Pivot: 'Room 104 — oh, hang on, we moved to 312!' -> Real answer: 312.",
            "Speaking Part 1/3: 'Oh, definitely!' / 'Well, to be honest,' / 'Believe it or not,'",
            "Academic Essay Conversion: Alas! → Regrettably, | Honest! → Undoubtedly,"
        ]
    }
}

# Merge Module 06 and Modules 10-25, then keep the dictionary in module order.
GRAMMAR_LESSONS.update(GRAMMAR_LESSONS_EXT)
GRAMMAR_LESSONS = {k: GRAMMAR_LESSONS[k] for k in sorted(GRAMMAR_LESSONS)}
