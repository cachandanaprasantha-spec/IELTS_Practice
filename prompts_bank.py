"""Expanded Curated IELTS Academic Speaking, Grammar (80 Drills), Writing (10 Prompts), Reading (5 Passages) & Listening (50 Dialogues)."""

from listening_bank import LISTENING_SCRIPTS
from grammar_bank import GRAMMAR_BANK_EXTRA
from reading_bank import READING_BANK_EXTRA
from writing_bank import WRITING_BANK_EXTRA
from speaking_bank import SPEAKING_P1_EXTRA, SPEAKING_P2_EXTRA

SPEAKING_TOPICS = {
    "part1": [
        {
            "id": "p1_work_study",
            "title": "Work & Studies",
            "questions": [
                "Do you currently work or are you a student?",
                "What do you find most interesting about your field of work or study?",
                "Has technology changed how you carry out your daily tasks?",
                "Would you like to continue in the same field over the next five years?"
            ],
            "beginner_hints": [
                "Starter: 'Well, currently I work as a...' or 'Right now, I'm studying...'",
                "Upgrade vocab: demanding deadlines, problem-solving, steep learning curve",
                "Try one natural reaction: 'Oh, definitely!' / 'To be honest,'"
            ]
        },
        {
            "id": "p1_hometown",
            "title": "Hometown & Urban Life",
            "questions": [
                "Where is your hometown, and what is it best known for?",
                "What do you like most about living there?",
                "Has your hometown changed much over the past decade?",
                "Is public transport convenient in your neighbourhood?"
            ],
            "beginner_hints": [
                "Adjectives: bustling, tranquil, tree-lined, densely populated, well-connected",
                "Comparison: 'Used to be quiet, whereas nowadays...'",
                "Avoid saying 'very big / very good' — use 'vibrant', 'convenient', 'livable'."
            ]
        },
        {
            "id": "p1_reading_media",
            "title": "Reading & Digital Habits",
            "questions": [
                "Do you prefer reading printed books or reading on a screen?",
                "What kind of articles or books do you enjoy reading most?",
                "Did you read a lot when you were a child?",
                "Do you think paper books will ever disappear completely?"
            ],
            "beginner_hints": [
                "Adverbs: predominantly, occasionally, surprisingly, rarely",
                "Complex link: 'Although e-books are portable, nothing beats...'",
                "Pronoun contrast: 'Physical books vs. digital ones'"
            ]
        },
        {
            "id": "p1_environment",
            "title": "Daily Environment & Recycling",
            "questions": [
                "Do people in your area recycle household waste regularly?",
                "What small things do you personally do to save energy at home?",
                "Do you prefer spending free time in city parks or the countryside?",
                "Should schools teach children more about protecting nature?"
            ],
            "beginner_hints": [
                "Collocations: curb waste, reusable containers, green spaces, energy-saving",
                "Article check: 'nature' (no 'the'), 'the countryside' (with 'the')!"
            ]
        },
        {
            "id": "p1_technology",
            "title": "Daily Technology & Smartphones",
            "questions": [
                "How often do you use your smartphone during a typical weekday?",
                "Which apps or digital tools help you most with learning or work?",
                "Do you ever take breaks from screens on weekends?",
                "How has mobile internet changed the way people keep in touch?"
            ],
            "beginner_hints": [
                "Adverbs: virtually indispensable, occasionally overwhelming, constantly connected",
                "Link: 'Even though notifications are helpful, they can disrupt deep focus.'"
            ]
        },
        {
            "id": "p1_health",
            "title": "Daily Routine, Sleep & Fitness",
            "questions": [
                "Do you consider yourself a morning person or a night owl?",
                "What kind of physical exercise do you enjoy doing regularly?",
                "Is it easy to find healthy meals near your workplace or college?",
                "How do you usually unwind after a stressful day?"
            ],
            "beginner_hints": [
                "Vocab: brisk walk, balanced diet, recharge my batteries, sedentary job",
                "Grammar: 'To be honest, I used to skip breakfast, whereas now I...' "
            ]
        },
        {
            "id": "p1_travel",
            "title": "Travel & Public Commuting",
            "questions": [
                "How do you usually travel to work or university each day?",
                "Do you enjoy long train or bus journeys?",
                "What makes a city enjoyable for tourists to explore on foot?",
                "Would you like to visit a foreign country you have never seen?"
            ],
            "beginner_hints": [
                "Article rule: 'travel by bus / by train / on foot' (ZERO article!)",
                "Pronoun/Adjective: 'The metro is far cleaner and more punctual than driving.'"
            ]
        },
        {
            "id": "p1_food",
            "title": "Food, Cooking & Cafés",
            "questions": [
                "Do you enjoy cooking meals at home or eating out?",
                "Has your diet changed compared with when you were younger?",
                "Why are independent cafés so popular among students today?",
                "Are traditional dishes still popular in your family?"
            ],
            "beginner_hints": [
                "Quantifiers: 'less processed sugar', 'fewer takeaway meals'",
                "Reaction: 'Oh, definitely! Homemade food is not only healthier but also far cheaper.'"
            ]
        }
    ],
    "part2": [
        {
            "id": "p2_skill",
            "title": "A Useful Skill You Learned Recently",
            "cue_card": "Describe a useful practical skill you learned recently.",
            "bullets": [
                "what the skill is and why you decided to learn it",
                "how and from whom you learned it",
                "what difficulties you faced at the beginning",
                "and explain how this skill helps you in daily life or work."
            ],
            "part3_followups": [
                "Why do some adults find it harder to learn new practical skills than children?",
                "Is learning from online videos as effective as learning from a human mentor?",
                "Which practical skills will become most valuable in the workplace over the next twenty years?"
            ],
            "beginner_hints": [
                "Structure: Scene (Past Simple) -> Turning point ('Initially... Gradually...') -> Result ('Not only did it...').",
                "Spoken twist: 'Believe it or not, at first I struggled with...'",
                "Target length: 180–250 words (~90–120 seconds)."
            ]
        },
        {
            "id": "p2_transport",
            "title": "An Unforgettable Public Transport Journey",
            "cue_card": "Describe a memorable journey you made using public transport.",
            "bullets": [
                "where you were travelling and why",
                "what type of transport you used",
                "what happened during the journey",
                "and explain why you still remember this trip clearly."
            ],
            "part3_followups": [
                "Why do many commuters still prefer private cars even when trains are faster?",
                "Should city governments make public buses completely free for residents?",
                "How might driverless electric shuttles reshape urban commuting?"
            ],
            "beginner_hints": [
                "Article check: 'travelled by train / by bus' (NO 'the'!), 'caught the 8:00 train'.",
                "Use past continuous + past simple: 'While we were crossing..., the scenery...'",
                "Use '-ed' vs '-ing': 'I felt amazed by the breathtaking scenery.'"
            ]
        },
        {
            "id": "p2_city_change",
            "title": "A Positive Change in Your Local Area",
            "cue_card": "Describe a positive change that took place in your city or town.",
            "bullets": [
                "what the change was and where it happened",
                "when it was introduced",
                "how local residents reacted to it",
                "and explain how it has improved community life."
            ],
            "part3_followups": [
                "Should local residents have a direct vote before major urban developments begin?",
                "How can cities balance modern housing construction with preserving green spaces?",
                "Do historic buildings still hold value in rapidly growing megacities?"
            ],
            "beginner_hints": [
                "Great passive practice: 'The old car park was converted into a pedestrian plaza.'",
                "Part 3 opener: 'Hmm, that's a really interesting question. Arguably,...'"
            ]
        },
        {
            "id": "p2_teacher",
            "title": "A Teacher or Mentor Who Inspired You",
            "cue_card": "Describe a teacher, lecturer, or mentor who had a positive influence on you.",
            "bullets": [
                "who this person was and how you met them",
                "what subject or skill they taught you",
                "what made their teaching style special",
                "and explain how they shaped your confidence or goals."
            ],
            "part3_followups": [
                "What personal qualities distinguish an inspiring educator from an average one?",
                "Can AI tutoring tools ever replace human encouragement in classrooms?",
                "Why do many countries struggle to attract graduates into school teaching?"
            ],
            "beginner_hints": [
                "Relative clauses: 'She was a mentor whose patience completely changed my attitude.'",
                "Part 3 hedging: 'While AI tools can explain formulas quickly, they cannot empathize...'"
            ]
        },
        {
            "id": "p2_park_library",
            "title": "A Quiet Public Place You Enjoy Visiting",
            "cue_card": "Describe a quiet public place (such as a library, park, or museum) where you like to spend time.",
            "bullets": [
                "where this place is and how often you visit",
                "what facilities or atmosphere it offers",
                "what you usually do while you are there",
                "and explain why you find this place refreshing."
            ],
            "part3_followups": [
                "Why are free public spaces like libraries and parks becoming rarer in dense cities?",
                "Do young people still value quiet reading rooms in an age of smartphones?",
                "Should municipalities spend more on green parks or indoor sports centres?"
            ],
            "beginner_hints": [
                "Adjectives: tranquil, sunlit, spacious, welcoming, conducive to deep focus",
                "Article check: 'visit the central library / relax in Ø green parks'"
            ]
        },
        {
            "id": "p2_decision",
            "title": "An Important Academic or Career Decision",
            "cue_card": "Describe an important decision you had to make about your studies or work.",
            "bullets": [
                "what the decision was and what options you considered",
                "who gave you advice at that time",
                "whether it was difficult to decide",
                "and explain how you feel about that decision today."
            ],
            "part3_followups": [
                "Why do young adults often feel overwhelmed when choosing a university major?",
                "Should teenagers gain practical work experience before entering higher education?",
                "How does rapid automation make lifelong career retraining essential?"
            ],
            "beginner_hints": [
                "Uncountable noun check: 'gave me valuable advice / pieces of advice' (never *advices!).",
                "Conjunctions: 'Although the transition felt daunting, it proved worthwhile.'"
            ]
        }
    ]
}

