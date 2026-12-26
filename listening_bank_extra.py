"""25 additional IELTS Listening dialogues (51-75), spanning Parts 1-4. Takes the bank from 50 to 75."""

LISTENING_EXTRA = [
    # ---------------- PART 1 (51-58): transactional, everyday ----------------
    {
        "id": "l51", "part": "Part 1", "title": "51. Leisure Centre Membership Enquiry",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Hi, I'd like to join the leisure centre. The annual fee is ninety pounds, isn't it?"},
            {"speaker": "B", "voice": "male", "text": "It was ninety last year — oh, hang on, it's gone up to a hundred and five for the standard plan now."},
            {"speaker": "A", "voice": "female", "text": "Fair enough. And does that include the swimming pool?"},
            {"speaker": "B", "voice": "male", "text": "The gym, yes; the pool is a separate ten-pound add-on each month, actually."},
            {"speaker": "A", "voice": "female", "text": "Right. Can I start on Monday the third?"},
            {"speaker": "B", "voice": "male", "text": "Oops, the system opens new memberships on the first of the month, so it'd be the first, not the third."}
        ],
        "questions": [
            {"id": "l51q1", "q": "What is the current annual standard fee?", "options": ["£90", "£105", "£115"], "ans": "£105", "exp": "'oh, hang on' corrects £90 up to £105."},
            {"id": "l51q2", "q": "What does the standard plan include?", "options": ["Gym only", "Pool only", "Gym and pool"], "ans": "Gym only", "exp": "The pool is a separate add-on."},
            {"id": "l51q3", "q": "When will her membership start?", "options": ["3rd", "1st", "Monday"], "ans": "1st", "exp": "'Oops' corrects the 3rd to the 1st of the month."}
        ]
    },
    {
        "id": "l52", "part": "Part 1", "title": "52. Restaurant Table Reservation",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I'd like to book a table for six on Friday evening, around seven."},
            {"speaker": "B", "voice": "female", "text": "Seven is fully booked on Friday, I'm afraid — we could do half past eight, or seven on Saturday instead."},
            {"speaker": "A", "voice": "male", "text": "Let's take the half past eight on Friday. Is there a window table?"},
            {"speaker": "B", "voice": "female", "text": "Window seats are reserved for parties of eight or more — sorry — but I can give you the terrace."},
            {"speaker": "A", "voice": "male", "text": "The terrace is fine. The name's Okoro — O-K-O-R-O."}
        ],
        "questions": [
            {"id": "l52q1", "q": "What time is the table finally booked for?", "options": ["7:00 Friday", "8:30 Friday", "7:00 Saturday"], "ans": "8:30 Friday", "exp": "Seven on Friday was full; he takes the 8:30 slot."},
            {"id": "l52q2", "q": "Where will the party sit?", "options": ["Window", "Terrace", "Main hall"], "ans": "Terrace", "exp": "Window seats need a party of eight; they get the terrace."},
            {"id": "l52q3", "q": "How many people is the booking for?", "options": ["Six", "Seven", "Eight"], "ans": "Six", "exp": "He asks for a table for six at the start."}
        ]
    },
    {
        "id": "l53", "part": "Part 1", "title": "53. Lost Property Office",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "I left a bag on the number 12 bus this morning. It's a black rucksack."},
            {"speaker": "B", "voice": "male", "text": "We have two black bags handed in. Was it the number 12 or the 21? People often mix them up."},
            {"speaker": "A", "voice": "female", "text": "Definitely the 12. There's a red water bottle in the side pocket."},
            {"speaker": "B", "voice": "male", "text": "Hmm, one has a blue bottle... oh, wait, here's one with a red bottle. That matches."},
            {"speaker": "A", "voice": "female", "text": "Brilliant. Do I need to pay a handling fee?"},
            {"speaker": "B", "voice": "male", "text": "There used to be a two-pound fee, but it's free to collect within 48 hours now."}
        ],
        "questions": [
            {"id": "l53q1", "q": "Which bus did she travel on?", "options": ["Number 12", "Number 21", "Number 2"], "ans": "Number 12", "exp": "She confirms 'definitely the 12' despite the mix-up prompt."},
            {"id": "l53q2", "q": "What identifies her bag?", "options": ["A blue bottle", "A red bottle", "A laptop"], "ans": "A red bottle", "exp": "'oh, wait' finds the bag with the red bottle."},
            {"id": "l53q3", "q": "How much will she pay to collect it?", "options": ["£2", "Nothing", "£12"], "ans": "Nothing", "exp": "The fee was dropped; collection is free within 48 hours."}
        ]
    },
    {
        "id": "l54", "part": "Part 1", "title": "54. Evening Language Class Sign-up",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I'd like to enrol in the Spanish evening class. It runs on Tuesdays, right?"},
            {"speaker": "B", "voice": "female", "text": "Beginners is Tuesdays; but you mentioned you've studied before, so intermediate on Thursdays would suit you better."},
            {"speaker": "A", "voice": "male", "text": "Thursdays it is. And the course is twelve weeks?"},
            {"speaker": "B", "voice": "female", "text": "It's ten weeks, plus an optional revision session at the end, so eleven if you count that."},
            {"speaker": "A", "voice": "male", "text": "Great. Should I bring the textbook to the first class?"},
            {"speaker": "B", "voice": "female", "text": "No need — the first book is provided; you only buy the second one from week six."}
        ],
        "questions": [
            {"id": "l54q1", "q": "Which class will he join?", "options": ["Beginners (Tuesday)", "Intermediate (Thursday)", "Advanced (Friday)"], "ans": "Intermediate (Thursday)", "exp": "His prior study makes intermediate on Thursday the fit."},
            {"id": "l54q2", "q": "How many weeks is the core course?", "options": ["Ten", "Eleven", "Twelve"], "ans": "Ten", "exp": "Ten weeks, with an optional eleventh revision session."},
            {"id": "l54q3", "q": "What should he do about the textbook?", "options": ["Buy it before class", "Nothing for the first book", "Borrow from the library"], "ans": "Nothing for the first book", "exp": "The first book is provided; the second is bought from week six."}
        ]
    },
    {
        "id": "l55", "part": "Part 1", "title": "55. Holiday Cottage Booking",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "We'd like the lakeside cottage for a week in August, from the tenth."},
            {"speaker": "B", "voice": "male", "text": "The tenth to the seventeenth... that week's taken, but the fourth to the eleventh is open."},
            {"speaker": "A", "voice": "female", "text": "Let's take the fourth to the eleventh, then. Is parking included?"},
            {"speaker": "B", "voice": "male", "text": "One space is included; a second car is five pounds a night extra."},
            {"speaker": "A", "voice": "female", "text": "Just the one car. And is the deposit a hundred pounds?"},
            {"speaker": "B", "voice": "male", "text": "It was a hundred — actually, we've lowered it to seventy-five this season."}
        ],
        "questions": [
            {"id": "l55q1", "q": "Which dates will they stay?", "options": ["10th-17th", "4th-11th", "1st-8th"], "ans": "4th-11th", "exp": "Their first choice was booked; they take the 4th-11th."},
            {"id": "l55q2", "q": "What is the parking arrangement?", "options": ["One space included", "Two spaces included", "No parking"], "ans": "One space included", "exp": "One space free; a second car costs extra, which they decline."},
            {"id": "l55q3", "q": "How much is the deposit?", "options": ["£100", "£75", "£50"], "ans": "£75", "exp": "'actually' lowers the deposit from £100 to £75."}
        ]
    },
    {
        "id": "l56", "part": "Part 1", "title": "56. Dentist Appointment Scheduling",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I'd like a check-up. Could I come in on Wednesday morning?"},
            {"speaker": "B", "voice": "female", "text": "Dr. Lee is away Wednesday — we have Thursday at nine, or Wednesday afternoon with Dr. Shah."},
            {"speaker": "A", "voice": "male", "text": "I'll see Dr. Shah on Wednesday afternoon. What time?"},
            {"speaker": "B", "voice": "female", "text": "Two fifteen. Oh, and please arrive ten minutes early to update your records."},
            {"speaker": "A", "voice": "male", "text": "Will do. Is the check-up still forty pounds?"},
            {"speaker": "B", "voice": "female", "text": "Forty for the check-up, but if you need an X-ray that's an extra fifteen."}
        ],
        "questions": [
            {"id": "l56q1", "q": "When is his appointment?", "options": ["Wednesday morning", "Wednesday afternoon", "Thursday morning"], "ans": "Wednesday afternoon", "exp": "He chooses Dr. Shah on Wednesday afternoon."},
            {"id": "l56q2", "q": "What time should he actually arrive?", "options": ["2:15", "2:05", "2:25"], "ans": "2:05", "exp": "The slot is 2:15 but he must arrive ten minutes early."},
            {"id": "l56q3", "q": "What is the basic check-up fee?", "options": ["£40", "£55", "£15"], "ans": "£40", "exp": "£40 for the check-up; the X-ray is a separate charge."}
        ]
    },
    {
        "id": "l57", "part": "Part 1", "title": "57. Gym Personal Trainer Booking",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "I'd like to book sessions with a personal trainer, maybe twice a week."},
            {"speaker": "B", "voice": "male", "text": "We recommend starting once a week — twice can be a lot at first; you can always add a second later."},
            {"speaker": "A", "voice": "female", "text": "Okay, once a week to begin. Mornings work best for me."},
            {"speaker": "B", "voice": "male", "text": "Our morning trainer, Sam, has Monday or Friday free. Which suits?"},
            {"speaker": "A", "voice": "female", "text": "Friday, please. And each session is an hour?"},
            {"speaker": "B", "voice": "male", "text": "Fifty minutes of training, plus a ten-minute cool-down, so an hour in total."}
        ],
        "questions": [
            {"id": "l57q1", "q": "How often will she train at first?", "options": ["Once a week", "Twice a week", "Every day"], "ans": "Once a week", "exp": "The trainer advises starting once a week."},
            {"id": "l57q2", "q": "Which day does she choose?", "options": ["Monday", "Friday", "Wednesday"], "ans": "Friday", "exp": "She picks Friday morning with Sam."},
            {"id": "l57q3", "q": "How long is each full session?", "options": ["50 minutes", "One hour", "40 minutes"], "ans": "One hour", "exp": "50 minutes training plus a 10-minute cool-down."}
        ]
    },
    {
        "id": "l58", "part": "Part 1", "title": "58. Course Book Order at the Bookshop",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I need to order the economics textbook, third edition."},
            {"speaker": "B", "voice": "female", "text": "The third edition is out of print — the fourth is the current one, and the content's nearly identical."},
            {"speaker": "A", "voice": "male", "text": "The fourth, then. How long for delivery?"},
            {"speaker": "B", "voice": "female", "text": "Normally five working days; but if you collect in store it's ready in two."},
            {"speaker": "A", "voice": "male", "text": "I'll collect in store. Can you text me when it arrives?"},
            {"speaker": "B", "voice": "female", "text": "Of course — just write your mobile number on the slip, not your email this time."}
        ],
        "questions": [
            {"id": "l58q1", "q": "Which edition will he order?", "options": ["Third", "Fourth", "Second"], "ans": "Fourth", "exp": "The third is out of print; he orders the fourth."},
            {"id": "l58q2", "q": "How soon will the book be ready for store collection?", "options": ["Five days", "Two days", "Same day"], "ans": "Two days", "exp": "In-store collection is ready in two working days."},
            {"id": "l58q3", "q": "How will he be contacted?", "options": ["Email", "Text message", "Phone call"], "ans": "Text message", "exp": "He is asked to leave his mobile number, not his email."}
        ]
    },
    # ---------------- PART 2 (59-64): monologue, information ----------------
    {
        "id": "l59", "part": "Part 2", "title": "59. Community Garden Open Day",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome to the community garden open day. Tours begin at the main gate every half hour from ten o'clock — except the first tour, which starts at quarter past ten because of the opening speech."},
            {"speaker": "A", "voice": "female", "text": "The plant sale is in the greenhouse, not the car park as the leaflet said; the leaflet is out of date. Cash and card are both accepted there."},
            {"speaker": "A", "voice": "female", "text": "Children's activities run all afternoon in the orchard. Please note the pond area is closed today for safety reasons."}
        ],
        "questions": [
            {"id": "l59q1", "q": "When does the first tour start?", "options": ["10:00", "10:15", "10:30"], "ans": "10:15", "exp": "The first tour is delayed to 10:15 by the opening speech."},
            {"id": "l59q2", "q": "Where is the plant sale held?", "options": ["Car park", "Greenhouse", "Orchard"], "ans": "Greenhouse", "exp": "The sale is in the greenhouse; the leaflet is out of date."},
            {"id": "l59q3", "q": "Which area is closed today?", "options": ["The orchard", "The pond", "The greenhouse"], "ans": "The pond", "exp": "The pond area is closed for safety."}
        ]
    },
    {
        "id": "l60", "part": "Part 2", "title": "60. New Library App Announcement",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I'm pleased to introduce our new library app. With it you can renew books, reserve study rooms and access e-journals from home."},
            {"speaker": "A", "voice": "male", "text": "Loans renew automatically up to three times — after that you'll need to bring the book in. One correction to the poster: the maximum loan is now four weeks, not two."},
            {"speaker": "A", "voice": "male", "text": "Study rooms can be booked up to seven days ahead. If you're more than fifteen minutes late, the booking is released to someone else."}
        ],
        "questions": [
            {"id": "l60q1", "q": "How many times do loans renew automatically?", "options": ["Twice", "Three times", "Unlimited"], "ans": "Three times", "exp": "Loans renew automatically up to three times."},
            {"id": "l60q2", "q": "What is the maximum loan period now?", "options": ["Two weeks", "Four weeks", "Seven weeks"], "ans": "Four weeks", "exp": "The speaker corrects the poster: four weeks, not two."},
            {"id": "l60q3", "q": "After how long is a late room booking released?", "options": ["Five minutes", "Fifteen minutes", "Thirty minutes"], "ans": "Fifteen minutes", "exp": "Bookings are released after fifteen minutes."}
        ]
    },
    {
        "id": "l61", "part": "Part 2", "title": "61. Museum Visitor Briefing",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome to the maritime museum. The main galleries are on the ground and first floors; the second floor is staff-only, so please don't go up there."},
            {"speaker": "A", "voice": "female", "text": "Photography is allowed everywhere except the manuscript room — flash damages the old paper. Lockers for bags are by the entrance, and they're free, though you'll need a one-pound coin that's refunded afterwards."},
            {"speaker": "A", "voice": "female", "text": "The café closes at four, half an hour before the museum itself, so do get your refreshments in good time."}
        ],
        "questions": [
            {"id": "l61q1", "q": "Which floor is off-limits to visitors?", "options": ["Ground floor", "First floor", "Second floor"], "ans": "Second floor", "exp": "The second floor is staff-only."},
            {"id": "l61q2", "q": "Where is photography NOT allowed?", "options": ["The café", "The manuscript room", "The entrance"], "ans": "The manuscript room", "exp": "Flash damages the old paper there."},
            {"id": "l61q3", "q": "When does the café close?", "options": ["3:30", "4:00", "4:30"], "ans": "4:00", "exp": "The café closes at four, half an hour before the museum."}
        ]
    },
    {
        "id": "l62", "part": "Part 2", "title": "62. Charity Fun Run Instructions",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Thanks for joining our charity fun run. Registration is at the sports pavilion from eight; the race itself starts at nine sharp."},
            {"speaker": "A", "voice": "male", "text": "There are two routes: the five-kilometre loop around the park and the ten-kilometre route along the river. Beginners should take the five; both finish at the pavilion."},
            {"speaker": "A", "voice": "male", "text": "Water stations are at the two and six kilometre marks. One change from last year: medals are given to everyone who finishes, not just the top three."}
        ],
        "questions": [
            {"id": "l62q1", "q": "What time does the race start?", "options": ["8:00", "9:00", "10:00"], "ans": "9:00", "exp": "Registration is at eight; the race starts at nine."},
            {"id": "l62q2", "q": "Which route is recommended for beginners?", "options": ["5 km", "10 km", "Either"], "ans": "5 km", "exp": "Beginners are advised to take the five-kilometre loop."},
            {"id": "l62q3", "q": "Who receives a medal this year?", "options": ["Top three only", "Everyone who finishes", "Nobody"], "ans": "Everyone who finishes", "exp": "The change is that all finishers get a medal."}
        ]
    },
    {
        "id": "l63", "part": "Part 2", "title": "63. Student Accommodation Induction",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome to Maple Halls. Your room key also opens the main entrance and the laundry — but not the bike store, which needs a separate fob from reception."},
            {"speaker": "A", "voice": "female", "text": "Quiet hours are from eleven at night to seven in the morning. The cleaner visits shared kitchens on Mondays, so please clear your items the night before."},
            {"speaker": "A", "voice": "female", "text": "Rubbish goes in the bins behind Block C — recycling on the left, general waste on the right. Don't leave bags in the corridors; it's a fire hazard."}
        ],
        "questions": [
            {"id": "l63q1", "q": "What does the room key NOT open?", "options": ["Main entrance", "Laundry", "Bike store"], "ans": "Bike store", "exp": "The bike store needs a separate fob."},
            {"id": "l63q2", "q": "When does the cleaner visit shared kitchens?", "options": ["Mondays", "Fridays", "Weekends"], "ans": "Mondays", "exp": "Kitchens are cleaned on Mondays."},
            {"id": "l63q3", "q": "Where is recycling placed?", "options": ["On the left behind Block C", "On the right behind Block C", "In the corridor"], "ans": "On the left behind Block C", "exp": "Recycling is on the left, general waste on the right."}
        ]
    },
    {
        "id": "l64", "part": "Part 2", "title": "64. Nature Reserve Guided Walk",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Good morning, and welcome to Fenwick Nature Reserve. Today's walk lasts about two hours and covers roughly four kilometres on mostly flat paths."},
            {"speaker": "A", "voice": "male", "text": "We'll stop first at the bird hide, then the wildflower meadow. The marsh boardwalk is closed for repairs, so we'll skip that section and head straight to the woodland."},
            {"speaker": "A", "voice": "male", "text": "Please keep dogs on leads near the nesting areas, and stay on the marked paths. The visitor centre sells hot drinks until three."}
        ],
        "questions": [
            {"id": "l64q1", "q": "How long is the walk?", "options": ["About one hour", "About two hours", "About three hours"], "ans": "About two hours", "exp": "The walk lasts about two hours over four kilometres."},
            {"id": "l64q2", "q": "Which section will be skipped?", "options": ["The bird hide", "The marsh boardwalk", "The woodland"], "ans": "The marsh boardwalk", "exp": "The boardwalk is closed for repairs."},
            {"id": "l64q3", "q": "Until when are hot drinks sold?", "options": ["2:00", "3:00", "4:00"], "ans": "3:00", "exp": "The visitor centre sells hot drinks until three."}
        ]
    },
    # ---------------- PART 3 (65-70): academic discussion ----------------
    {
        "id": "l65", "part": "Part 3", "title": "65. Dissertation Topic Discussion",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "I was going to write my dissertation on urban air quality, but there's so much existing work. Dr. Reyes suggested narrowing it."},
            {"speaker": "B", "voice": "female", "text": "She's right. On reflection, focusing on air quality near schools specifically would give you a clearer gap to fill."},
            {"speaker": "A", "voice": "male", "text": "Good point — schools it is. Should I use the city's open sensor data or collect my own?"},
            {"speaker": "B", "voice": "female", "text": "Collecting your own takes months. The open data is reliable enough for a dissertation, so I'd use that and save the time for analysis."}
        ],
        "questions": [
            {"id": "l65q1", "q": "What will the dissertation focus on?", "options": ["Urban air quality in general", "Air quality near schools", "Traffic noise"], "ans": "Air quality near schools", "exp": "'On reflection' narrows the topic to schools."},
            {"id": "l65q2", "q": "Which data source is recommended?", "options": ["Self-collected data", "The city's open sensor data", "Historical archives"], "ans": "The city's open sensor data", "exp": "Open data is reliable enough and saves months."},
            {"id": "l65q3", "q": "Why avoid collecting his own data?", "options": ["It is unreliable", "It takes months", "It is illegal"], "ans": "It takes months", "exp": "Self-collection 'takes months', leaving less time for analysis."}
        ]
    },
    {
        "id": "l66", "part": "Part 3", "title": "66. Group Presentation Planning",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "For the presentation, I thought I'd cover the introduction and the history section."},
            {"speaker": "B", "voice": "male", "text": "That's a lot for one person. Why don't you take the introduction, and I'll handle the history — it links to my research anyway."},
            {"speaker": "A", "voice": "female", "text": "Makes sense. Priya can do the case studies, then. How long should each part be?"},
            {"speaker": "B", "voice": "male", "text": "The whole thing is fifteen minutes, so about five each, leaving a couple of minutes for questions."}
        ],
        "questions": [
            {"id": "l66q1", "q": "Which section will the woman present?", "options": ["Introduction and history", "Introduction only", "Case studies"], "ans": "Introduction only", "exp": "The man takes the history, so she keeps only the introduction."},
            {"id": "l66q2", "q": "Who will present the case studies?", "options": ["The woman", "The man", "Priya"], "ans": "Priya", "exp": "Priya is assigned the case studies."},
            {"id": "l66q3", "q": "How long is each person's part?", "options": ["About five minutes", "About ten minutes", "Fifteen minutes"], "ans": "About five minutes", "exp": "Fifteen minutes split three ways is about five each."}
        ]
    },
    {
        "id": "l67", "part": "Part 3", "title": "67. Lab Report Feedback Session",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Professor, you marked down our lab report. Was it the results section?"},
            {"speaker": "B", "voice": "female", "text": "The results were fine, actually. The weakness was the discussion — you described the data but didn't interpret what they mean."},
            {"speaker": "A", "voice": "male", "text": "I see. Should we also add more references?"},
            {"speaker": "B", "voice": "female", "text": "Your referencing is adequate. Focus your effort on the discussion and tighten the conclusion — those two changes will lift the grade most."}
        ],
        "questions": [
            {"id": "l67q1", "q": "Which section was the main weakness?", "options": ["Results", "Discussion", "References"], "ans": "Discussion", "exp": "'actually' corrects the student: the results were fine; the discussion was weak."},
            {"id": "l67q2", "q": "What was wrong with that section?", "options": ["Data were missing", "Data were described but not interpreted", "It was too short"], "ans": "Data were described but not interpreted", "exp": "He described the data but did not interpret them."},
            {"id": "l67q3", "q": "What does the professor say about references?", "options": ["Add many more", "They are adequate", "Remove some"], "ans": "They are adequate", "exp": "Referencing is adequate; effort should go elsewhere."}
        ]
    },
    {
        "id": "l68", "part": "Part 3", "title": "68. Fieldwork Logistics Review",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "For the coastal survey, I booked the minibus for the whole day. Is that right?"},
            {"speaker": "B", "voice": "male", "text": "We only need it for the morning — the afternoon site is within walking distance, so a half-day booking saves money."},
            {"speaker": "A", "voice": "female", "text": "Good thinking. And we need waterproofs and the sampling kit. Anything else?"},
            {"speaker": "B", "voice": "male", "text": "Don't forget the tide timetable — if we miss low tide we can't reach the rock pools, and that's the whole point."}
        ],
        "questions": [
            {"id": "l68q1", "q": "How long is the minibus now needed?", "options": ["Whole day", "Morning only", "Afternoon only"], "ans": "Morning only", "exp": "The afternoon site is walkable, so a half-day booking suffices."},
            {"id": "l68q2", "q": "What does the man stress they must not forget?", "options": ["The tide timetable", "Extra food", "A camera"], "ans": "The tide timetable", "exp": "Missing low tide means no access to the rock pools."},
            {"id": "l68q3", "q": "Why is low tide important?", "options": ["For parking", "To reach the rock pools", "For the minibus"], "ans": "To reach the rock pools", "exp": "The rock pools are reachable only at low tide."}
        ]
    },
    {
        "id": "l69", "part": "Part 3", "title": "69. Survey Design Tutorial",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Our questionnaire has thirty questions. We thought longer meant more data."},
            {"speaker": "B", "voice": "female", "text": "Longer usually means more drop-outs, not more data. Cut it to fifteen well-chosen questions and response rates will improve."},
            {"speaker": "A", "voice": "male", "text": "Right. We also used some leading questions, didn't we?"},
            {"speaker": "B", "voice": "female", "text": "Yes — rephrase those neutrally, or your results will be biased. That's more important than the length, honestly."}
        ],
        "questions": [
            {"id": "l69q1", "q": "What does the tutor advise about length?", "options": ["Keep thirty questions", "Cut to fifteen", "Add more questions"], "ans": "Cut to fifteen", "exp": "Fewer, well-chosen questions improve response rates."},
            {"id": "l69q2", "q": "What is the most important fix?", "options": ["Shortening it", "Rephrasing leading questions neutrally", "Changing the font"], "ans": "Rephrasing leading questions neutrally", "exp": "The tutor calls this more important than length."},
            {"id": "l69q3", "q": "Why were longer surveys a problem?", "options": ["They cost more", "They cause more drop-outs", "They are illegal"], "ans": "They cause more drop-outs", "exp": "'Longer usually means more drop-outs, not more data.'"}
        ]
    },
    {
        "id": "l70", "part": "Part 3", "title": "70. Reading List Prioritisation",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "There are forty items on the reading list. I feel I have to read them all before writing."},
            {"speaker": "B", "voice": "male", "text": "You don't. The starred items are essential; the rest are background. Read the starred ones closely and skim the others as needed."},
            {"speaker": "A", "voice": "female", "text": "That's a relief. Should I take notes on everything?"},
            {"speaker": "B", "voice": "male", "text": "Only on the essential readings. For the background ones, just note the main argument and move on — otherwise you'll never start writing."}
        ],
        "questions": [
            {"id": "l70q1", "q": "Which items must be read closely?", "options": ["All forty", "The starred items", "None"], "ans": "The starred items", "exp": "Starred items are essential; the rest are background."},
            {"id": "l70q2", "q": "How should the background readings be handled?", "options": ["Read closely", "Skimmed as needed", "Ignored entirely"], "ans": "Skimmed as needed", "exp": "The rest can be skimmed as needed."},
            {"id": "l70q3", "q": "Where should detailed notes be taken?", "options": ["On everything", "Only on essential readings", "On background readings"], "ans": "Only on essential readings", "exp": "Detailed notes only for the essential readings."}
        ]
    },
    # ---------------- PART 4 (71-75): academic lecture ----------------
    {
        "id": "l71", "part": "Part 4", "title": "71. Lecture: The Domestication of the Horse",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Today we examine the domestication of the horse. Evidence suggests it began on the steppes of Central Asia around 5,500 years ago, considerably later than the domestication of cattle or sheep."},
            {"speaker": "A", "voice": "male", "text": "One key piece of evidence is wear on ancient horse teeth, consistent with the use of a bit. Another is the chemical residue of mare's milk found in pottery, showing that horses were not only ridden but also milked."},
            {"speaker": "A", "voice": "male", "text": "The impact was profound: horses transformed transport, warfare and trade, allowing ideas and languages to spread across vast distances far more quickly than before."}
        ],
        "questions": [
            {"id": "l71q1", "q": "Where did horse domestication begin?", "options": ["Central Asian steppes", "Western Europe", "North Africa"], "ans": "Central Asian steppes", "exp": "It began on the steppes of Central Asia."},
            {"id": "l71q2", "q": "What does tooth wear indicate?", "options": ["Use of a bit", "Poor diet", "Old age"], "ans": "Use of a bit", "exp": "Tooth wear is consistent with the use of a bit."},
            {"id": "l71q3", "q": "What did pottery residue reveal?", "options": ["Horses were milked", "Horses were painted", "Horses ate grain"], "ans": "Horses were milked", "exp": "Mare's milk residue shows horses were milked as well as ridden."}
        ]
    },
    {
        "id": "l72", "part": "Part 4", "title": "72. Lecture: Coral Reef Bleaching",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Coral reefs owe their colour to tiny algae living inside the coral tissue, which also supply most of the coral's food through photosynthesis."},
            {"speaker": "A", "voice": "female", "text": "When water temperatures rise even slightly for a sustained period, the coral expels these algae, turning white — a process called bleaching. A bleached coral is not dead, but it is starving and highly vulnerable."},
            {"speaker": "A", "voice": "female", "text": "Recovery is possible if conditions return to normal quickly, but repeated bleaching events, which are becoming more frequent, leave reefs little time to recover."}
        ],
        "questions": [
            {"id": "l72q1", "q": "What gives coral most of its food?", "options": ["Algae via photosynthesis", "Plankton it catches", "Minerals in the water"], "ans": "Algae via photosynthesis", "exp": "The algae supply most of the coral's food through photosynthesis."},
            {"id": "l72q2", "q": "What causes bleaching?", "options": ["Sustained slight temperature rise", "Darkness", "Low salinity only"], "ans": "Sustained slight temperature rise", "exp": "A sustained rise in temperature makes coral expel its algae."},
            {"id": "l72q3", "q": "What does the lecturer say about a bleached coral?", "options": ["It is already dead", "It is starving but not dead", "It recovers instantly"], "ans": "It is starving but not dead", "exp": "A bleached coral is starving and vulnerable, but not dead."}
        ]
    },
    {
        "id": "l73", "part": "Part 4", "title": "73. Lecture: The Origins of Paper Money",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Paper money first appeared in China over a thousand years ago, growing out of the receipts that merchants received when they deposited heavy strings of coins with trusted institutions."},
            {"speaker": "A", "voice": "male", "text": "Carrying a lightweight receipt was far more convenient than carrying the coins themselves, and in time these notes began to circulate as money in their own right."},
            {"speaker": "A", "voice": "male", "text": "The system worked only as long as people trusted that the notes could be exchanged for coin. When governments printed too many notes without backing, confidence collapsed and inflation followed — a lesson repeated many times since."}
        ],
        "questions": [
            {"id": "l73q1", "q": "Where did paper money first appear?", "options": ["China", "Italy", "Egypt"], "ans": "China", "exp": "Paper money first appeared in China over a thousand years ago."},
            {"id": "l73q2", "q": "What did the earliest notes originate from?", "options": ["Deposit receipts for coins", "Royal decrees", "Trade maps"], "ans": "Deposit receipts for coins", "exp": "They grew from receipts given when merchants deposited coins."},
            {"id": "l73q3", "q": "What caused confidence to collapse?", "options": ["Printing too many notes without backing", "Losing the receipts", "Melting the coins"], "ans": "Printing too many notes without backing", "exp": "Over-printing without backing destroyed confidence and caused inflation."}
        ]
    },
    {
        "id": "l74", "part": "Part 4", "title": "74. Lecture: Birdwing Migration",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Many migratory birds navigate using a combination of cues: the position of the sun, the stars at night, and remarkably, the Earth's magnetic field, which they appear to sense directly."},
            {"speaker": "A", "voice": "female", "text": "Young birds making their first journey often rely on an inherited direction and distance, essentially a genetic programme, whereas experienced adults can correct their course using landmarks they remember."},
            {"speaker": "A", "voice": "female", "text": "This is why displacing a young bird far off its route can leave it stranded, while an adult moved the same distance can usually find its way back."}
        ],
        "questions": [
            {"id": "l74q1", "q": "Which cue do the birds appear to sense directly?", "options": ["The magnetic field", "Air pressure", "Ocean currents"], "ans": "The magnetic field", "exp": "They appear to sense the Earth's magnetic field directly."},
            {"id": "l74q2", "q": "What do young birds rely on for a first journey?", "options": ["Remembered landmarks", "An inherited direction and distance", "Following adults only"], "ans": "An inherited direction and distance", "exp": "First-time migrants use an inherited, genetic programme."},
            {"id": "l74q3", "q": "Why can a displaced adult still find its way?", "options": ["It uses remembered landmarks to correct course", "It flies faster", "It has no route"], "ans": "It uses remembered landmarks to correct course", "exp": "Experienced adults correct course using remembered landmarks."}
        ]
    },
    {
        "id": "l75", "part": "Part 4", "title": "75. Lecture: The Development of Writing",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "The earliest known writing did not begin as literature or history, but as accounting. In ancient Mesopotamia, scribes pressed marks into clay tablets to record quantities of grain, livestock and other goods."},
            {"speaker": "A", "voice": "male", "text": "Over centuries, these simple pictographs became more abstract and stylised, eventually able to represent the sounds of speech rather than only objects. This shift is what allowed writing to express anything a person could say."},
            {"speaker": "A", "voice": "male", "text": "Crucially, writing had to be learned, and for a long time literacy was confined to a small class of specialists, which gave those who could read and write considerable power."}
        ],
        "questions": [
            {"id": "l75q1", "q": "What was the earliest writing used for?", "options": ["Accounting", "Poetry", "Law codes"], "ans": "Accounting", "exp": "The earliest writing recorded quantities of goods — accounting."},
            {"id": "l75q2", "q": "What key change did the symbols undergo?", "options": ["They came to represent speech sounds", "They grew larger", "They were carved in stone only"], "ans": "They came to represent speech sounds", "exp": "Pictographs became able to represent the sounds of speech."},
            {"id": "l75q3", "q": "Why did literacy give people power?", "options": ["It was confined to a small class of specialists", "It was free for all", "It replaced speech"], "ans": "It was confined to a small class of specialists", "exp": "Literacy was limited to a few specialists, giving them power."}
        ]
    }
]
