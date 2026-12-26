"""23 IELTS Listening Practice Dialogues: Part 3 (28-40) & Part 4 (41-50)."""

LISTENING_P3_P4 = [
    # PART 3 (28-40)
    {
        "id": "l28", "part": "Part 3", "title": "28. Academic Research Seminar Planning",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Dr. Patel asked whether we narrowed our paper to wave power or tidal lagoons."},
            {"speaker": "B", "voice": "female", "text": "Well, I initially drafted an outline on wave turbines, yet on second thoughts there's stronger UK data on tidal lagoons, so let's focus on tidal lagoons."},
            {"speaker": "A", "voice": "male", "text": "Spot on! When is the final bibliography due — the fourteenth of May?"},
            {"speaker": "B", "voice": "female", "text": "Wait a second — she emailed this morning extending the deadline from the fourteenth to the nineteenth of May."},
            {"speaker": "A", "voice": "male", "text": "Oh, brilliant! That gives us five extra days to proofread our grammar and articles."}
        ],
        "questions": [
            {"id": "l28q1", "q": "What final topic did the students choose?", "options": ["Wave turbines", "Tidal lagoons", "Solar rooftops"], "ans": "Tidal lagoons", "exp": "'on second thoughts' signals the pivot to tidal lagoons."},
            {"id": "l28q2", "q": "What is the updated bibliography deadline?", "options": ["14 May", "19 May", "5 May"], "ans": "19 May", "exp": "'Wait a second' gives the extended deadline."},
            {"id": "l28q3", "q": "Why did they pick that topic?", "options": ["Easier math", "Stronger UK data available", "Tutor assigned it"], "ans": "Stronger UK data available", "exp": "Explicitly stated by Speaker B."}
        ]
    },
    {
        "id": "l29", "part": "Part 3", "title": "29. Urban Transport Questionnaire Review",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Professor, we surveyed fifty university students about bus reliability. Is our sample size big enough?"},
            {"speaker": "B", "voice": "male", "text": "Size isn't the real flaw — if you only ask students near campus, you introduce huge selection bias! Try interviewing commuters at the central market too."},
            {"speaker": "A", "voice": "female", "text": "Aha, right! Should we keep the five-page printed survey?"},
            {"speaker": "B", "voice": "male", "text": "Whoa, nobody stops for five pages! Trim it to eight short multiple-choice items on a tablet."}
        ],
        "questions": [
            {"id": "l29q1", "q": "What is the professor's main criticism of the current survey?", "options": ["Sample size is too small", "Selection bias (only campus students)", "Wrong font"], "ans": "Selection bias (only campus students)", "exp": "'Size isn't the real flaw...'."},
            {"id": "l29q2", "q": "Where does the professor suggest finding additional respondents?", "options": ["Train museum", "Central market", "Online forum"], "ans": "Central market", "exp": "Reaches non-student commuters."},
            {"id": "l29q3", "q": "How should they redesign the questionnaire?", "options": ["Keep 5 printed pages", "8 short multiple-choice items on a tablet", "Open-ended essays"], "ans": "8 short multiple-choice items on a tablet", "exp": "'Trim it to eight short...'."}
        ]
    },
    {
        "id": "l30", "part": "Part 3", "title": "30. Psychology Sleep Study Feedback",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Maya, I thought blue-light phone filters would drastically boost participants' deep sleep, yet our control group slept just as deeply!"},
            {"speaker": "B", "voice": "female", "text": "Interesting! Maybe brightness didn't keep them awake — maybe emotional notifications and scrolling stimulated their brains regardless of screen colour."},
            {"speaker": "A", "voice": "male", "text": "Hmm, good hypothesis! Next trial, let's test putting phones outside the bedroom entirely for two weeks."}
        ],
        "questions": [
            {"id": "l30q1", "q": "What did the first sleep trial show about blue-light filters?", "options": ["Doubled deep sleep", "Control group slept equally deeply", "Caused headaches"], "ans": "Control group slept equally deeply", "exp": "No major difference from filters alone."},
            {"id": "l30q2", "q": "What alternative explanation does Maya propose?", "options": ["Room temperature", "Stimulating notifications & scrolling", "Caffeine at lunch"], "ans": "Stimulating notifications & scrolling", "exp": "Content kept brains stimulated."},
            {"id": "l30q3", "q": "What will they test in the next trial?", "options": ["New sunglasses", "Keeping phones outside the bedroom", "Early dinners"], "ans": "Keeping phones outside the bedroom", "exp": "Two-week phone-free bedroom test."}
        ]
    },
    {
        "id": "l31", "part": "Part 3", "title": "31. Architecture Studio Model Critique",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "I love your timber library roof, Ben! Though are those south-facing glass windows going to overheat the reading tables in July?"},
            {"speaker": "B", "voice": "male", "text": "Oh, fair point! I included roof vents, yet adding external wooden louvers will shade noon sunlight without blocking soft winter light."},
            {"speaker": "A", "voice": "female", "text": "Spot on! Also check your scale bar — you wrote 1:50 on the slide, whereas the cardboard model looks closer to 1:100."}
        ],
        "questions": [
            {"id": "l31q1", "q": "What design risk does Speaker A spot?", "options": ["Roof leaks", "Summer overheating from south glass", "Too dark inside"], "ans": "Summer overheating from south glass", "exp": "Solar heat gain in July."},
            {"id": "l31q2", "q": "How does Ben decide to fix the sunlight issue?", "options": ["Remove all windows", "Add external wooden louvers", "Paint glass black"], "ans": "Add external wooden louvers", "exp": "Shades noon sun while keeping winter light."},
            {"id": "l31q3", "q": "What error is on Ben's presentation slide?", "options": ["Wrong scale label (1:50 vs 1:100)", "Misspelled title", "Missing budget"], "ans": "Wrong scale label (1:50 vs 1:100)", "exp": "Model is 1:100."}
        ]
    },
    {
        "id": "l32", "part": "Part 3", "title": "32. Soil Microbe Lab Experiment",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Look at Dish B — why did mould contaminate our nitrogen-fixing bacteria?"},
            {"speaker": "B", "voice": "female", "text": "Wait, let's trace the steps. We sterilized the glass dishes at 121 degrees... oops, did we forget to flame the wire loop between transfers?"},
            {"speaker": "A", "voice": "male", "text": "Aha! That's it — I set the burner aside when the phone rang! Let's restart Dish B fresh tomorrow morning."}
        ],
        "questions": [
            {"id": "l32q1", "q": "What went wrong in Dish B?", "options": ["Wrong temperature", "Mould contamination", "Broken glass"], "ans": "Mould contamination", "exp": "Visible mould ruined the sample."},
            {"id": "l32q2", "q": "What caused the contamination?", "options": ["Forgot to flame the wire loop", "Expired agar", "Unwashed incubator"], "ans": "Forgot to flame the wire loop", "exp": "Distracted when phone rang."},
            {"id": "l32q3", "q": "What do they decide to do next?", "options": ["Keep Dish B data", "Restart Dish B fresh tomorrow", "Cancel project"], "ans": "Restart Dish B fresh tomorrow", "exp": "Clean repeat required."}
        ]
    },
    {
        "id": "l33", "part": "Part 3", "title": "33. Economics Essay Structure Tutorial",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Dr. Kim, I spent twelve hundred words summarizing the 2008 banking history before reaching my thesis on fintech!"},
            {"speaker": "B", "voice": "male", "text": "Aha — that's classic top-heavy framing! Cut that historical background down to two hundred words, then devote the bulk to comparing digital credit risks in emerging markets."},
            {"speaker": "A", "voice": "female", "text": "And should I cite blog posts for recent statistics?"},
            {"speaker": "B", "voice": "male", "text": "Definitely not — stick strictly to central bank reports and peer-reviewed journals."}
        ],
        "questions": [
            {"id": "l33q1", "q": "What structural mistake did the student make?", "options": ["Too short", "Too much historical background before thesis", "No conclusion"], "ans": "Too much historical background before thesis", "exp": "1,200 words spent on 2008 history."},
            {"id": "l33q2", "q": "How long should the history background be?", "options": ["1,200 words", "600 words", "200 words"], "ans": "200 words", "exp": "Tutor tells her to cut it to 200 words."},
            {"id": "l33q3", "q": "Which sources are acceptable for recent stats?", "options": ["Personal blogs", "Central bank reports & peer-reviewed journals", "Social media"], "ans": "Central bank reports & peer-reviewed journals", "exp": "Academic source reliability."}
        ]
    },
    {
        "id": "l34", "part": "Part 3", "title": "34. Marine Plastic Filter Prototype Test",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Our steel mesh prototype trapped ninety-two percent of laundry fibres! However, after three washes, lint clogged the fine pores and cut water drainage speed in half."},
            {"speaker": "B", "voice": "female", "text": "Hmm, fair point. Instead of a flat mesh, what if we angle a conical filter so water swirls sediment into a removable cup at the bottom?"},
            {"speaker": "A", "voice": "male", "text": "Brilliant! That keeps the upper mesh clear while maintaining drainage speed."}
        ],
        "questions": [
            {"id": "l34q1", "q": "What drawback appeared after three washes?", "options": ["Steel rusted", "Lint clogged pores and slowed drainage", "Captured only 20%"], "ans": "Lint clogged pores and slowed drainage", "exp": "'However, after three washes...'."},
            {"id": "l34q2", "q": "What shape change does Speaker B propose?", "options": ["Wider flat mesh", "Angled conical filter with bottom cup", "Paper bag"], "ans": "Angled conical filter with bottom cup", "exp": "Swirls debris down into a cup."},
            {"id": "l34q3", "q": "What was the capture efficiency of the first prototype?", "options": ["50%", "75%", "92%"], "ans": "92%", "exp": "'trapped ninety-two percent'."}
        ]
    },
    {
        "id": "l35", "part": "Part 3", "title": "35. Group Presentation Role Split",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Okay team, our twenty-minute talk needs four clear sections. Liam, you love charts — can you handle the statistical overview?"},
            {"speaker": "B", "voice": "male", "text": "Gladly! Should I also present the policy recommendations at the end?"},
            {"speaker": "A", "voice": "female", "text": "Oh, Priya already drafted the policy slides; how about you cover international case studies right after the charts, and I'll handle the Q&A intro?"}
        ],
        "questions": [
            {"id": "l35q1", "q": "How long is the team's total presentation?", "options": ["10 minutes", "15 minutes", "20 minutes"], "ans": "20 minutes", "exp": "'our twenty-minute talk'."},
            {"id": "l35q2", "q": "Who will present the policy recommendations?", "options": ["Liam", "Priya", "Speaker A"], "ans": "Priya", "exp": "Priya already drafted policy slides."},
            {"id": "l35q3", "q": "Which two sections will Liam present?", "options": ["Intro & Q&A", "Statistical overview & International case studies", "Charts & Policy"], "ans": "Statistical overview & International case studies", "exp": "Replaced policy with case studies."}
        ]
    },
    {
        "id": "l36", "part": "Part 3", "title": "36. Historical Diary Archive Reliability",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I found three fascinating nineteenth-century factory diaries! Can I treat their wage figures as exact economic facts?"},
            {"speaker": "B", "voice": "female", "text": "Be cautious — personal diaries reveal priceless social attitudes and daily conditions, yet individual authors often misremember numbers or exaggerate grievances. Cross-check all pay figures against municipal tax ledgers."}
        ],
        "questions": [
            {"id": "l36q1", "q": "What are personal diaries MOST reliable for?", "options": ["Exact wage totals", "Social attitudes & daily conditions", "Tax laws"], "ans": "Social attitudes & daily conditions", "exp": "Subjective lived experience."},
            {"id": "l36q2", "q": "Why should numbers in diaries be doubted?", "options": ["Handwriting is faded", "Authors may misremember or exaggerate", "Wrong currency"], "ans": "Authors may misremember or exaggerate", "exp": "Warned against treating diary figures as exact."},
            {"id": "l36q3", "q": "Which document should verify pay figures?", "options": ["Newspapers", "Municipal tax ledgers", "Novels"], "ans": "Municipal tax ledgers", "exp": "Objective official records."}
        ]
    },
    {
        "id": "l37", "part": "Part 3", "title": "37. Field Recording Audio Equipment Check",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "For our linguistics interviews in village markets, should we use the built-in laptop microphone?"},
            {"speaker": "B", "voice": "male", "text": "No way — market traffic will drown out voices! Clip a directional lapel mic onto each speaker's collar and slip on a foam windshield against gusts."}
        ],
        "questions": [
            {"id": "l37q1", "q": "Why is the built-in laptop mic rejected?", "options": ["Battery dies", "Market noise would drown out speech", "Too heavy"], "ans": "Market noise would drown out speech", "exp": "Omnidirectional laptop mic captures too much ambient noise."},
            {"id": "l37q2", "q": "What microphone type should they use?", "options": ["Directional lapel mic", "Studio desk mic", "Phone speaker"], "ans": "Directional lapel mic", "exp": "Clips to collar near voice."},
            {"id": "l37q3", "q": "What accessory prevents wind distortion?", "options": ["Extra cable", "Foam windshield", "Plastic bag"], "ans": "Foam windshield", "exp": "Slips onto mic against gusts."}
        ]
    },
    {
        "id": "l38", "part": "Part 3", "title": "38. Chemistry Titration Precision Mistake",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Our acid concentration results vary by eight percent across three repeats!"},
            {"speaker": "B", "voice": "female", "text": "Aha — look at how you read the glass burette: you're standing to the side instead of eye-level with the curved meniscus, AND adding indicator drops inconsistently!"}
        ],
        "questions": [
            {"id": "l38q1", "q": "How much did their results vary across repeats?", "options": ["2%", "8%", "15%"], "ans": "8%", "exp": "'vary by eight percent'."},
            {"id": "l38q2", "q": "What reading error did the student make?", "options": ["Wrong unit", "Not reading meniscus at eye level", "Broken scale"], "ans": "Not reading meniscus at eye level", "exp": "Standing to the side creates parallax error."},
            {"id": "l38q3", "q": "What second mistake affected consistency?", "options": ["Cold water", "Inconsistent indicator drops", "Dirty beaker"], "ans": "Inconsistent indicator drops", "exp": "Both issues spotted by Speaker B."}
        ]
    },
    {
        "id": "l39", "part": "Part 3", "title": "39. Dissertation Ethics Approval Delay",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Can we start interviewing schoolteachers next Monday?"},
            {"speaker": "B", "voice": "male", "text": "Whoa, hold on! Even though adult teachers aren't minors, university rules forbid ANY human interviews until the Ethics Committee stamps your signed consent form — expect approval on Friday the twenty-fourth."}
        ],
        "questions": [
            {"id": "l39q1", "q": "Can they interview adult teachers without Ethics approval?", "options": ["Yes, because they are adults", "No — zero human interviews until approved", "Only by phone"], "ans": "No — zero human interviews until approved", "exp": "'forbid ANY human interviews until...'."},
            {"id": "l39q2", "q": "What document is missing before approval?", "options": ["Signed consent form", "Budget sheet", "Grade transcript"], "ans": "Signed consent form", "exp": "Ethics Committee stamps signed consent form."},
            {"id": "l39q3", "q": "When is approval expected?", "options": ["Next Monday", "Friday 24th", "End of month"], "ans": "Friday 24th", "exp": "Explicit date given."}
        ]
    },
    {
        "id": "l40", "part": "Part 3", "title": "40. Comparing Two Urban Park Case Studies",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Both Singapore's sky gardens and Medellin's green corridors lowered street heat! Which one fits our low-budget essay better?"},
            {"speaker": "B", "voice": "female", "text": "Definitely Medellin — Singapore's high-tech vertical gardens look spectacular, yet Medellin planted simple shade trees along existing roads for a fraction of the cost."}
        ],
        "questions": [
            {"id": "l40q1", "q": "What benefit did both cities achieve?", "options": ["Free transit", "Lowered street heat", "More parking"], "ans": "Lowered street heat", "exp": "Shared cooling outcome."},
            {"id": "l40q2", "q": "Which case study fits a low-budget essay?", "options": ["Singapore", "Medellin", "London"], "ans": "Medellin", "exp": "Simple street shade trees cost a fraction."},
            {"id": "l40q3", "q": "Why wasn't Singapore chosen for the low-budget focus?", "options": ["Didn't cool streets", "High-tech vertical gardens are expensive", "No data"], "ans": "High-tech vertical gardens are expensive", "exp": "Cost contrast with Medellin."}
        ]
    },
    # PART 4 LECTURES (41-50)
    {
        "id": "l41", "part": "Part 4", "title": "41. Part 4 Lecture: Ancient Roman Concrete",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Good morning! Today we examine why two-thousand-year-old Roman harbour piers survive seawater while modern steel-reinforced concrete cracks within fifty years."},
            {"speaker": "A", "voice": "male", "text": "Previously, chemists assumed Roman mortar was simply mixed carefully. Surprisingly, MIT scans revealed tiny white 'lime clasts' mixed hot with volcanic ash. When tiny cracks let seawater enter, those lime crystals dissolve and recrystallize, literally self-healing the concrete!"}
        ],
        "questions": [
            {"id": "l41q1", "q": "How quickly can modern steel-reinforced marine concrete crack?", "options": ["Within 50 years", "After 500 years", "2,000 years"], "ans": "Within 50 years", "exp": "Contrasted with 2,000-year-old Roman piers."},
            {"id": "l41q2", "q": "What key ingredient created Roman concrete's self-healing ability?", "options": ["Steel bars", "Hot-mixed lime clasts & volcanic ash", "Plastic resin"], "ans": "Hot-mixed lime clasts & volcanic ash", "exp": "Lime crystals recrystallize inside cracks."},
            {"id": "l41q3", "q": "What triggers the self-healing reaction?", "options": ["Sunlight", "Seawater entering tiny cracks", "Frost"], "ans": "Seawater entering tiny cracks", "exp": "Dissolves and seals cracks."}
        ]
    },
    {
        "id": "l42", "part": "Part 4", "title": "42. Part 4 Lecture: Bilingual Brain & Attention",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Fifty years ago, educators worried that raising bilingual children would confuse vocabulary development. Modern neuroimaging proves the opposite."},
            {"speaker": "A", "voice": "female", "text": "Because a bilingual speaker constantly suppresses one language while speaking another, the brain's prefrontal cortex gets a daily workout. Consequently, lifelong bilinguals show stronger task-switching focus and tend to delay dementia symptoms by roughly four to five years."}
        ],
        "questions": [
            {"id": "l42q1", "q": "What did educators mistakenly fear 50 years ago?", "options": ["Delayed walking", "Vocabulary confusion", "Hearing loss"], "ans": "Vocabulary confusion", "exp": "Old myth disproved by modern imaging."},
            {"id": "l42q2", "q": "Which brain skill strengthens from suppressing one language?", "options": ["Musical pitch", "Task-switching attention", "Colour vision"], "ans": "Task-switching attention", "exp": "Daily prefrontal cortex workout."},
            {"id": "l42q3", "q": "By roughly how many years do bilinguals delay dementia symptoms?", "options": ["1-2 years", "4-5 years", "10 years"], "ans": "4-5 years", "exp": "'roughly four to five years'."}
        ]
    },
    {
        "id": "l43", "part": "Part 4", "title": "43. Part 4 Lecture: Biomimicry in Bullet Trains",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "In the 1990s, Japan's early Shinkansen bullet trains exited mountain tunnels with a thunderous sonic boom that disturbed residents half a kilometre away."},
            {"speaker": "A", "voice": "male", "text": "Engineer Eiji Nakatsu, an avid birdwatcher, noticed how the kingfisher bird dives seamlessly from thin air into dense water with barely a splash. By redesigning the train nose into a fifteen-metre kingfisher beak, engineers eliminated tunnel booms, boosted speed ten percent, and cut electricity consumption fifteen percent!"}
        ],
        "questions": [
            {"id": "l43q1", "q": "What environmental problem occurred when early bullet trains left tunnels?", "options": ["Track melting", "Loud sonic boom disturbing residents", "Smoke"], "ans": "Loud sonic boom disturbing residents", "exp": "Air pressure shockwave."},
            {"id": "l43q2", "q": "Which animal inspired the redesigned train nose?", "options": ["Falcon", "Kingfisher bird", "Dolphin"], "ans": "Kingfisher bird", "exp": "Dives from air into water silently."},
            {"id": "l43q3", "q": "Besides noise reduction, what energy benefit resulted?", "options": ["15% less electricity used", "50% cheaper steel", "Zero braking"], "ans": "15% less electricity used", "exp": "+10% speed and -15% power."}
        ]
    },
    {
        "id": "l44", "part": "Part 4", "title": "44. Part 4 Lecture: Sleep & Memory Consolidation",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Students often pull all-nighters before exams, assuming extra reading hours boost recall. Yet neuroscience demonstrates that sleep is not passive rest; it is an active filing stage."},
            {"speaker": "A", "voice": "female", "text": "During deep slow-wave sleep, the hippocampus replays newly learned facts and transfers them into long-term neocortical storage. Deprived of one night's sleep, memory retention drops by nearly forty percent!"}
        ],
        "questions": [
            {"id": "l44q1", "q": "What happens during deep slow-wave sleep?", "options": ["Memories are erased", "Facts transfer from hippocampus to long-term storage", "Brain shuts off completely"], "ans": "Facts transfer from hippocampus to long-term storage", "exp": "Active memory filing process."},
            {"id": "l44q2", "q": "By how much does retention drop after missing one night's sleep?", "options": ["10%", "Nearly 40%", "80%"], "ans": "Nearly 40%", "exp": "Explicitly quantified in final sentence."},
            {"id": "l44q3", "q": "What study habit does the lecturer warn against?", "options": ["Afternoon naps", "Pulling all-nighters", "Flashcards"], "ans": "Pulling all-nighters", "exp": "Undermines consolidation."}
        ]
    },
    {
        "id": "l45", "part": "Part 4", "title": "45. Part 4 Lecture: Urban Microclimates & Albedo",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Albedo measures how strongly a surface reflects sunlight, scaled from zero for pure black to one for a perfect mirror."},
            {"speaker": "A", "voice": "male", "text": "Dark asphalt roads have an albedo near 0.08, absorbing over ninety percent of solar heat. By coating flat roofs with white reflective paint — raising albedo to 0.75 — Los Angeles cooled top-floor apartments by three degrees without turning on air conditioners."}
        ],
        "questions": [
            {"id": "l45q1", "q": "What does an albedo of 1.0 represent?", "options": ["Pure black asphalt", "Perfect reflection", "Dense forest"], "ans": "Perfect reflection", "exp": "0 = pure black, 1 = perfect mirror."},
            {"id": "l45q2", "q": "How much solar heat does dark asphalt (0.08) absorb?", "options": ["Over 90%", "50%", "25%"], "ans": "Over 90%", "exp": "Reflects only ~8%, absorbs ~92%."},
            {"id": "l45q3", "q": "How much did white roofs cool top-floor flats in Los Angeles?", "options": ["1 degree", "3 degrees", "10 degrees"], "ans": "3 degrees", "exp": "Achieved without air conditioning."}
        ]
    },
    {
        "id": "l46", "part": "Part 4", "title": "46. Part 4 Lecture: Coffee Rust & Shade-Grown Farms",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "In the 1970s, farmers cleared tropical canopy trees to grow high-yield sun coffee monocultures. Initially, harvests soared; however, removing canopy shade reduced natural birds and raised leaf wetness."},
            {"speaker": "A", "voice": "female", "text": "Consequently, fungal coffee leaf rust devastated Central American plantations in 2012. Agroforestry research proves that reintroducing native shade trees stabilizes humidity and shelters beneficial predatory insects."}
        ],
        "questions": [
            {"id": "l46q1", "q": "Why did farmers switch to sun-grown coffee in the 1970s?", "options": ["Lower water needs", "Higher initial yields", "Fewer pests"], "ans": "Higher initial yields", "exp": "'Initially, harvests soared'."},
            {"id": "l46q2", "q": "What destroyed plantations in 2012?", "options": ["Frost", "Fungal coffee leaf rust", "Volcanic ash"], "ans": "Fungal coffee leaf rust", "exp": "Spurred by monoculture microclimate."},
            {"id": "l46q3", "q": "How do native shade trees protect coffee crops?", "options": ["Block all rain", "Stabilize humidity & shelter predatory insects", "Speed ripening twice"], "ans": "Stabilize humidity & shelter predatory insects", "exp": "Natural ecological pest control."}
        ]
    },
    {
        "id": "l47", "part": "Part 4", "title": "47. Part 4 Lecture: The Economics of Induced Traffic",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Why does adding an extra lane to a crowded highway rarely cure rush-hour delays? Economists call this paradox 'induced demand'."},
            {"speaker": "A", "voice": "male", "text": "When road space expands, commuters who previously took trains or travelled off-peak immediately switch back to solo driving. Within three to five years, vehicle volume rises proportionally to the new road capacity, leaving average commute speeds virtually identical to before construction!"}
        ],
        "questions": [
            {"id": "l47q1", "q": "What happens when a congested motorway gains an extra lane?", "options": ["Delays disappear permanently", "Train riders switch back to cars", "Bus fares drop"], "ans": "Train riders switch back to cars", "exp": "Core mechanism of induced demand."},
            {"id": "l47q2", "q": "How long does it take for congestion to return to prior levels?", "options": ["6 months", "3-5 years", "20 years"], "ans": "3-5 years", "exp": "'Within three to five years...'."},
            {"id": "l47q3", "q": "What happens to average commute speeds long-term?", "options": ["Double permanently", "Remain virtually identical", "Drop by half"], "ans": "Remain virtually identical", "exp": "Highway expansion fails to cure congestion alone."}
        ]
    },
    {
        "id": "l48", "part": "Part 4", "title": "48. Part 4 Lecture: Printing Press & Literacy Surge",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Before Gutenberg's movable-type press around 1450, hand-copied manuscripts cost as much as a small farm, restricting literacy to clergy and nobles."},
            {"speaker": "A", "voice": "female", "text": "Within fifty years, book prices fell by roughly eighty percent across European cities. Remarkably, historians link proximity to early printing towns directly to higher artisan literacy, faster guild innovation, and modern regional prosperity centuries later."}
        ],
        "questions": [
            {"id": "l48q1", "q": "Why were books rare before 1450?", "options": ["Paper didn't exist", "Hand-copied manuscripts cost as much as a farm", "Banned by law"], "ans": "Hand-copied manuscripts cost as much as a farm", "exp": "Extreme manual labour cost."},
            {"id": "l48q2", "q": "How much did book prices drop within 50 years of Gutenberg's press?", "options": ["20%", "50%", "Roughly 80%"], "ans": "Roughly 80%", "exp": "Explosive cost collapse."},
            {"id": "l48q3", "q": "Who notably gained literacy near early printing towns?", "options": ["Only sailors", "Artisans / craftspeople", "Soldiers only"], "ans": "Artisans / craftspeople", "exp": "'higher artisan literacy'."}
        ]
    },
    {
        "id": "l49", "part": "Part 4", "title": "49. Part 4 Lecture: Mycorrhizal Forest Networks",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Forests look like individual trees competing blindly for sunlight. Yet underground, microscopic fungi weave 'mycorrhizal networks' linking root tips across dozens of trees."},
            {"speaker": "A", "voice": "male", "text": "Isotope tracing reveals that tall sunlit 'hub trees' actually pump surplus carbon sugars underground to shaded seedlings struggling in dark forest understoreys — turning apparent competition into shared survival."}
        ],
        "questions": [
            {"id": "l49q1", "q": "What connects tree roots beneath the forest floor?", "options": ["Tree bark", "Microscopic mycorrhizal fungi", "Earthworm tunnels"], "ans": "Microscopic mycorrhizal fungi", "exp": "Symbiotic fungal threads."},
            {"id": "l49q2", "q": "What nutrient do tall hub trees share with shaded seedlings?", "options": ["Carbon sugars", "Oxygen", "Calcium"], "ans": "Carbon sugars", "exp": "Verified via isotope tracing."},
            {"id": "l49q3", "q": "Which method proved this underground sharing?", "options": ["X-ray scanning", "Isotope tracing", "Soil weighing"], "ans": "Isotope tracing", "exp": "Tracks movement of carbon isotopes."}
        ]
    },
    {
        "id": "l50", "part": "Part 4", "title": "50. Part 4 Lecture: Ocean Desalination & Brine Reuse",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Over twenty thousand desalination plants convert seawater into drinking water across arid coastal cities. Yet traditional reverse osmosis faces two hurdles: heavy electricity use and hypersaline brine waste pumped back into sea grass beds."},
            {"speaker": "A", "voice": "female", "text": "Encouragingly, modern membrane engineering cuts energy demand by thirty percent, and new 'brine mining' plants extract magnesium, lithium, and table salt from waste streams — turning an ecological hazard into industrial profit."}
        ],
        "questions": [
            {"id": "l50q1", "q": "What two problems affect conventional desalination?", "options": ["Low salt & floods", "Heavy electricity use & hypersaline brine waste", "Slow pipes & rust"], "ans": "Heavy electricity use & hypersaline brine waste", "exp": "Impacts both cost and sea grass beds."},
            {"id": "l50q2", "q": "By how much have new membranes reduced electricity demand?", "options": ["10%", "30%", "70%"], "ans": "30%", "exp": "'cuts energy demand by thirty percent'."},
            {"id": "l50q3", "q": "What valuable minerals can 'brine mining' recover from waste?", "options": ["Coal and iron", "Magnesium, lithium & salt", "Gold and copper"], "ans": "Magnesium, lithium & salt", "exp": "Turns brine hazard into industrial inputs."}
        ]
    }
]