# Append expansion speaking topics (Part 1: 8 -> 24, Part 2: 6 -> 20).
SPEAKING_TOPICS["part1"].extend(SPEAKING_P1_EXTRA)
SPEAKING_TOPICS["part2"].extend(SPEAKING_P2_EXTRA)

# 80 Curated Grammar Drills (10 per PDF Module: 01, 02, 03, 04, 05, 07, 08, 09)
GRAMMAR_DRILLS = [
    # 01 - Nouns (10)
    {"id": "g01_1", "topic": "01 - Nouns", "q": "The government must gather more ______ before changing tax laws.", "options": ["informations", "information", "an information", "data points is"], "ans": "information", "exp": "'Information' is strictly uncountable — never add '-s' or 'a/an'."},
    {"id": "g01_2", "topic": "01 - Nouns", "q": "The number of full-time university applicants ______ risen since 2020.", "options": ["have", "has", "were", "are"], "ans": "has", "exp": "'The number of + plural noun' refers to one figure and takes a singular verb ('has')."},
    {"id": "g01_3", "topic": "01 - Nouns", "q": "Several unexplained atmospheric ______ were recorded by the weather station.", "options": ["phenomenon", "phenomenons", "phenomena", "phenomenas"], "ans": "phenomena", "exp": "Greek noun 'phenomenon' forms its plural as 'phenomena'."},
    {"id": "g01_4", "topic": "01 - Nouns", "q": "Expanding metro lines led to ______ traffic congestion across central districts.", "options": ["fewer", "many", "less", "a large number of"], "ans": "less", "exp": "'Congestion' is uncountable, so pair it with 'less' (use 'fewer' for countables)."},
    {"id": "g01_5", "topic": "01 - Nouns", "q": "Nearly 65 ______ of recycled glass came from domestic households.", "options": ["percents", "percent", "percentages", "a percent"], "ans": "percent", "exp": "'Percent' never takes a plural '-s' after a number."},
    {"id": "g01_6", "topic": "01 - Nouns", "q": "Hospitals urgently need modern diagnostic ______ to cut waiting lists.", "options": ["equipments", "an equipment", "equipment", "many equipment"], "ans": "equipment", "exp": "'Equipment' is strictly uncountable in IELTS Academic English."},
    {"id": "g01_7", "topic": "01 - Nouns", "q": "Candidates are evaluated against four strict grading ______.", "options": ["criterias", "criterion", "criteria", "criterions"], "ans": "criteria", "exp": "Singular 'criterion' becomes plural 'criteria' (never 'criterias')."},
    {"id": "g01_8", "topic": "01 - Nouns", "q": "A growing number of universities ______ fully online degrees today.", "options": ["offers", "offer", "is offering", "has offered"], "ans": "offer", "exp": "'A growing number of + plural' means 'several/many' and takes a PLURAL verb ('offer')."},
    {"id": "g01_9", "topic": "01 - Nouns", "q": "The city council approved a ______ urban transport strategy.", "options": ["five-years", "five-year", "five years", "five year's"], "ans": "five-year", "exp": "Nouns inside hyphenated compound modifiers before a noun stay singular."},
    {"id": "g01_10", "topic": "01 - Nouns", "q": "Recent economic ______ regarding youth employment is encouraging.", "options": ["news are", "newses are", "news is", "a news is"], "ans": "news is", "exp": "'News' ends in '-s' yet is always uncountable and takes a singular verb ('is')."},

    # 02 - Pronouns (10)
    {"id": "g02_1", "topic": "02 - Pronouns", "q": "The municipal council updated ______ emergency flood plan in 2024.", "options": ["it's", "its", "their's", "his"], "ans": "its", "exp": "Possessive 'its' has NO apostrophe ('it's' means 'it is')."},
    {"id": "g02_2", "topic": "02 - Pronouns", "q": "Solar capacity in Germany far exceeded ______ of neighbouring Austria.", "options": ["those", "that", "which", "what"], "ans": "that", "exp": "'that of' replaces a singular/uncountable noun phrase ('solar capacity')."},
    {"id": "g02_3", "topic": "02 - Pronouns", "q": "Public libraries, ______ provide free digital access, remain essential for communities.", "options": ["that", "who", "which", "what"], "ans": "which", "exp": "Non-defining clauses set off by commas MUST use 'which' (never 'that')."},
    {"id": "g02_4", "topic": "02 - Pronouns", "q": "Neither of the two proposed transport policies ______ rural isolation.", "options": ["solve", "solves", "are solving", "have solved"], "ans": "solves", "exp": "'Neither of + plural noun' formally takes a singular verb ('solves')."},
    {"id": "g02_5", "topic": "02 - Pronouns", "q": "Tuition costs in private colleges exceed ______ of state-funded universities.", "options": ["that", "those", "this", "them"], "ans": "those", "exp": "Use 'those of' to replace a PLURAL noun phrase ('tuition costs')."},
    {"id": "g02_6", "topic": "02 - Pronouns", "q": "Coastal nations ______ economies rely on tourism face severe climate risks.", "options": ["who's", "which", "whose", "whom"], "ans": "whose", "exp": "'Whose' shows possession for people, countries, and organizations alike."},
    {"id": "g02_7", "topic": "02 - Pronouns", "q": "The study interviewed 400 nurses, nearly half of ______ worked night shifts.", "options": ["which", "that", "who", "whom"], "ans": "whom", "exp": "Immediately after a preposition ('of'), use 'whom' for people."},
    {"id": "g02_8", "topic": "02 - Pronouns", "q": "Youth unemployment jumped to 22%, ______ triggered nationwide retraining schemes.", "options": ["what", "that", "which", "it"], "ans": "which", "exp": "Sentence-level ', which' refers back to the entire preceding event."},
    {"id": "g02_9", "topic": "02 - Pronouns", "q": "______ is widely recognized that early childhood literacy raises adult earnings.", "options": ["There", "That", "It", "What"], "ans": "It", "exp": "Preparatory dummy subject 'It is widely recognized that...' keeps essays formal."},
    {"id": "g02_10", "topic": "02 - Pronouns", "q": "Public transit is cheap and green; however, ______ alone cannot serve remote farms.", "options": ["they", "it", "these", "its"], "ans": "it", "exp": "Uncountable singular antecedent 'Public transit' takes singular pronoun 'it'."},

    # 03 - Verbs (10)
    {"id": "g03_1", "topic": "03 - Verbs", "q": "Between 2012 and 2022, global solar electricity output ______ sharply.", "options": ["raised", "rose", "was risen", "raising"], "ans": "rose", "exp": "'Rise' (rose/risen) is intransitive; 'raise' requires a direct object."},
    {"id": "g03_2", "topic": "03 - Verbs", "q": "Cities can curb particulate smog by ______ electric bus fleets.", "options": ["expand", "to expand", "expanding", "expanded"], "ans": "expanding", "exp": "Verbs immediately following a preposition ('by') must take '-ing'."},
    {"id": "g03_3", "topic": "03 - Verbs", "q": "Once the sorted glass ______ crushed into cullet, it enters the furnace.", "options": ["has been", "are", "is been", "has"], "ans": "has been", "exp": "Process diagrams use Present Perfect Passive ('has been + V3') for completed stages."},
    {"id": "g03_4", "topic": "03 - Verbs", "q": "Planners should avoid ______ residential towers inside high-risk floodplains.", "options": ["to build", "build", "building", "built"], "ans": "building", "exp": "'Avoid' is strictly followed by a gerund (-ing)."},
    {"id": "g03_5", "topic": "03 - Verbs", "q": "A sudden contraction in air passenger numbers ______ in early 2020.", "options": ["was occurred", "occurred", "occurring", "was happened"], "ans": "occurred", "exp": "'Occur' and 'happen' are intransitive and can NEVER be passive."},
    {"id": "g03_6", "topic": "03 - Verbs", "q": "Remote collaboration tools enable employees ______ flexibly from home.", "options": ["working", "work", "to work", "worked"], "ans": "to work", "exp": "Pattern: enable/allow + object + 'to + V1'."},
    {"id": "g03_7", "topic": "03 - Verbs", "q": "By 2050, global urban populations ______ nearly seven billion.", "options": ["reached", "will have reached", "has reached", "reaching"], "ans": "will have reached", "exp": "Future milestone ('By 2050') pairs cleanly with Future Perfect ('will have + V3')."},
    {"id": "g03_8", "topic": "03 - Verbs", "q": "This survey ______ interviews with over 1,200 urban commuters.", "options": ["is consisted of", "consists of", "is consisting of", "consisted by"], "ans": "consists of", "exp": "'Consist of' is stative and active (never passive or continuous '-ing')."},
    {"id": "g03_9", "topic": "03 - Verbs", "q": "By 2018, the national literacy rate had already ______ above 95%.", "options": ["rose", "risen", "raised", "raise"], "ans": "risen", "exp": "Past Perfect requires past participle V3 ('risen', not V2 'rose')."},
    {"id": "g03_10", "topic": "03 - Verbs", "q": "If municipalities ______ heavily in tramways, traffic congestion would ease.", "options": ["invest", "invested", "will invest", "would invest"], "ans": "invested", "exp": "2nd Conditional hypothetical policy: 'If + Past Simple, ... would + V1'."},

    # 04 - Adjectives (10)
    {"id": "g04_1", "topic": "04 - Adjectives", "q": "Housing in Tokyo was nearly twice ______ as in regional towns.", "options": ["more expensive", "as expensive", "expensiver", "most expensive"], "ans": "as expensive", "exp": "Multiplier comparison pattern: 'twice as [adjective] as'."},
    {"id": "g04_2", "topic": "04 - Adjectives", "q": "Prolonged exposure to highway noise is detrimental ______ sleep quality.", "options": ["for", "with", "to", "on"], "ans": "to", "exp": "Collocation: 'detrimental to'."},
    {"id": "g04_3", "topic": "04 - Adjectives", "q": "Many rural commuters felt ______ by repeated winter rail cancellations.", "options": ["frustrating", "frustrated", "frustrate", "frustration"], "ans": "frustrated", "exp": "People feeling an emotion take '-ed' ('frustrated')."},
    {"id": "g04_4", "topic": "04 - Adjectives", "q": "Clean drinking water is ______ essential for lowering infant mortality.", "options": ["very", "fairly", "absolutely", "slightly"], "ans": "absolutely", "exp": "Non-gradable extreme adjectives ('essential') take 'absolutely/utterly', not 'very'."},
    {"id": "g04_5", "topic": "04 - Adjectives", "q": "Between 2015 and 2019, unemployment remained ______ at around 4.2%.", "options": ["steadily", "steady", "steadiness", "more steady"], "ans": "steady", "exp": "Linking verb 'remained' takes an adjective ('steady'), not an adverb."},
    {"id": "g04_6", "topic": "04 - Adjectives", "q": "Small coastal islands are particularly vulnerable ______ rising sea levels.", "options": ["for", "to", "with", "from"], "ans": "to", "exp": "Collocation: 'vulnerable to'."},
    {"id": "g04_7", "topic": "04 - Adjectives", "q": "The longitudinal report uncovered ______ in the dietary dataset.", "options": ["important something", "something important", "importants things", "a something important"], "ans": "something important", "exp": "Adjectives follow indefinite pronouns ('something/nothing + adjective')."},
    {"id": "g04_8", "topic": "04 - Adjectives", "q": "Germany recorded ______ recycling rate among all surveyed EU members.", "options": ["by far the highest", "the far highest", "more higher", "highest"], "ans": "by far the highest", "exp": "Superlative intensifier frame: 'by far the + superlative'."},
    {"id": "g04_9", "topic": "04 - Adjectives", "q": "Solar rooftop installations have become far more ______ for families.", "options": ["economic", "economical", "economics", "economically"], "ans": "economical", "exp": "'Economical' means cost-saving/budget-friendly ('economic' refers to the economy)."},
    {"id": "g04_10", "topic": "04 - Adjectives", "q": "We require ______ empirical research before banning these food additives.", "options": ["farther", "further", "furthest", "more far"], "ans": "further", "exp": "Use 'further' for abstract additional degree ('further research'); 'farther' is physical distance."},

    # 05 - Adverbs (10)
    {"id": "g05_1", "topic": "05 - Adverbs", "q": "Fuel costs climbed ______ throughout the final quarter of 2021.", "options": ["steady", "steadily", "steadiness", "fastly"], "ans": "steadily", "exp": "Action verb 'climbed' requires an adverb (-ly); y -> ily."},
    {"id": "g05_2", "topic": "05 - Adverbs", "q": "Remote villages have ______ any access to high-speed fibre broadband.", "options": ["hard", "hardly", "lately", "nearly"], "ans": "hardly", "exp": "'Hardly any' means almost none / barely."},
    {"id": "g05_3", "topic": "05 - Adverbs", "q": "Solar power reduces emissions______ however, battery storage remains costly.", "options": [", ", "; ", " and ", " : "], "ans": "; ", "exp": "Conjunctive adverbs ('however, therefore') require a semicolon (;) before them."},
    {"id": "g05_4", "topic": "05 - Adverbs", "q": "Rarely ______ policymakers agree unanimously on carbon taxation.", "options": ["do", "are", "does", "have been"], "ans": "do", "exp": "Fronted negative adverb 'Rarely' triggers auxiliary inversion ('Rarely do policymakers...')."},
    {"id": "g05_5", "topic": "05 - Adverbs", "q": "Wind and solar accounted for 19% and 28% of green power, ______.", "options": ["respectful", "respecting", "respectively", "respective"], "ans": "respectively", "exp": "', respectively' matches two figures in order to two earlier categories."},
    {"id": "g05_6", "topic": "05 - Adverbs", "q": "The audit findings were ______ debated during the parliamentary session.", "options": ["publically", "publicly", "public", "publics"], "ans": "publicly", "exp": "Spelling exception: 'public' -> 'publicly' (no '-al-')."},
    {"id": "g05_7", "topic": "05 - Adverbs", "q": "Electric bike adoption has expanded ______ faster in dense capitals.", "options": ["very", "considerably", "too much", "fairly much"], "ans": "considerably", "exp": "Never use 'very' before a comparative ('faster'); use 'far / much / considerably'."},
    {"id": "g05_8", "topic": "05 - Adverbs", "q": "______, building wider highways often induces extra traffic and worsens delays.", "options": ["Hardly", "Paradoxically", "Fastly", "Respectively"], "ans": "Paradoxically", "exp": "'Paradoxically,' introduces a surprising, seemingly contradictory outcome."},
    {"id": "g05_9", "topic": "05 - Adverbs", "q": "Which sentence places the adverb WITHOUT splitting verb and object?", "options": ["Cities must regulate strictly emissions.", "Cities must strictly regulate emissions.", "Cities strictly must emissions regulate.", "Must cities regulate strictly emissions?"], "ans": "Cities must strictly regulate emissions.", "exp": "Never insert a manner adverb between a verb ('regulate') and its object ('emissions')."},
    {"id": "g05_10", "topic": "05 - Adverbs", "q": "Cities taxed plastic bags, ______ encouraging shoppers to bring reusable totes.", "options": ["thereby", "however", "nevertheless", "conversely"], "ans": "thereby", "exp": "', thereby + V-ing' links a policy action cleanly to its result."},

    # 07 - Articles (10)
    {"id": "g07_1", "topic": "07 - Articles", "q": "Completing ______ MBA abroad requires ______ honest assessment of career goals.", "options": ["a / a", "an / an", "a / an", "an / a"], "ans": "an / an", "exp": "'M' begins with vowel sound /em/ ('an MBA'); 'honest' has silent 'h' ('an honest')."},
    {"id": "g07_2", "topic": "07 - Articles", "q": "______ renewable energy is crucial for fighting ______ climate change.", "options": ["The / the", "Ø / Ø", "The / Ø", "A / the"], "ans": "Ø / Ø", "exp": "General uncountable concepts take zero article (Ø)."},
    {"id": "g07_3", "topic": "07 - Articles", "q": "In 2020, ______ Netherlands generated twice as much wind power as Spain.", "options": ["a", "Ø", "the", "an"], "ans": "the", "exp": "Plural country names (the Netherlands, the UK, the USA) require 'the'."},
    {"id": "g07_4", "topic": "07 - Articles", "q": "Nearly 60% of residents commute to the city centre by ______ train.", "options": ["the", "a", "an", "Ø"], "ans": "Ø", "exp": "'by + transport mode' (by train, by bus, by car) takes zero article."},
    {"id": "g07_5", "topic": "07 - Articles", "q": "Obtaining ______ university degree gives graduates ______ unique competitive edge.", "options": ["an / an", "a / a", "an / a", "a / an"], "ans": "a / a", "exp": "Both 'university' and 'unique' begin with consonant sound /j/ ('yoo') -> 'a'."},
    {"id": "g07_6", "topic": "07 - Articles", "q": "______ proportion of elderly citizens living alone climbed steadily.", "options": ["A", "The", "Ø", "An"], "ans": "The", "exp": "Defined statistical noun ('proportion of elderly citizens') requires 'The'."},
    {"id": "g07_7", "topic": "07 - Articles", "q": "Despite billion-dollar spending, ______ progress was made on rural rail lines. (negative scarcity)", "options": ["a little", "little", "few", "a few"], "ans": "little", "exp": "'little' (no 'a') + uncountable 'progress' expresses negative scarcity ('hardly any')."},
    {"id": "g07_8", "topic": "07 - Articles", "q": "Public funding should protect ______ unemployed during economic recessions.", "options": ["an", "Ø", "the", "a"], "ans": "the", "exp": "'the + adjective' ('the unemployed, the elderly') refers to a social group collectively."},
    {"id": "g07_9", "topic": "07 - Articles", "q": "______ stricter the emission limits, ______ faster companies innovate cleanly.", "options": ["A / a", "The / the", "Ø / Ø", "The / a"], "ans": "The / the", "exp": "Double comparative pattern requires 'the' before both clauses."},
    {"id": "g07_10", "topic": "07 - Articles", "q": "In ______ long run, preventive nutrition saves far more than emergency surgery.", "options": ["a", "Ø", "the", "an"], "ans": "the", "exp": "Fixed academic idiom: 'in the long run'."},

    # 08 - Conjunctions (10)
    {"id": "g08_1", "topic": "08 - Conjunctions", "q": "______ strict plastic levies, packaging waste rose slightly in December.", "options": ["Although", "Despite", "However", "Whereas"], "ans": "Despite", "exp": "'strict plastic levies' is a noun phrase -> preposition 'Despite' (not 'Although')."},
    {"id": "g08_2", "topic": "08 - Conjunctions", "q": "Coal demand fell steadily, ______ solar generation doubled over the decade.", "options": ["despite", "whereas", "because of", "therefore"], "ans": "whereas", "exp": "'whereas' joins a contrasting Subject+Verb clause after a comma."},
    {"id": "g08_3", "topic": "08 - Conjunctions", "q": "Airfares rose ______ rapidly that regional tourism contracted sharply.", "options": ["such", "so", "too", "very"], "ans": "so", "exp": "'so + adverb/adjective + that' result clause."},
    {"id": "g08_4", "topic": "08 - Conjunctions", "q": "Once ______ in rotary kilns, the dried clay bricks are cooled gradually.", "options": ["firing", "fired", "have fired", "are fire"], "ans": "fired", "exp": "Reduced passive time clause (= Once they are fired) keeps V3 'fired'."},
    {"id": "g08_5", "topic": "08 - Conjunctions", "q": "______ tuition is rising rapidly, university enrolment remains high. (No 'but'!)", "options": ["Although", "Despite", "Because of", "However"], "ans": "Although", "exp": "Full S+V clause follows -> 'Although' (never add 'but' later!)."},
    {"id": "g08_6", "topic": "08 - Conjunctions", "q": "Air quality will keep deteriorating ______ factories switch to clean filters.", "options": ["if", "unless", "provided", "despite"], "ans": "unless", "exp": "'Unless' means 'if not' and matches the negative warning."},
    {"id": "g08_7", "topic": "08 - Conjunctions", "q": "The policy did not lower urban rents, ______ did it expand affordable housing.", "options": ["or", "nor", "and", "yet"], "ans": "nor", "exp": "Negative addition with auxiliary inversion ('nor did it...') requires 'nor'."},
    {"id": "g08_8", "topic": "08 - Conjunctions", "q": "Neither the ministry nor local mayors ______ cutting evening bus routes.", "options": ["supports", "support", "is supporting", "has supported"], "ans": "support", "exp": "Proximity rule matches the closer plural noun 'local mayors'."},
    {"id": "g08_9", "topic": "08 - Conjunctions", "q": "Urban parks filter particulate dust, lower street heat, and ______ stress.", "options": ["reducing", "to reduce", "reduce", "reduces"], "ans": "reduce", "exp": "Parallelism: 'filter..., lower..., and reduce...' (all plural base verbs)."},
    {"id": "g08_10", "topic": "08 - Conjunctions", "q": "Housing became ______ an acute crisis that young teachers left the city.", "options": ["so", "such", "too", "very"], "ans": "such", "exp": "'such + a/an + adjective + noun + that' result clause."},

    # 09 - Interjections (10)
    {"id": "g09_1", "topic": "09 - Interjections", "q": "Which formal replacement is best for 'Wow!' in an IELTS Writing Task 2 essay?", "options": ["Oh my!", "Strikingly,", "Hey,", "Honestly!"], "ans": "Strikingly,", "exp": "Academic Writing forbids conversational interjections; use formal stance adverbs like 'Strikingly,'."},
    {"id": "g09_2", "topic": "09 - Interjections", "q": "Listening Trap: 'The workshop is in Room 104 — oh, hang on, we moved to 208.' Answer?", "options": ["104", "208", "104 or 208", "Cancelled"], "ans": "208", "exp": "'oh, hang on' is a Listening self-correction interjection reversing 104 to 208."},
    {"id": "g09_3", "topic": "09 - Interjections", "q": "Replace 'Alas!' formally in Task 2: '______, rural clinics still face staff shortages.'", "options": ["Oops!", "Regrettably,", "Phew,", "Hey,"], "ans": "Regrettably,", "exp": "'Regrettably,' expresses formal academic concern without theatrical tone."},
    {"id": "g09_4", "topic": "09 - Interjections", "q": "Replace 'Well,' in a Task 2 conclusion: '______, targeted subsidies outweigh tax cuts.'", "options": ["Indeed,", "Oh dear,", "Come on,", "Look,"], "ans": "Indeed,", "exp": "'Indeed,' provides formal confirmation in essays instead of chatty 'Well,'."},
    {"id": "g09_5", "topic": "09 - Interjections", "q": "Which punctuation is correct for a mild introductory interjection in dialogue?", "options": ["Hmm! let me think.", "Hmm, let me think.", "Hmm; let me think.", "Hmm let me think."], "ans": "Hmm, let me think.", "exp": "Mild hesitation uses a comma + lowercase continuation."},
    {"id": "g09_6", "topic": "09 - Interjections", "q": "Which punctuation is correct after a strong sudden burst?", "options": ["Oops! i missed the bus.", "Oops! I missed the bus.", "Oops, I missed the bus!", "Oops I missed the bus."], "ans": "Oops! I missed the bus.", "exp": "An exclamation mark ends the burst; capitalize the next word."},
    {"id": "g09_7", "topic": "09 - Interjections", "q": "In Speaking Part 3, what replaces dead silence ('uhh...') best on a hard question?", "options": ["I don't know!", "Hmm, that's a thought-provoking question...", "Oops, skip!", "Alas!"], "ans": "Hmm, that's a thought-provoking question...", "exp": "Natural reflection openers buy thinking time gracefully for Band 8 Fluency."},
    {"id": "g09_8", "topic": "09 - Interjections", "q": "Listening Part 3: 'Tutor: Was sample bias the issue? Student: Spot on!' What does 'Spot on!' mean?", "options": ["Strongly disagrees", "Completely agrees", "Unsure", "Missed the class"], "ans": "Completely agrees", "exp": "'Spot on!' is British/IELTS spoken idiom confirming 100% agreement."},
    {"id": "g09_9", "topic": "09 - Interjections", "q": "Replace 'Believe it or not,' in Task 1: '______, wind output tripled in five years.'", "options": ["Wow,", "Notably,", "Hey,", "Phew,"], "ans": "Notably,", "exp": "'Notably,' / 'Remarkably,' keeps Task 1 objective and formal."},
    {"id": "g09_10", "topic": "09 - Interjections", "q": "Listening Trap: 'Bring £15 cash — oops, sorry, students pay £9.' Student fee?", "options": ["£15", "£9", "£24", "Free"], "ans": "£9", "exp": "'oops, sorry' immediately replaces the first distractor amount."}
]

