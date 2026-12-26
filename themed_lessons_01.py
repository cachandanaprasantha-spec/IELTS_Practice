"""Themed IELTS lessons 1-3: Food & Drinks, Family & Relationships, Sports & Fitness.

Each lesson bundles vocabulary (with IPA + plain respelling), useful phrases, a grammar
focus with drills, a reading passage, a listening script, and speaking practice.
"""

THEMED_LESSONS_01 = [
    {
        "id": "food_drinks",
        "title": "Food & Drinks",
        "icon": "🍽️",
        "blurb": "Talk about diet, cooking, eating out and food culture with precise, natural vocabulary.",
        "vocabulary": [
            {"term": "nutritious", "pos": "adj", "ipa": "/njuːˈtrɪʃəs/", "respell": "new-TRISH-uhss", "meaning": "containing the substances that keep you healthy", "example": "A nutritious breakfast helps children concentrate at school."},
            {"term": "cuisine", "pos": "noun", "ipa": "/kwɪˈziːn/", "respell": "kwi-ZEEN", "meaning": "a style of cooking typical of a country or region", "example": "Thai cuisine is famous for balancing sweet, sour and spicy flavours."},
            {"term": "homemade", "pos": "adj", "ipa": "/ˌhəʊmˈmeɪd/", "respell": "HOHM-mayd", "meaning": "made at home rather than bought", "example": "I much prefer homemade bread to the mass-produced kind."},
            {"term": "balanced diet", "pos": "noun", "ipa": "/ˌbælənst ˈdaɪət/", "respell": "BAL-uhnst DY-uht", "meaning": "a diet with the right variety and amount of food", "example": "Maintaining a balanced diet is easier when you cook for yourself."},
            {"term": "savoury", "pos": "adj", "ipa": "/ˈseɪvəri/", "respell": "SAY-vuh-ree", "meaning": "salty or spicy rather than sweet", "example": "I tend to crave savoury snacks rather than desserts."},
            {"term": "to crave", "pos": "verb", "ipa": "/kreɪv/", "respell": "krayv", "meaning": "to have a strong desire for a particular food", "example": "When I'm stressed, I crave something sweet."},
            {"term": "processed food", "pos": "noun", "ipa": "/ˈprəʊsest fuːd/", "respell": "PROH-sest food", "meaning": "food changed from its natural state, often with additives", "example": "Doctors advise cutting down on processed food."},
            {"term": "to simmer", "pos": "verb", "ipa": "/ˈsɪmə/", "respell": "SIM-uh", "meaning": "to cook gently in liquid just below boiling", "example": "Let the sauce simmer for twenty minutes."},
            {"term": "appetite", "pos": "noun", "ipa": "/ˈæpɪtaɪt/", "respell": "AP-i-tyte", "meaning": "the desire for food", "example": "The long walk gave me quite an appetite."},
            {"term": "to dine out", "pos": "verb", "ipa": "/daɪn aʊt/", "respell": "dyne owt", "meaning": "to eat at a restaurant", "example": "We only dine out on special occasions."},
            {"term": "mouth-watering", "pos": "adj", "ipa": "/ˈmaʊθwɔːtərɪŋ/", "respell": "MOWTH-waw-tuh-ring", "meaning": "looking or smelling extremely appetising", "example": "The bakery window was full of mouth-watering pastries."},
            {"term": "staple", "pos": "noun", "ipa": "/ˈsteɪpl/", "respell": "STAY-puhl", "meaning": "a basic food eaten regularly", "example": "Rice is a staple in much of Asia."},
            {"term": "to garnish", "pos": "verb", "ipa": "/ˈɡɑːnɪʃ/", "respell": "GAR-nish", "meaning": "to decorate food with something edible", "example": "The chef garnished the dish with fresh coriander."},
            {"term": "leftovers", "pos": "noun", "ipa": "/ˈleftəʊvəz/", "respell": "LEFT-oh-vuhz", "meaning": "food remaining after a meal", "example": "I take yesterday's leftovers to work for lunch."}
        ],
        "phrases": [
            {"phrase": "to grab a bite (to eat)", "meaning": "eat something quickly", "example": "Let's grab a bite before the film."},
            {"phrase": "to have a sweet tooth", "meaning": "to love sugary food", "example": "I've always had a sweet tooth, so I can't resist cake."},
            {"phrase": "to cut down on", "meaning": "to reduce consumption of something", "example": "I'm trying to cut down on caffeine."},
            {"phrase": "to eat out of necessity, not pleasure", "meaning": "to eat only because you have to", "example": "On busy days I eat out of necessity, not pleasure."},
            {"phrase": "an acquired taste", "meaning": "something you only start to like after trying it a few times", "example": "Strong blue cheese is definitely an acquired taste."},
            {"phrase": "to whip something up", "meaning": "to prepare a meal quickly", "example": "I can whip up a simple pasta in ten minutes."}
        ],
        "grammar": {
            "point": "Countable and uncountable food nouns",
            "rule": "Many foods are uncountable and take a singular verb and no plural '-s': rice, bread, fruit, water, advice-style nouns. To count them, use a 'partitive': a loaf of bread, a bottle of water, a piece of fruit, two slices of cake. Use 'much / a little / less' with uncountables and 'many / a few / fewer' with countables.",
            "examples": [
                "x I ate three breads -> I ate three slices of bread.",
                "x There are less vegetables this year -> There are fewer vegetables this year.",
                "How much rice should I cook? / How many potatoes do we need?",
                "I'd like a little more water and a few more olives, please."
            ],
            "drills": [
                {"q": "Choose the correct option: 'The recipe needs ______ sugar.'", "options": ["many", "a few", "a little", "fewer"], "ans": "a little", "exp": "'Sugar' is uncountable, so use 'a little', not 'a few' or 'many'."},
                {"q": "Complete: 'I bought two ______ of bread.'", "options": ["loafs", "loaves", "loaf", "breads"], "ans": "loaves", "exp": "The partitive 'loaf' has the irregular plural 'loaves'; 'bread' stays uncountable."},
                {"q": "Choose: 'There is ______ fruit left in the bowl.'", "options": ["a few", "little", "many", "fewer"], "ans": "little", "exp": "'Fruit' is uncountable here, so 'little' (meaning 'not much') is correct."},
                {"q": "Choose: 'We should eat ______ processed snacks.'", "options": ["less", "fewer", "much", "little"], "ans": "fewer", "exp": "'Snacks' is countable plural, so use 'fewer', not 'less'."}
            ]
        },
        "reading": {
            "title": "The Rise of the Home Cook",
            "passage": (
                "For decades, convenience food promised to free households from the kitchen, and ready meals became a fixture of busy lives. In recent years, however, "
                "a quiet reversal has taken place. Surveys in several countries report that younger adults are cooking from scratch more often than their parents did a "
                "decade ago, driven partly by concern about the additives in processed food and partly by the sheer cost of eating out.\n\n"
                "Social media has played an unexpected role. Short cooking videos make unfamiliar techniques look achievable, and home cooks share their results in a way "
                "that once only professional chefs could. Critics point out that much of what is shared is more about appearance than nutrition, yet even they concede that "
                "anyone chopping vegetables at home is likely to be eating more healthily than someone relying on takeaways."
            ),
            "questions": [
                {"q": "True / False / Not Given: Ready meals were once a common part of busy people's lives.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "'Ready meals became a fixture of busy lives.'"},
                {"q": "True / False / Not Given: Younger adults now cook from scratch less than their parents did.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "They are cooking from scratch MORE often than a decade ago."},
                {"q": "According to the passage, what are two reasons for cooking more at home?", "options": ["Taste and tradition", "Additives in processed food and the cost of eating out", "Advertising and boredom", "Health laws and taxes"], "ans": "Additives in processed food and the cost of eating out", "exp": "Both reasons are stated explicitly in paragraph 1."},
                {"q": "True / False / Not Given: Critics admit home cooking is probably healthier than relying on takeaways.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Even critics concede the home cook is 'likely to be eating more healthily'."}
            ]
        },
        "listening": {
            "title": "Ordering at a Café",
            "lines": [
                {"speaker": "A", "voice": "female", "text": "Hi, could I get the vegetable soup and a cheese sandwich, please?"},
                {"speaker": "B", "voice": "male", "text": "The soup today is actually tomato, not vegetable — is that alright?"},
                {"speaker": "A", "voice": "female", "text": "Tomato is fine. And can the sandwich be on brown bread rather than white?"},
                {"speaker": "B", "voice": "male", "text": "Of course. Would you like a drink? The orange juice is freshly squeezed."},
                {"speaker": "A", "voice": "female", "text": "I'll have the orange juice, thanks. Oh, and no butter on the sandwich, please."},
                {"speaker": "B", "voice": "male", "text": "No butter, brown bread, tomato soup and a juice. That's eight pounds fifty altogether."}
            ],
            "questions": [
                {"q": "What soup does she actually order?", "options": ["Vegetable", "Tomato", "Chicken"], "ans": "Tomato", "exp": "The vegetable soup is unavailable; she accepts tomato."},
                {"q": "What change does she request for the sandwich?", "options": ["Extra cheese", "Brown bread and no butter", "White bread with butter"], "ans": "Brown bread and no butter", "exp": "She asks for brown bread and, later, no butter."},
                {"q": "How much is the total?", "options": ["£8.15", "£8.50", "£8.55"], "ans": "£8.50", "exp": "'Eight pounds fifty altogether.'"}
            ]
        },
        "speaking": {
            "part1": [
                "Do you enjoy cooking, or do you prefer to eat out?",
                "What kind of food did you eat most often as a child?",
                "Is there any food you dislike?",
                "Do you think people in your country eat healthily?"
            ],
            "part2": {
                "cue_card": "Describe a meal you really enjoyed.",
                "bullets": [
                    "what the meal was",
                    "where and when you ate it",
                    "who you were with",
                    "and explain why you enjoyed it so much."
                ]
            },
            "part3": [
                "How have eating habits in your country changed over the last few decades?",
                "Should governments do more to encourage healthy eating?",
                "Do you think traditional cooking will survive in the age of fast food?"
            ],
            "useful_language": [
                "I'm a bit of a foodie, so I love trying new cuisines.",
                "To be honest, I eat out of necessity on weekdays and really cook at weekends.",
                "It was absolutely mouth-watering / the flavours were out of this world.",
                "I'd say convenience tends to win over health for most busy people."
            ]
        }
    },
    {
        "id": "family_relationships",
        "title": "Family & Relationships",
        "icon": "👪",
        "blurb": "Describe relatives, upbringing, friendship and social ties with varied, precise language.",
        "vocabulary": [
            {"term": "close-knit", "pos": "adj", "ipa": "/ˌkləʊsˈnɪt/", "respell": "klohss-NIT", "meaning": "(of a family or group) tightly bonded and supportive", "example": "We're a very close-knit family and see each other every week."},
            {"term": "upbringing", "pos": "noun", "ipa": "/ˈʌpbrɪŋɪŋ/", "respell": "UP-bring-ing", "meaning": "the way a child is raised by its parents", "example": "She credits her strict upbringing for her discipline."},
            {"term": "sibling", "pos": "noun", "ipa": "/ˈsɪblɪŋ/", "respell": "SIB-ling", "meaning": "a brother or sister", "example": "I have three siblings, all older than me."},
            {"term": "to take after", "pos": "verb", "ipa": "/teɪk ˈɑːftə/", "respell": "tayk AHF-tuh", "meaning": "to resemble an older relative", "example": "Everyone says I take after my grandmother."},
            {"term": "extended family", "pos": "noun", "ipa": "/ɪkˌstendɪd ˈfæməli/", "respell": "ik-STEN-did FAM-uh-lee", "meaning": "relatives beyond parents and children", "example": "At New Year the whole extended family gathers."},
            {"term": "to bring up", "pos": "verb", "ipa": "/brɪŋ ʌp/", "respell": "bring up", "meaning": "to raise and care for a child", "example": "They brought up their children to be independent."},
            {"term": "bond", "pos": "noun", "ipa": "/bɒnd/", "respell": "bond", "meaning": "a close emotional connection", "example": "There is a strong bond between the twins."},
            {"term": "to get on (with)", "pos": "verb", "ipa": "/ɡet ɒn/", "respell": "get on", "meaning": "to have a good relationship with someone", "example": "I get on really well with my cousins."},
            {"term": "supportive", "pos": "adj", "ipa": "/səˈpɔːtɪv/", "respell": "suh-POR-tiv", "meaning": "giving help and encouragement", "example": "My parents were always supportive of my choices."},
            {"term": "to fall out (with)", "pos": "verb", "ipa": "/fɔːl aʊt/", "respell": "fawl owt", "meaning": "to quarrel and stop being friendly", "example": "The brothers fell out over money years ago."},
            {"term": "nurturing", "pos": "adj", "ipa": "/ˈnɜːtʃərɪŋ/", "respell": "NUR-chuh-ring", "meaning": "caring and helping someone to grow", "example": "A nurturing home environment benefits young children."},
            {"term": "to look up to", "pos": "verb", "ipa": "/lʊk ʌp tuː/", "respell": "look up too", "meaning": "to admire and respect someone", "example": "I've always looked up to my elder sister."},
            {"term": "household", "pos": "noun", "ipa": "/ˈhaʊshəʊld/", "respell": "HOWSS-hohld", "meaning": "all the people living together in one home", "example": "In many households, both parents now work."},
            {"term": "to drift apart", "pos": "verb", "ipa": "/drɪft əˈpɑːt/", "respell": "drift uh-PART", "meaning": "to gradually become less close", "example": "We drifted apart after leaving university."}
        ],
        "phrases": [
            {"phrase": "to be like one of the family", "meaning": "to be treated as a family member", "example": "Our neighbour is like one of the family."},
            {"phrase": "to have a lot in common", "meaning": "to share interests or views", "example": "My father and I have a lot in common."},
            {"phrase": "a tight bond", "meaning": "a very strong connection", "example": "There's a tight bond between the siblings."},
            {"phrase": "to keep in touch", "meaning": "to stay in regular contact", "example": "We keep in touch by video call."},
            {"phrase": "to see eye to eye", "meaning": "to agree with someone", "example": "We don't always see eye to eye, but we respect each other."},
            {"phrase": "to run in the family", "meaning": "(of a trait) to be common among relatives", "example": "Musical talent runs in the family."}
        ],
        "grammar": {
            "point": "Present Perfect for life experience and ongoing states",
            "rule": "Use the Present Perfect (have/has + past participle) for experiences up to now ('We have known each other for years') and states continuing into the present. Pair it with 'for' + a length of time and 'since' + a starting point. Use 'already', 'yet' and 'ever' with it, not with the Past Simple.",
            "examples": [
                "I have known my best friend since primary school.",
                "They have been married for over thirty years.",
                "x We know each other since 2010 -> We have known each other since 2010.",
                "Have you ever lived with your extended family?"
            ],
            "drills": [
                {"q": "Choose: 'I ______ my cousin since we were children.'", "options": ["know", "knew", "have known", "am knowing"], "ans": "have known", "exp": "A state continuing to now with 'since' takes the Present Perfect."},
                {"q": "Choose: 'They ______ married for twenty years.'", "options": ["are", "have been", "were", "had been"], "ans": "have been", "exp": "'For + a period' reaching the present takes the Present Perfect."},
                {"q": "Choose: 'Have you ______ visited your grandparents' village?'", "options": ["ever", "yet", "already", "since"], "ans": "ever", "exp": "'Ever' is used in Present Perfect questions about experience."},
                {"q": "Choose the correct sentence.", "options": ["We live here since 2015.", "We have lived here since 2015.", "We are living here since 2015.", "We lived here since 2015."], "ans": "We have lived here since 2015.", "exp": "'Since + point in time' with a state that continues needs the Present Perfect."}
            ]
        },
        "reading": {
            "title": "Why Family Size Is Shrinking",
            "passage": (
                "Across much of the world, the average household has grown smaller over the past half-century. Where three generations once shared a single roof, it is now "
                "common for young adults to live alone or with only a partner. Economists link the change to rising incomes, better housing availability and the spread of "
                "education, particularly among women, which tends to be associated with later marriage and fewer children.\n\n"
                "The consequences are mixed. Smaller households can mean more privacy and independence, but they can also leave the elderly more isolated and place the full "
                "weight of childcare on one or two people rather than a wider circle of relatives. Some governments, worried about ageing populations, have introduced "
                "incentives to encourage larger families, though the evidence that such policies work remains far from conclusive."
            ),
            "questions": [
                {"q": "True / False / Not Given: Households in many countries have become smaller over the last fifty years.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "'The average household has grown smaller over the past half-century.'"},
                {"q": "True / False / Not Given: Women's education is linked to earlier marriage.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "It is associated with LATER marriage and fewer children."},
                {"q": "According to the passage, one drawback of smaller households is that ______.", "options": ["privacy increases", "the elderly may be more isolated", "incomes fall", "housing improves"], "ans": "the elderly may be more isolated", "exp": "Smaller households 'can also leave the elderly more isolated'."},
                {"q": "True / False / Not Given: Government incentives for larger families have clearly succeeded.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The evidence 'remains far from conclusive'."}
            ]
        },
        "listening": {
            "title": "Planning a Family Reunion",
            "lines": [
                {"speaker": "A", "voice": "male", "text": "So, shall we hold the family reunion at Grandma's house again this year?"},
                {"speaker": "B", "voice": "female", "text": "Her garden's a bit small for everyone now — what about booking the community hall instead?"},
                {"speaker": "A", "voice": "male", "text": "Good idea. Should we say the last Saturday of July?"},
                {"speaker": "B", "voice": "female", "text": "Half the cousins are away then. The first Saturday of August works better for most people."},
                {"speaker": "A", "voice": "male", "text": "First Saturday of August it is. And everyone brings a dish, like last time?"},
                {"speaker": "B", "voice": "female", "text": "Yes, but let's assign them this year, or we'll end up with ten desserts and no salad."}
            ],
            "questions": [
                {"q": "Where will the reunion be held?", "options": ["Grandma's house", "The community hall", "A restaurant"], "ans": "The community hall", "exp": "The garden is too small, so they book the community hall."},
                {"q": "When will the reunion take place?", "options": ["Last Saturday of July", "First Saturday of August", "First Saturday of July"], "ans": "First Saturday of August", "exp": "July doesn't suit the cousins; they choose the first Saturday of August."},
                {"q": "What change do they make to the food plan?", "options": ["Order catering", "Assign dishes in advance", "Have dessert only"], "ans": "Assign dishes in advance", "exp": "They decide to assign dishes to avoid ten desserts and no salad."}
            ]
        },
        "speaking": {
            "part1": [
                "Do you have a large or a small family?",
                "Who are you closest to in your family?",
                "Do you spend a lot of time with your relatives?",
                "How have families in your country changed in recent years?"
            ],
            "part2": {
                "cue_card": "Describe a family member you are close to.",
                "bullets": [
                    "who the person is",
                    "what they are like",
                    "what you do together",
                    "and explain why you are so close to them."
                ]
            },
            "part3": [
                "Is it better for children to grow up in a large family or a small one?",
                "How is the role of grandparents changing in modern families?",
                "Do you think family ties are weaker today than in the past?"
            ],
            "useful_language": [
                "We're a really close-knit family, to be honest.",
                "I take after my mother in terms of personality.",
                "I'd say family values are shifting rather than simply weakening.",
                "There's a strong bond between us, even though we live far apart."
            ]
        }
    },
    {
        "id": "sports_fitness",
        "title": "Sports & Fitness",
        "icon": "⚽",
        "blurb": "Discuss exercise, teams, competition and healthy lifestyles with active, idiomatic language.",
        "vocabulary": [
            {"term": "to work out", "pos": "verb", "ipa": "/wɜːk aʊt/", "respell": "wurk owt", "meaning": "to exercise, usually in a gym", "example": "I try to work out three times a week."},
            {"term": "stamina", "pos": "noun", "ipa": "/ˈstæmɪnə/", "respell": "STAM-i-nuh", "meaning": "the ability to sustain physical effort", "example": "Long-distance running builds stamina."},
            {"term": "to keep fit", "pos": "verb", "ipa": "/kiːp fɪt/", "respell": "keep fit", "meaning": "to stay in good physical condition", "example": "Cycling to work is how I keep fit."},
            {"term": "opponent", "pos": "noun", "ipa": "/əˈpəʊnənt/", "respell": "uh-POH-nuhnt", "meaning": "the person or team you compete against", "example": "Our opponents were much stronger this time."},
            {"term": "to take up", "pos": "verb", "ipa": "/teɪk ʌp/", "respell": "tayk up", "meaning": "to start doing a new activity", "example": "She took up swimming last year."},
            {"term": "competitive", "pos": "adj", "ipa": "/kəmˈpetɪtɪv/", "respell": "kuhm-PET-i-tiv", "meaning": "eager to win; involving competition", "example": "He's very competitive, even in friendly games."},
            {"term": "to warm up", "pos": "verb", "ipa": "/wɔːm ʌp/", "respell": "wawm up", "meaning": "to do gentle exercise before activity", "example": "Always warm up to avoid injury."},
            {"term": "endurance", "pos": "noun", "ipa": "/ɪnˈdjʊərəns/", "respell": "in-DYOOR-uhnss", "meaning": "the ability to keep going despite difficulty", "example": "A marathon is the ultimate test of endurance."},
            {"term": "to be hooked on", "pos": "verb", "ipa": "/biː hʊkt ɒn/", "respell": "bee hookt on", "meaning": "to be very keen on something", "example": "I'm completely hooked on rock climbing."},
            {"term": "sedentary", "pos": "adj", "ipa": "/ˈsedəntri/", "respell": "SED-uhn-tree", "meaning": "involving a lot of sitting; inactive", "example": "Office workers often have sedentary lifestyles."},
            {"term": "to unwind", "pos": "verb", "ipa": "/ʌnˈwaɪnd/", "respell": "un-WYND", "meaning": "to relax after effort or stress", "example": "A gentle jog helps me unwind."},
            {"term": "team spirit", "pos": "noun", "ipa": "/ˈtiːm ˌspɪrɪt/", "respell": "TEEM spi-rit", "meaning": "a feeling of unity and cooperation in a group", "example": "Our coach really built up team spirit."},
            {"term": "to pull a muscle", "pos": "verb", "ipa": "/pʊl ə ˈmʌsl/", "respell": "pool uh MUSS-uhl", "meaning": "to injure a muscle by straining it", "example": "He pulled a muscle during the warm-up."},
            {"term": "the underdog", "pos": "noun", "ipa": "/ˈʌndədɒɡ/", "respell": "UN-duh-dog", "meaning": "the competitor expected to lose", "example": "Everyone loves it when the underdog wins."}
        ],
        "phrases": [
            {"phrase": "to get into shape", "meaning": "to become physically fit", "example": "I joined a gym to get into shape."},
            {"phrase": "to break a sweat", "meaning": "to exercise hard enough to sweat", "example": "A proper workout should make you break a sweat."},
            {"phrase": "no pain, no gain", "meaning": "effort is needed to achieve results", "example": "My trainer keeps saying 'no pain, no gain'."},
            {"phrase": "a couch potato", "meaning": "a very inactive person", "example": "I was a bit of a couch potato before I took up football."},
            {"phrase": "to be on the ball", "meaning": "to be alert and quick to react", "example": "You have to be on the ball in a fast game like squash."},
            {"phrase": "to give it your all", "meaning": "to make a maximum effort", "example": "The whole team gave it their all in the final."}
        ],
        "grammar": {
            "point": "Verbs followed by gerund (-ing) or infinitive after sport/leisure verbs",
            "rule": "Some verbs take a gerund: enjoy, avoid, give up, keep (on), finish, practise. Others take 'to + infinitive': decide, want, hope, plan, learn, manage, agree. A few change meaning: 'stop running' (quit) vs 'stop to rest' (pause in order to). After prepositions, always use '-ing': 'good at swimming', 'keen on cycling', 'by training hard'.",
            "examples": [
                "I enjoy playing team sports but I've given up smoking.",
                "She decided to take up yoga and hopes to compete next year.",
                "x I'm keen on to run -> I'm keen on running.",
                "He stopped to drink water, then kept on running."
            ],
            "drills": [
                {"q": "Choose: 'She gave up ______ after the injury.'", "options": ["to run", "running", "run", "runs"], "ans": "running", "exp": "'Give up' is followed by a gerund."},
                {"q": "Choose: 'They decided ______ a marathon.'", "options": ["entering", "to enter", "enter", "entered"], "ans": "to enter", "exp": "'Decide' takes a to-infinitive."},
                {"q": "Choose: 'He's very good at ______.'", "options": ["to swim", "swim", "swimming", "swam"], "ans": "swimming", "exp": "After the preposition 'at', use the gerund."},
                {"q": "Choose: 'We kept on ______ despite the rain.'", "options": ["to play", "play", "playing", "played"], "ans": "playing", "exp": "'Keep on' is followed by a gerund."}
            ]
        },
        "reading": {
            "title": "The Benefits of Team Sport",
            "passage": (
                "Most advice about exercise focuses on its effect on the body, yet a growing body of research points to the social and mental benefits of team sport in "
                "particular. Playing in a team, studies suggest, is associated with lower rates of anxiety than exercising alone, perhaps because it combines physical "
                "activity with regular social contact and a shared sense of purpose.\n\n"
                "There is a practical dimension too. People who join a club are more likely to keep exercising over the long term than those who rely on individual "
                "motivation, since a fixed match on Saturday is harder to skip than a solitary run. Researchers are careful not to overstate the case; team sport is not "
                "for everyone, and competitive pressure can occasionally do more harm than good. On balance, however, the evidence suggests that the companionship of a "
                "team is a powerful, and often overlooked, reason to take part."
            ),
            "questions": [
                {"q": "True / False / Not Given: Team sport is linked to lower anxiety than exercising alone.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "It is 'associated with lower rates of anxiety than exercising alone'."},
                {"q": "Why are club members more likely to keep exercising?", "options": ["Clubs are cheaper", "A fixed match is harder to skip than a solitary run", "They are paid to attend", "Running is boring"], "ans": "A fixed match is harder to skip than a solitary run", "exp": "The fixed Saturday match is harder to skip than a solitary run."},
                {"q": "True / False / Not Given: The passage claims team sport suits absolutely everyone.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "'Team sport is not for everyone' and pressure can do harm."},
                {"q": "The phrase 'often overlooked' suggests the social benefit is ______.", "options": ["well known", "frequently ignored", "harmful", "expensive"], "ans": "frequently ignored", "exp": "'Overlooked' means not noticed or considered."}
            ]
        },
        "listening": {
            "title": "Joining a Sports Club",
            "lines": [
                {"speaker": "A", "voice": "female", "text": "Hi, I'd like to join the badminton club. Do you train on Mondays?"},
                {"speaker": "B", "voice": "male", "text": "Mondays are for members only — beginners' sessions are on Wednesdays, actually."},
                {"speaker": "A", "voice": "female", "text": "Wednesdays suit me. Do I need to bring my own racket?"},
                {"speaker": "B", "voice": "male", "text": "We lend rackets for the first month, then you're expected to buy your own."},
                {"speaker": "A", "voice": "female", "text": "Great. And what's the monthly fee — twenty pounds?"},
                {"speaker": "B", "voice": "male", "text": "It was twenty, but students pay a reduced rate of twelve pounds. Have you got a student card?"}
            ],
            "questions": [
                {"q": "Which day will she attend?", "options": ["Monday", "Wednesday", "Friday"], "ans": "Wednesday", "exp": "Mondays are members-only; beginners train on Wednesdays."},
                {"q": "What is the rule about rackets?", "options": ["Always bring your own", "Borrowed for the first month", "Rackets are not allowed"], "ans": "Borrowed for the first month", "exp": "Rackets are lent for the first month, then members buy their own."},
                {"q": "How much will she pay as a student?", "options": ["£20", "£12", "Free"], "ans": "£12", "exp": "Students pay a reduced rate of £12."}
            ]
        },
        "speaking": {
            "part1": [
                "Do you play any sports or do any kind of exercise?",
                "Did you enjoy sport when you were at school?",
                "Do you prefer watching sport or taking part in it?",
                "Is sport popular in your country?"
            ],
            "part2": {
                "cue_card": "Describe a sport or physical activity you enjoy doing.",
                "bullets": [
                    "what the activity is",
                    "how and when you started it",
                    "how often you do it",
                    "and explain why you enjoy it."
                ]
            },
            "part3": [
                "Why do you think some people dislike exercise?",
                "Should governments spend money on sport for ordinary people or on elite athletes?",
                "How can schools encourage children to be more active?"
            ],
            "useful_language": [
                "I'm absolutely hooked on it — it's how I unwind.",
                "It really builds up your stamina and endurance over time.",
                "I'd argue participation matters more than winning medals.",
                "Before I took it up, I was a bit of a couch potato, honestly."
            ]
        }
    }
]