# Append the 1,000-drill expansion bank (modules 01-09 extended, 06 added, 10-25 new).
GRAMMAR_DRILLS = GRAMMAR_DRILLS + GRAMMAR_BANK_EXTRA

WRITING_PROMPTS = [
    {
        "id": "w_t2_rail",
        "type": "Task 2 (Opinion)",
        "minutes": 40,
        "min_words": 250,
        "prompt": "Some people think governments should spend public money on railways rather than roads. To what extent do you agree or disagree?",
        "hints": "Thesis: Clear stance. Body 1: Railways cut carbon emissions & induced congestion. Body 2: Roads still needed for rural/freight links. Avoid *the people, use 'commuters/infrastructure'."
    },
    {
        "id": "w_t2_remote",
        "type": "Task 2 (Advantages / Disadvantages)",
        "minutes": 40,
        "min_words": 250,
        "prompt": "Many companies now allow employees to work from home several days a week. Do the advantages of this trend outweigh the disadvantages?",
        "hints": "Advantages: zero commute stress, flexible family balance. Disadvantages: weakened mentoring & eroded work-life boundaries. Use 'Whereas...,'; semicolon + 'nevertheless,'."
    },
    {
        "id": "w_t2_tuition",
        "type": "Task 2 (Discussion — Both Views)",
        "minutes": 40,
        "min_words": 250,
        "prompt": "Some argue university education should be free for all citizens, while others believe students should pay tuition fees. Discuss both views and give your own opinion.",
        "hints": "View 1: Social mobility & skilled workforce. View 2: Financial strain on state budgets / affluent students subsidized. Use 'Those who contend...' + 'Admittedly,'."
    },
    {
        "id": "w_t2_sugar",
        "type": "Task 2 (Problem & Solution)",
        "minutes": 40,
        "min_words": 250,
        "prompt": "Childhood obesity is rising rapidly in many nations. What are the primary causes of this trend, and what measures can governments take to tackle it?",
        "hints": "Causes: ultra-processed diets, sedentary screen habits. Solutions: excise sugar levies, school nutrition programmes. Hedging: 'may contribute to', 'can curb'."
    },
    {
        "id": "w_t2_ai",
        "type": "Task 2 (Two-Part Question)",
        "minutes": 40,
        "min_words": 250,
        "prompt": "Artificial intelligence is automating many routine office and factory roles. Why is this happening so quickly, and is this a positive or negative development overall?",
        "hints": "Why: lower computing costs & competitive pressure. Evaluation: positive if paired with lifelong retraining ('Not only does AI boost efficiency, but...')."
    },
    {
        "id": "w_t1_energy",
        "type": "Task 1 (Bar/Table Trend)",
        "minutes": 20,
        "min_words": 150,
        "prompt": "Summarise the data: Percentage of electricity from Coal vs. Renewables in Country X — 2000: Coal 65%, Renewables 8%; 2010: Coal 52%, Renewables 18%; 2020: Coal 28%, Renewables 44%. Make relevant comparisons.",
        "hints": "Overview: Clear opposite trajectories (Coal halved; Renewables surged over fivefold). Past Simple throughout! Use 'whereas', 'twice as high as', 'respectively'."
    },
    {
        "id": "w_t1_transport",
        "type": "Task 1 (Comparative Table)",
        "minutes": 20,
        "min_words": 150,
        "prompt": "Summarise the table showing Commuter Mode Share (%) in City A (2005 vs 2022): Private Car: 58% -> 39%; Subway: 22% -> 37%; Bus: 15% -> 14%; Cycling: 5% -> 10%. Highlight main features and comparisons.",
        "hints": "Use 'the proportion of commuters', 'that of', 'remained virtually flat' (Bus 15%->14%), 'doubled' (Cycling 5%->10%)."
    },
    {
        "id": "w_t1_process",
        "type": "Task 1 (Process Diagram)",
        "minutes": 20,
        "min_words": 150,
        "prompt": "Describe the 6-stage Glass Recycling Process: (1) Used bottles collected from bins -> (2) Transported by lorry -> (3) Washed to remove labels -> (4) Sorted by colour (clear, green, brown) -> (5) Crushed into cullet & melted at 1,500°C -> (6) Moulded into new bottles.",
        "hints": "Mandatory Present Simple Passive ('are collected, is melted') + Present Perfect Passive ('Once the glass has been sorted...') + reduced clauses ('Once washed,')."
    },
    {
        "id": "w_t1_map",
        "type": "Task 1 (Map Comparison)",
        "minutes": 20,
        "min_words": 150,
        "prompt": "Describe changes to the coastal village of Ashport (1990 vs 2020): North: farmland replaced by a resort hotel; East: open forest cleared for a car park; South pier: extended into a yacht marina; West: small shops remained unchanged.",
        "hints": "Use Past Passive ('was replaced with, was converted into'), compass articles ('to the north of the village'), and 'a' (new) vs 'the' (existing)."
    },
    {
        "id": "w_t1_future",
        "type": "Task 1 (Future Projection Graph)",
        "minutes": 20,
        "min_words": 150,
        "prompt": "Summarise projected urban population share (%) from 2010 to 2050: Asia: 44% (2010) -> 51% (2025) -> 66% (2050); Europe: 73% (2010) -> 76% (2025) -> 84% (2050); Africa: 39% (2010) -> 46% (2025) -> 59% (2050).",
        "hints": "Mix Past Simple (2010), Present/Recent (2025), and Future Projections ('is projected to reach / will have climbed to' for 2050)."
    }
]

# Append the 30-prompt expansion bank (Task 1 + Task 2, all question types).
WRITING_PROMPTS = WRITING_PROMPTS + WRITING_BANK_EXTRA

READING_PASSAGES = [
    {
        "id": "r_sponge",
        "title": "1. Urban Sponge Cities & Flood Mitigation",
        "passage": (
            "For decades, municipal engineers drained storm rainwater away from city streets as rapidly as possible through sealed concrete pipes. "
            "Yet during extreme monsoon downpours, impermeable asphalt and concrete surfaces trigger sudden flash floods while wasting valuable freshwater. "
            "In response, cities such as Wuhan and Shanghai pioneered the 'sponge city' approach, replacing traditional pavements with porous tarmac, "
            "sunken rain gardens, and restored urban wetlands.\n\n"
            "Although permeable road surfaces demand a higher initial outlay than conventional concrete, long-term audits show substantial net savings "
            "through reduced flood-repair bills and replenished groundwater aquifers. Provided that drainage channels are cleaned before seasonal storms, "
            "sponge infrastructure can absorb over seventy percent of heavy rainfall locally."
        ),
        "questions": [
            {"id": "rq1", "q": "True / False / Not Given: Conventional concrete storm pipes store rainwater underground for dry seasons.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Paragraph 1 states concrete surfaces 'trigger sudden flash floods while wasting valuable freshwater'."},
            {"id": "rq2", "q": "True / False / Not Given: Porous road surfaces cost less upfront to build than standard concrete.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Paragraph 2 says permeable surfaces 'demand a higher initial outlay than conventional concrete'."},
            {"id": "rq3", "q": "True / False / Not Given: Every Chinese city has completely replaced all asphalt roads with wetlands.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "Wuhan and Shanghai pioneered it; universal nationwide replacement is never mentioned."},
            {"id": "rq4", "q": "Complete (ONE WORD): Regular cleaning of drainage ______ helps sponge cities absorb over 70% of storms.", "options": ["channels", "gardens", "aquifers", "tarmac"], "ans": "channels", "exp": "Matches 'Provided that drainage channels are cleaned before seasonal storms'."}
        ]
    },
    {
        "id": "r_vertical",
        "title": "2. Vertical Indoor Farming & Energy Limits",
        "passage": (
            "Traditional open-field agriculture depends heavily on predictable rainfall and vast tracts of arable land. Conversely, vertical indoor farms "
            "stack hydroponic trays inside climate-controlled warehouses, consuming roughly ninety-five percent less freshwater than conventional irrigation. "
            "Remarkably, LED lighting arrays tuned specifically to red and blue wavelengths enable leafy greens to mature nearly twice as fast as outdoor crops.\n\n"
            "Nevertheless, commercial viability remains sharply constrained by electricity expenses. Currently, vertical facilities grow predominantly "
            "fast-maturing herbs and lettuce, because staple grains such as wheat or rice would prove economically impractical under artificial lamps. "
            "Only by pairing indoor farms with cheap renewable microgrids can operators scale production affordably."
        ),
        "questions": [
            {"id": "r2q1", "q": "True / False / Not Given: Vertical indoor farms consume about 95% less freshwater than regular outdoor irrigation.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Matches 'consuming roughly ninety-five percent less freshwater than conventional irrigation'."},
            {"id": "r2q2", "q": "True / False / Not Given: Indoor warehouses currently supply most of the world's wheat and rice cheaply.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Paragraph 2 explicitly notes staple grains like wheat or rice are 'economically impractical under artificial lamps'."},
            {"id": "r2q3", "q": "True / False / Not Given: Red and blue LED lights eliminate the need for any nutrients in hydroponic water.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "LEDs speed crop maturity; nothing is stated about eliminating nutrients."},
            {"id": "r2q4", "q": "Grammar-in-Context: Why does the final sentence invert 'can operators' after 'Only by pairing...'?", "options": ["It is a question", "Fronted restrictive adverbial triggers inversion", "Spelling mistake", "Passive voice rule"], "ans": "Fronted restrictive adverbial triggers inversion", "exp": "'Only by + V-ing' at the start of a sentence forces auxiliary-subject inversion ('can operators scale')."}
        ]
    },
    {
        "id": "r_microplastics",
        "title": "3. Microplastics in Deep Ocean Trenches",
        "passage": (
            "Although coastal plastic litter attracts widespread media attention, marine biologists warn that microscopic synthetic fibres represent an "
            "even more pervasive hazard. These particles originate largely from domestic laundry cycles and degraded fishing nets, entering river systems "
            "before ocean currents transport them thousands of kilometres into abyssal trenches. Once ingested by zooplankton, microplastics enter the marine "
            "food web, accumulating in predator species whose tissues are later consumed by humans.\n\n"
            "Encouragingly, several engineering start-ups have developed washing-machine filters that capture up to ninety percent of shed fibres prior to drainage. "
            "France became the first nation to mandate such devices in all new appliances from 2025, a legislative precedent which environmental coalitions hope "
            "other European states will swiftly emulate."
        ),
        "questions": [
            {"id": "r3q1", "q": "Reference Tracking: What exact phrase in sentence 1 does 'These particles' refer back to?", "options": ["coastal plastic litter", "microscopic synthetic fibres", "media attention", "abyssal trenches"], "ans": "microscopic synthetic fibres", "exp": "Plural demonstrative 'These particles' refers to 'microscopic synthetic fibres'."},
            {"id": "r3q2", "q": "True / False / Not Given: Deep-sea microplastics originate solely from discarded commercial fishing nets.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Passage states they originate 'largely from domestic laundry cycles AND degraded fishing nets'."},
            {"id": "r3q3", "q": "True / False / Not Given: France plans to require fibre-trapping filters in all newly sold washing machines from 2025.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Matches 'mandate such devices in all new appliances from 2025'."},
            {"id": "r3q4", "q": "Grammar-in-Context: What does 'whose tissues' refer to in paragraph 1?", "options": ["zooplankton", "predator species", "humans", "rivers"], "ans": "predator species", "exp": "Relative possessive 'whose' follows immediately after 'predator species'."}
        ]
    },
    {
        "id": "r_tidal",
        "title": "4. Tidal Lagoon Power & Coastal Engineering",
        "passage": (
            "Whereas wind and solar output depends heavily on unpredictable weather, ocean tides follow lunar cycles so precisely that engineers can "
            "forecast electricity generation decades ahead. Despite this extraordinary predictability, tidal lagoons remain relatively rare worldwide. "
            "Not only do marine turbines require corrosion-resistant alloys, but coastal dams also face steep upfront civil-engineering bills.\n\n"
            "Nevertheless, Swansea Bay engineering studies suggest that once constructed, tidal lagoons operate reliably for over a century. Provided that "
            "ecological fish-pass corridors are integrated into the seawall, estuarine ecosystems can thrive alongside renewable power generation."
        ),
        "questions": [
            {"id": "r4q1", "q": "True / False / Not Given: Tidal electricity cannot be predicted reliably more than a week ahead.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Paragraph 1 says engineers can forecast generation 'decades ahead'."},
            {"id": "r4q2", "q": "True / False / Not Given: Coastal tidal dams have lower initial construction expenses than wind turbines.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Paragraph 1 mentions 'steep upfront civil-engineering bills' as a barrier."},
            {"id": "r4q3", "q": "True / False / Not Given: Tidal lagoons can generate electricity reliably for more than 100 years after completion.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Matches 'operate reliably for over a century'."},
            {"id": "r4q4", "q": "Conjunction Check: Why does paragraph 1 say 'Despite this extraordinary predictability' instead of 'Although'?", "options": ["Predictability is a noun phrase", "Although is past tense", "Despite needs a verb", "No difference"], "ans": "Predictability is a noun phrase", "exp": "'Despite' is a preposition taking a noun phrase; 'Although' requires Subject + Verb."}
        ]
    },
    {
        "id": "r_heat",
        "title": "5. Urban Heat Islands & Street Canopies",
        "passage": (
            "In densely populated metropolises, concrete pavements and dark asphalt rooftops absorb solar radiation throughout the afternoon and release heat "
            "slowly overnight. This well-documented phenomenon, known as the urban heat island effect, raises city-centre temperatures by up to four degrees "
            "Celsius above surrounding rural landscapes. Consequently, summer electricity demand for air conditioning escalates sharply, placing severe strain on ageing power grids.\n\n"
            "Recent urban analyses indicate that expanding tree canopies and installing reflective white rooftops represent cost-effective means of heat mitigation. "
            "In Melbourne, a municipal programme that planted three thousand street trees annually achieved measurable temperature reductions along pedestrian corridors "
            "while delivering additional benefits for air quality and mental wellbeing."
        ),
        "questions": [
            {"id": "r5q1", "q": "True / False / Not Given: Urban centres can remain up to 4°C warmer than nearby rural areas at night.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Asphalt releases heat slowly overnight, raising city temps up to 4°C above rural areas."},
            {"id": "r5q2", "q": "True / False / Not Given: Melbourne's tree-planting project replaced every air-conditioning unit in public offices.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "Passage mentions lower corridor temperatures and air quality benefits, not replacing office AC units."},
            {"id": "r5q3", "q": "Complete (TWO WORDS): Dark urban surfaces trap ______ during daylight hours.", "options": ["solar radiation", "tree canopies", "power grids", "rural landscapes"], "ans": "solar radiation", "exp": "Matches 'absorb solar radiation throughout the afternoon'."},
            {"id": "r5q4", "q": "Grammar Check: In 'cost-effective means of heat mitigation', is 'means' singular or plural here?", "options": ["Zero-plural noun (works for singular/plural)", "Uncountable typo", "Verb", "Adjective"], "ans": "Zero-plural noun (works for singular/plural)", "exp": "'Means' (like 'species' and 'series') keeps '-s' in both singular and plural."}
        ]
    }
]

# Append 15 further reading passages (curated set: 5 -> 20).
READING_PASSAGES = READING_PASSAGES + READING_BANK_EXTRA
