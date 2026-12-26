"""27 IELTS Listening Practice Dialogues: Part 1 (1-15) & Part 2 (16-27)."""

LISTENING_P1_P2 = [
    {
        "id": "l01", "part": "Part 1", "title": "1. Field Survey Equipment & Van Booking",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Hi Maya, let's finalize our field survey van booking. Should I reserve it for Thursday the twelfth?"},
            {"speaker": "B", "voice": "male", "text": "Oh, hang on! Doesn't the geology team take the van every Thursday? Let's book it for Friday the thirteenth instead."},
            {"speaker": "A", "voice": "female", "text": "Aha, good catch! Friday the thirteenth works. Also, how many GPS units are ready — twelve?"},
            {"speaker": "B", "voice": "male", "text": "Twelve... hmm, actually, two batteries failed charging overnight, so only ten units are usable."},
            {"speaker": "A", "voice": "female", "text": "Phew, thank goodness you checked! And we meet at Gate B, right?"},
            {"speaker": "B", "voice": "male", "text": "Oops, sorry — Gate B is repaving today, so meet outside Gate C at eight thirty."}
        ],
        "questions": [
            {"id": "l01q1", "q": "Which day did they book the field survey van?", "options": ["Thursday 12th", "Friday 13th", "Wednesday 11th"], "ans": "Friday 13th", "exp": "'Oh, hang on!' signals a correction away from Thursday 12th."},
            {"id": "l01q2", "q": "How many usable GPS units will they take?", "options": ["12", "10", "2"], "ans": "10", "exp": "'hmm, actually' reduces 12 down to 10 usable units."},
            {"id": "l01q3", "q": "Where will they meet?", "options": ["Gate A", "Gate B", "Gate C"], "ans": "Gate C", "exp": "'Oops, sorry' overrides Gate B."}
        ]
    },
    {
        "id": "l02", "part": "Part 1", "title": "2. Campus Library Registration & Hours",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Good morning! Does the main reading room open at eight a.m. every day?"},
            {"speaker": "B", "voice": "male", "text": "Monday through Friday, yes, at eight. Oh, wait — on Saturdays it opens at nine thirty a.m., and Sundays are closed."},
            {"speaker": "A", "voice": "female", "text": "Got it. How many books can I borrow at once — ten?"},
            {"speaker": "B", "voice": "male", "text": "Ten is for undergraduates! Since you're a postgraduate researcher, you can borrow up to twenty-five books."},
            {"speaker": "A", "voice": "female", "text": "And is there an annual deposit fee?"},
            {"speaker": "B", "voice": "male", "text": "We used to charge fifteen pounds, actually, though starting this semester membership is completely free with your student ID."}
        ],
        "questions": [
            {"id": "l02q1", "q": "What time does the reading room open on Saturdays?", "options": ["8:00 a.m.", "9:30 a.m.", "Closed"], "ans": "9:30 a.m.", "exp": "'Oh, wait' introduces the Saturday opening exception."},
            {"id": "l02q2", "q": "How many books can a postgraduate borrow?", "options": ["10", "15", "25"], "ans": "25", "exp": "10 applies only to undergraduates."},
            {"id": "l02q3", "q": "How much must the student pay for membership?", "options": ["£15", "£25", "Free (£0)"], "ans": "Free (£0)", "exp": "The £15 fee was phased out this semester."}
        ]
    },
    {
        "id": "l03", "part": "Part 1", "title": "3. Student Accommodation Studio Enquiry",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Hello, I'm calling about the Oakwood Hall studios advertised at two hundred and twenty pounds a week."},
            {"speaker": "B", "voice": "female", "text": "Ah, sorry! Two twenty was last term's rate — the updated weekly rent is two hundred and thirty-five pounds, including heating and Wi-Fi."},
            {"speaker": "A", "voice": "male", "text": "Fair enough. Does the building have bicycle storage?"},
            {"speaker": "B", "voice": "female", "text": "Yes, a shed behind Block C — oh, hang on, wait, Block C is for staff; student bikes go behind Block A."},
            {"speaker": "A", "voice": "male", "text": "Thanks! Should I email my passport scan to bookings at oakwood dot com?"},
            {"speaker": "B", "voice": "female", "text": "Oops, no, use applications at oakwood dot org, otherwise it gets lost in general mail."}
        ],
        "questions": [
            {"id": "l03q1", "q": "What is the current weekly rent?", "options": ["£220", "£235", "£250"], "ans": "£235", "exp": "'Ah, sorry!' cancels £220 as last term's rate."},
            {"id": "l03q2", "q": "Where do student bicycles go?", "options": ["Block A", "Block C", "Front gate"], "ans": "Block A", "exp": "Block C is for staff only."},
            {"id": "l03q3", "q": "Which email address should receive the passport scan?", "options": ["bookings@oakwood.com", "applications@oakwood.org", "staff@oakwood.org"], "ans": "applications@oakwood.org", "exp": "'Oops, no' corrects the domain and prefix."}
        ]
    },
    {
        "id": "l04", "part": "Part 1", "title": "4. University Sports Centre Membership",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Hi, I'd like to sign up for the student gym pass. Is it forty pounds per month?"},
            {"speaker": "B", "voice": "male", "text": "For external guests, yes. Wait a second — full-time students pay twenty-eight pounds, or twenty-four pounds if you use off-peak hours before four p.m."},
            {"speaker": "A", "voice": "female", "text": "I have afternoon lectures, so I'll mostly train at six p.m. Let's take the standard student pass."},
            {"speaker": "B", "voice": "male", "text": "Sure! Do you need an induction session on Monday morning?"},
            {"speaker": "A", "voice": "female", "text": "Monday's packed — oops, could we do Wednesday afternoon instead?"},
            {"speaker": "B", "voice": "male", "text": "No problem, Wednesday at three fifteen is wide open."}
        ],
        "questions": [
            {"id": "l04q1", "q": "How much will the student pay monthly?", "options": ["£40", "£28", "£24"], "ans": "£28", "exp": "She trains at 6 p.m. (peak), so she needs the £28 standard student pass."},
            {"id": "l04q2", "q": "Who pays £40 per month?", "options": ["Off-peak students", "External guests", "All swimmers"], "ans": "External guests", "exp": "£40 is only for external visitors."},
            {"id": "l04q3", "q": "When is her induction session?", "options": ["Monday morning", "Wednesday 3:15 p.m.", "Friday 4:00 p.m."], "ans": "Wednesday 3:15 p.m.", "exp": "'oops, could we do...' rejects Monday."}
        ]
    },
    {
        "id": "l05", "part": "Part 1", "title": "5. Evening Photography Workshop Booking",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Hello, I want to register for the digital photography short course starting next Tuesday."},
            {"speaker": "B", "voice": "female", "text": "Tuesday's beginner group is already full! However, two spots just opened in Thursday's seven o'clock evening class."},
            {"speaker": "A", "voice": "male", "text": "Thursday at seven works well. Should I bring my own DSLR camera?"},
            {"speaker": "B", "voice": "female", "text": "Oh, no need for the first two weeks — the studio lends cameras free; just bring an SD memory card of at least thirty-two gigabytes."},
            {"speaker": "A", "voice": "male", "text": "Great, and my surname is spelled M-A-R-T-E-N — oops, sorry, M-A-R-T-I-N with an I."}
        ],
        "questions": [
            {"id": "l05q1", "q": "Which evening will the caller attend the workshop?", "options": ["Tuesday", "Thursday", "Wednesday"], "ans": "Thursday", "exp": "Tuesday is full; Thursday at 7:00 has spaces."},
            {"id": "l05q2", "q": "What MUST the caller bring himself?", "options": ["A DSLR camera", "A 32GB SD memory card", "A tripod"], "ans": "A 32GB SD memory card", "exp": "Cameras are lent free; students bring the SD card."},
            {"id": "l05q3", "q": "How is the caller's surname spelled?", "options": ["MARTEN", "MARTIN", "MARTYN"], "ans": "MARTIN", "exp": "'oops, sorry, M-A-R-T-I-N with an I'."}
        ]
    },
    {
        "id": "l06", "part": "Part 1", "title": "6. Dental Clinic Appointment Reschedule",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Good afternoon, Riverside Dental. How can I help?"},
            {"speaker": "B", "voice": "male", "text": "Hi, I'm booked with Dr. Patel at ten a.m. tomorrow, but my train got delayed. Can I move to two p.m.?"},
            {"speaker": "A", "voice": "female", "text": "Let me check... Dr. Patel is in surgery at two. Oh, hang on — Dr. Evans has an opening at two thirty, or Dr. Patel has four fifteen."},
            {"speaker": "B", "voice": "male", "text": "I'd prefer to stay with Dr. Patel, so four fifteen is fine."},
            {"speaker": "A", "voice": "female", "text": "Booked! Please enter through the side garden door — actually, the main street entrance reopened yesterday, so use the front door."}
        ],
        "questions": [
            {"id": "l06q1", "q": "What time is the rescheduled appointment?", "options": ["10:00 a.m.", "2:30 p.m.", "4:15 p.m."], "ans": "4:15 p.m.", "exp": "He chooses to wait for Dr. Patel at 4:15 p.m."},
            {"id": "l06q2", "q": "Who will treat the caller?", "options": ["Dr. Patel", "Dr. Evans", "Dr. Lee"], "ans": "Dr. Patel", "exp": "He declined Dr. Evans at 2:30."},
            {"id": "l06q3", "q": "Which entrance should the caller use?", "options": ["Side garden door", "Front street door", "Rear car park"], "ans": "Front street door", "exp": "'actually' replaces the side door with the reopened front door."}
        ]
    },
    {
        "id": "l07", "part": "Part 1", "title": "7. Local Community Garden Volunteer Sign-Up",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Thanks for volunteering at Willow Park Garden! We meet every Saturday at nine a.m."},
            {"speaker": "B", "voice": "male", "text": "Great! Should I bring gardening gloves and a shovel?"},
            {"speaker": "A", "voice": "female", "text": "We keep plenty of shovels in the shed, though gloves run short, so please bring your own sturdy gloves and a sun hat."},
            {"speaker": "B", "voice": "male", "text": "Got it. Is the meeting spot beside the green greenhouse?"},
            {"speaker": "A", "voice": "female", "text": "Wait — we moved tools to the timber potting hut beside the pond last week, so meet at the pond instead."},
            {"speaker": "B", "voice": "male", "text": "And can my sixteen-year-old nephew join next week?"},
            {"speaker": "A", "voice": "female", "text": "Sure, anyone aged fourteen or over is welcome!"}
        ],
        "questions": [
            {"id": "l07q1", "q": "What item does the garden shed lack enough of?", "options": ["Shovels", "Sturdy gloves", "Watering cans"], "ans": "Sturdy gloves", "exp": "'gloves run short' — bring your own."},
            {"id": "l07q2", "q": "Where should volunteers meet?", "options": ["Green greenhouse", "Timber hut beside the pond", "Main street gate"], "ans": "Timber hut beside the pond", "exp": "'Wait — we moved...' shifts meeting spot to the pond."},
            {"id": "l07q3", "q": "What is the minimum volunteer age?", "options": ["14", "16", "18"], "ans": "14", "exp": "16-year-old is welcome because minimum is 14+."}
        ]
    },
    {
        "id": "l08", "part": "Part 1", "title": "8. City Rail Season Pass Application",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Hello, I commute daily from Westbridge to Central Station. How much is the monthly pass?"},
            {"speaker": "B", "voice": "female", "text": "Zone 1 to 3 is one hundred and ten pounds — oh, sorry, Westbridge moved into Zone 2 last April, so you only pay eighty-five pounds!"},
            {"speaker": "A", "voice": "male", "text": "Aha, brilliant savings! Does that cover weekend tram rides too?"},
            {"speaker": "B", "voice": "female", "text": "Only buses and trains on weekdays; however, if you add five pounds for the 'Plus' sticker, weekend trams are included."},
            {"speaker": "A", "voice": "male", "text": "Let's add the weekend tram option then — total ninety pounds."}
        ],
        "questions": [
            {"id": "l08q1", "q": "Why is the base commuter pass cheaper than £110?", "options": ["Student discount", "Westbridge moved to Zone 2", "Off-peak only"], "ans": "Westbridge moved to Zone 2", "exp": "'oh, sorry' updates Westbridge's zone change."},
            {"id": "l08q2", "q": "How much extra does weekend tram access cost?", "options": ["£5", "£15", "£25"], "ans": "£5", "exp": "Adds £5 for the 'Plus' option."},
            {"id": "l08q3", "q": "What total amount will the caller pay?", "options": ["£85", "£90", "£110"], "ans": "£90", "exp": "£85 base + £5 Plus sticker = £90."}
        ]
    },
    {
        "id": "l09", "part": "Part 1", "title": "9. Lost Laptop Enquiry at Airport Desk",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Lost Property Office, can I help?"},
            {"speaker": "B", "voice": "male", "text": "Yes, I left my silver laptop in a black sleeve on Flight BA402 — wait, no, BA402 was my outbound flight; I arrived on BA418 from Munich."},
            {"speaker": "A", "voice": "female", "text": "Let's check BA418. Did it have a blue luggage tag or stickers?"},
            {"speaker": "B", "voice": "male", "text": "No stickers, just a bright orange strap around the handle and my initials D-K on the zip."},
            {"speaker": "A", "voice": "female", "text": "Aha! We have it right here at Terminal 2 desk. Can you collect it before five p.m.?"},
            {"speaker": "B", "voice": "male", "text": "Actually, I'm already on the express train — can my sister pick it up at six thirty?"},
            {"speaker": "A", "voice": "female", "text": "Desk closes at six on weekdays, oops, except Thursdays when we stay open until eight. Since today is Thursday, six thirty is fine!"}
        ],
        "questions": [
            {"id": "l09q1", "q": "Which flight did the passenger lose the laptop on?", "options": ["BA402", "BA418", "BA480"], "ans": "BA418", "exp": "'wait, no' corrects outbound BA402 to arrival BA418."},
            {"id": "l09q2", "q": "What identifying feature is on the laptop sleeve?", "options": ["Blue luggage tag", "Orange strap", "University sticker"], "ans": "Orange strap", "exp": "No stickers — 'a bright orange strap'."},
            {"id": "l09q3", "q": "Why can his sister collect it at 6:30 p.m.?", "options": ["Desk is open 24 hours", "Thursday evening stays open until 8:00 p.m.", "Security holds it"], "ans": "Thursday evening stays open until 8:00 p.m.", "exp": "'oops, except Thursdays' changes closing from 6 to 8."}
        ]
    },
    {
        "id": "l10", "part": "Part 1", "title": "10. Language Exchange Café Registration",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Hi! I'd like to join the Spanish-English conversation club on Friday evenings."},
            {"speaker": "B", "voice": "female", "text": "Welcome! We meet at the Starlight Café — oh, hang on, Starlight is renovating this month, so we're meeting upstairs at Bean & Page Bookshop."},
            {"speaker": "A", "voice": "male", "text": "Okay, Bean & Page Bookshop. What level do I need? I'm intermediate B1."},
            {"speaker": "B", "voice": "female", "text": "B1 is ideal! Beginners meet at six, and intermediate tables run from seven to eight thirty."},
            {"speaker": "A", "voice": "male", "text": "And do we pay five pounds entry each week?"},
            {"speaker": "B", "voice": "female", "text": "No weekly fee! Just buy any hot drink or pastry from the bookshop counter."}
        ],
        "questions": [
            {"id": "l10q1", "q": "Where is the club meeting this month?", "options": ["Starlight Café", "Bean & Page Bookshop", "Central Library"], "ans": "Bean & Page Bookshop", "exp": "'oh, hang on' signals venue change during renovation."},
            {"id": "l10q2", "q": "What time should an intermediate B1 speaker arrive?", "options": ["6:00 p.m.", "7:00 p.m.", "8:30 p.m."], "ans": "7:00 p.m.", "exp": "6:00 is for beginners; intermediate runs 7:00-8:30."},
            {"id": "l10q3", "q": "What is the cost to attend?", "options": ["£5 weekly", "£10 monthly", "Buy one drink or pastry"], "ans": "Buy one drink or pastry", "exp": "There is no weekly fee."}
        ]
    },
    {
        "id": "l11", "part": "Part 1", "title": "11. Catering Order for Department Seminar",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Morning! We need lunch boxes for forty professors attending Friday's climate symposium."},
            {"speaker": "B", "voice": "male", "text": "Forty boxes, sure. How many vegetarian boxes — ten?"},
            {"speaker": "A", "voice": "female", "text": "Ten... wait, let me check the RSVP sheet. Actually, eight asked for vegetarian and four asked for gluten-free, so twenty-eight standard."},
            {"speaker": "B", "voice": "male", "text": "Got it: 28 standard, 8 vegetarian, 4 gluten-free. Delivery to Science Building at twelve noon?"},
            {"speaker": "A", "voice": "female", "text": "Twelve noon, yes — oops, deliver to the Atrium Hall, not the third-floor lab, because the lift is slow."}
        ],
        "questions": [
            {"id": "l11q1", "q": "How many vegetarian lunch boxes are ordered?", "options": ["10", "8", "4"], "ans": "8", "exp": "'wait, let me check' updates 10 down to 8."},
            {"id": "l11q2", "q": "How many gluten-free boxes are needed?", "options": ["4", "8", "28"], "ans": "4", "exp": "Explicitly confirmed: 4 gluten-free."},
            {"id": "l11q3", "q": "Where should the driver drop off the food?", "options": ["Third-floor lab", "Atrium Hall", "Main car park"], "ans": "Atrium Hall", "exp": "'oops, deliver to...' switches location."}
        ]
    },
    {
        "id": "l12", "part": "Part 1", "title": "12. Electric Scooter Rental Safety Check",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Hi, can I hire an electric scooter for the whole weekend? Is it twenty-five pounds per day?"},
            {"speaker": "B", "voice": "female", "text": "Daily is twenty-five, yes, yet the weekend bundle from Friday five p.m. to Monday nine a.m. is only forty pounds total."},
            {"speaker": "A", "voice": "male", "text": "Forty pounds total — great! Do I need my passport as security?"},
            {"speaker": "B", "voice": "female", "text": "No need to leave a passport; we just verify a photo ID and place a fifty-pound refundable hold on a debit card — sorry, credit card only, not debit."},
            {"speaker": "A", "voice": "male", "text": "Good thing I brought my credit card! And is a helmet included?"},
            {"speaker": "B", "voice": "female", "text": "Always included free, plus a charger and lock."}
        ],
        "questions": [
            {"id": "l12q1", "q": "How much does the full weekend scooter bundle cost?", "options": ["£25", "£40", "£50"], "ans": "£40", "exp": "£25 is single-day; weekend bundle is £40 total."},
            {"id": "l12q2", "q": "How must the £50 refundable deposit hold be paid?", "options": ["Cash", "Debit card", "Credit card"], "ans": "Credit card", "exp": "'sorry, credit card only, not debit'."},
            {"id": "l12q3", "q": "What item is NOT needed for deposit?", "options": ["Photo ID verification", "Leaving a passport behind", "Credit card"], "ans": "Leaving a passport behind", "exp": "'No need to leave a passport'."}
        ]
    },
    {
        "id": "l13", "part": "Part 1", "title": "13. Weekend Coastal Birdwatching Boat Trip",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Harbour Cruises! Would you like the morning puffin tour at nine a.m.?"},
            {"speaker": "B", "voice": "male", "text": "Yes, for two adults! Wait — does the boat land on Puffin Island or just sail around it?"},
            {"speaker": "A", "voice": "female", "text": "Because it's nesting season, landing isn't allowed until August, so we cruise slowly within fifty metres of the cliffs."},
            {"speaker": "B", "voice": "male", "text": "That's fine. Do we pay at Pier 3?"},
            {"speaker": "A", "voice": "female", "text": "Oh, Pier 3 is for fishing trawlers — passenger boats board at Pier 1 right beside the lighthouse, and please wear windproof jackets."}
        ],
        "questions": [
            {"id": "l13q1", "q": "Will passengers walk on Puffin Island during this trip?", "options": ["Yes, for one hour", "No, due to nesting season", "Only with a guide"], "ans": "No, due to nesting season", "exp": "Landing is banned until August."},
            {"id": "l13q2", "q": "Where do passengers board the cruise?", "options": ["Pier 1", "Pier 3", "Pier 5"], "ans": "Pier 1", "exp": "Pier 3 is for fishing boats."},
            {"id": "l13q3", "q": "What clothing is recommended?", "options": ["Swimming gear", "Windproof jackets", "Hiking boots"], "ans": "Windproof jackets", "exp": "Explicitly advised by speaker A."}
        ]
    },
    {
        "id": "l14", "part": "Part 1", "title": "14. Home Broadband Installation Booking",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "FibreNet Support! Let's schedule your router installation. How about Tuesday between eight and twelve?"},
            {"speaker": "B", "voice": "female", "text": "Tuesday morning I have a dental visit — could we try Thursday afternoon between one and five?"},
            {"speaker": "A", "voice": "male", "text": "Thursday one to five is booked! Your address is 48 Oak Lane — oops, my screen says 84 Oak Lane?"},
            {"speaker": "B", "voice": "female", "text": "Good thing you checked — it's 48, four-eight Oak Lane, Flat 2B."},
            {"speaker": "A", "voice": "male", "text": "Corrected to 48! And the router activation fee is waived under your student promo, so zero installation cost."}
        ],
        "questions": [
            {"id": "l14q1", "q": "When will the technician visit?", "options": ["Tuesday 8-12", "Thursday 1-5", "Friday 9-1"], "ans": "Thursday 1-5", "exp": "Tuesday conflicted with dental visit."},
            {"id": "l14q2", "q": "What is the exact house number?", "options": ["84", "48", "28"], "ans": "48", "exp": "84 was a screen typo corrected by the customer."},
            {"id": "l14q3", "q": "What is the installation fee?", "options": ["£0 (waived)", "£25", "£48"], "ans": "£0 (waived)", "exp": "Student promo waives installation."}
        ]
    },
    {
        "id": "l15", "part": "Part 1", "title": "15. IELTS Exam Test-Day Registration Desk",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome to Test Centre 4! For tomorrow's Academic Speaking slot, should I arrive at ten a.m.?"},
            {"speaker": "B", "voice": "male", "text": "Your interview starts at ten, oh, hang on — candidates must check in thirty minutes early for ID scanning, so arrive at nine thirty."},
            {"speaker": "A", "voice": "female", "text": "Nine thirty sharp. Can I bring my digital watch and bottled water inside?"},
            {"speaker": "B", "voice": "male", "text": "Water in a clear bottle with the label removed is fine; however, ALL watches — even ordinary analogue ones — must stay in the locker room."},
            {"speaker": "A", "voice": "female", "text": "Got it, and I'll bring my national ID card? Oh, wait — I registered with my passport!"},
            {"speaker": "B", "voice": "male", "text": "Crucial catch! You MUST bring the exact passport used on your application form."}
        ],
        "questions": [
            {"id": "l15q1", "q": "What time must the candidate arrive for check-in?", "options": ["10:00 a.m.", "9:30 a.m.", "9:00 a.m."], "ans": "9:30 a.m.", "exp": "'oh, hang on' specifies arriving 30 minutes prior to 10:00."},
            {"id": "l15q2", "q": "What is allowed inside the exam room?", "options": ["Analogue watch", "Digital watch", "Clear water bottle without label"], "ans": "Clear water bottle without label", "exp": "All watches are banned."},
            {"id": "l15q3", "q": "Which ID document must she bring?", "options": ["National ID card", "Passport", "Student card"], "ans": "Passport", "exp": "Must match registration document."}
        ]
    },
    # PART 2 (16-27)
    {
        "id": "l16", "part": "Part 2", "title": "16. City Heritage Museum Tour Update",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome everyone to our afternoon tour! Normally we begin in the Victorian Sculpture Hall, however painters are restoring the ceiling there today, so we'll start in the Maritime Wing instead."},
            {"speaker": "B", "voice": "male", "text": "Excuse me, does the museum café still serve hot lunches after three p.m.?"},
            {"speaker": "A", "voice": "female", "text": "Oh, I'm afraid hot meals stop at two thirty; after three o'clock, the café offers only cold sandwiches, fruit, and coffee."},
            {"speaker": "B", "voice": "male", "text": "And can we take flash photographs of the ancient maps?"},
            {"speaker": "A", "voice": "female", "text": "Regular non-flash photos are welcome, yet flash photography is strictly forbidden to protect fragile ink."}
        ],
        "questions": [
            {"id": "l16q1", "q": "Where will today's tour begin?", "options": ["Sculpture Hall", "Maritime Wing", "Museum Café"], "ans": "Maritime Wing", "exp": "'however painters are restoring...' changes the normal start."},
            {"id": "l16q2", "q": "What food is available in the café after 3:00 p.m.?", "options": ["Hot lunches", "Cold sandwiches & fruit", "Closed"], "ans": "Cold sandwiches & fruit", "exp": "Hot meals stop at 2:30."},
            {"id": "l16q3", "q": "What photography rule applies to ancient maps?", "options": ["Flash allowed", "No photos at all", "Non-flash photos allowed"], "ans": "Non-flash photos allowed", "exp": "'yet' contrasts normal photos with banned flash."}
        ]
    },
    {
        "id": "l17", "part": "Part 2", "title": "17. Botanical Gardens Audio-Guide Orientation",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Welcome to Kew Valley Botanic Gardens! Before exploring the glasshouses, note that the Tropical Orchid Dome closes at four p.m. for misting — oh, sorry, on sunny days like today it stays open until four forty-five."},
            {"speaker": "A", "voice": "male", "text": "Free guided walks leave the fountain every hour on the half hour. If you brought a picnic, please avoid eating on the rose lawns; the cedar picnic terrace beside the lake has shaded tables."}
        ],
        "questions": [
            {"id": "l17q1", "q": "What time does the Orchid Dome close today?", "options": ["4:00 p.m.", "4:45 p.m.", "5:30 p.m."], "ans": "4:45 p.m.", "exp": "'oh, sorry' corrects closing time for sunny weather."},
            {"id": "l17q2", "q": "When do free guided walks depart?", "options": ["On the hour (2:00, 3:00)", "On the half hour (2:30, 3:30)", "Only at noon"], "ans": "On the half hour (2:30, 3:30)", "exp": "'every hour on the half hour'."},
            {"id": "l17q3", "q": "Where should visitors eat packed picnics?", "options": ["Rose lawns", "Inside glasshouses", "Cedar picnic terrace beside the lake"], "ans": "Cedar picnic terrace beside the lake", "exp": "Rose lawns are off-limits for food."}
        ]
    },
    {
        "id": "l18", "part": "Part 2", "title": "18. University Freshers' Orientation Briefing",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Hello new students! First, collect your smart ID card from the Registry Desk — wait, due to queue crowds, cards moved across the courtyard to the Sports Hall today."},
            {"speaker": "A", "voice": "female", "text": "Second, your IT password setup workshop runs twice: once at eleven for humanities and at two p.m. for engineering students."},
            {"speaker": "A", "voice": "female", "text": "Finally, the campus shuttle bus loops every fifteen minutes and is free all year, not just this week!"}
        ],
        "questions": [
            {"id": "l18q1", "q": "Where should new students collect ID cards today?", "options": ["Registry Desk", "Sports Hall", "Main Library"], "ans": "Sports Hall", "exp": "'wait, due to queue crowds' moves collection to Sports Hall."},
            {"id": "l18q2", "q": "When is the IT setup workshop for engineering majors?", "options": ["11:00 a.m.", "2:00 p.m.", "4:00 p.m."], "ans": "2:00 p.m.", "exp": "11:00 is humanities; 2:00 is engineering."},
            {"id": "l18q3", "q": "How long is the campus shuttle bus free?", "options": ["This week only", "First month", "All year"], "ans": "All year", "exp": "'free all year, not just this week'."}
        ]
    },
    {
        "id": "l19", "part": "Part 2", "title": "19. Greenway Bike-Share Scheme Launch",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Good morning commuters! Our city just installed forty docking stations for electric share-bikes. Most people think the first hour is free, yet actually the first thirty minutes of every trip are free, after which it costs ten pence per minute."},
            {"speaker": "A", "voice": "male", "text": "Initially, docks were concentrated solely near train stations; however, this month fifteen new docks opened outside university hostels and public parks."}
        ],
        "questions": [
            {"id": "l19q1", "q": "How many minutes are free per trip?", "options": ["60 minutes", "30 minutes", "10 minutes"], "ans": "30 minutes", "exp": "'yet actually' debunks the 1-hour assumption."},
            {"id": "l19q2", "q": "What does riding beyond the free window cost?", "options": ["10p per minute", "30p per minute", "£1 flat fee"], "ans": "10p per minute", "exp": "10 pence per minute after 30 minutes."},
            {"id": "l19q3", "q": "Where did the 15 newest docks open?", "options": ["Only train stations", "Airports", "University hostels and public parks"], "ans": "University hostels and public parks", "exp": "'however, this month' introduces new expansion."}
        ]
    },
    {
        "id": "l20", "part": "Part 2", "title": "20. Coastal Nature Reserve Visitor Rules",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Welcome to Saltmarsh Reserve! To protect ground-nesting seabirds, dogs must stay on short leads along the coastal path, and drones are prohibited year-round."},
            {"speaker": "A", "voice": "female", "text": "Our wooden observation hide overlooking the estuary was damaged in winter gales — good news though, repairs finished Friday, so it reopened this morning! Binoculars can be rented at the café for three pounds."}
        ],
        "questions": [
            {"id": "l20q1", "q": "What equipment is completely banned all year?", "options": ["Dogs on leads", "Drones", "Binoculars"], "ans": "Drones", "exp": "Drones are prohibited year-round."},
            {"id": "l20q2", "q": "What is the current status of the observation hide?", "options": ["Closed for repairs", "Reopened this morning", "Demolished"], "ans": "Reopened this morning", "exp": "Storm damage was repaired Friday."},
            {"id": "l20q3", "q": "How much does binocular rental cost?", "options": ["Free", "£3", "£5"], "ans": "£3", "exp": "£3 at the café."}
        ]
    },
    {
        "id": "l21", "part": "Part 2", "title": "21. Town Recycling Centre Policy Changes",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Important notice for Hillcrest residents: starting Monday, you no longer need to separate glass bottles from metal cans in the blue bin — our new optical scanner sorts them together."},
            {"speaker": "A", "voice": "male", "text": "However, soft plastic shopping bags still jam sorting rollers, so please drop soft plastics at supermarket collection boxes rather than putting them in kerbside bins."}
        ],
        "questions": [
            {"id": "l21q1", "q": "Which items can now go mixed together in the blue bin?", "options": ["Glass and soft plastic", "Glass bottles and metal cans", "Batteries and cardboard"], "ans": "Glass bottles and metal cans", "exp": "Optical scanner separates glass and metal."},
            {"id": "l21q2", "q": "Why are soft plastic bags excluded from kerbside bins?", "options": ["Too expensive", "They jam sorting rollers", "Not recyclable"], "ans": "They jam sorting rollers", "exp": "Mechanical hazard in the plant."},
            {"id": "l21q3", "q": "Where should residents take soft plastic bags?", "options": ["Blue bin", "Supermarket collection boxes", "Landfill skip"], "ans": "Supermarket collection boxes", "exp": "Drop off at supermarkets."}
        ]
    },
    {
        "id": "l22", "part": "Part 2", "title": "22. National Science Fair Map Walkthrough",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Once you pass the ticket desk, walk straight ahead into the Robotics Arena. To your left is the Space Dome — oops, sorry, check your map: Space Dome is on the right beside Renewable Energy!"},
            {"speaker": "A", "voice": "female", "text": "To your left is the Quiet Charging Lounge and First Aid. Live rocket demos run at eleven thirty and three p.m., though the afternoon slot fills fast."}
        ],
        "questions": [
            {"id": "l22q1", "q": "Where is the Space Dome located relative to the Robotics Arena?", "options": ["Straight ahead", "To the left", "To the right"], "ans": "To the right", "exp": "'oops, sorry' corrects left to right."},
            {"id": "l22q2", "q": "What is located on the left?", "options": ["Renewable Energy", "Quiet Charging Lounge & First Aid", "Ticket desk"], "ans": "Quiet Charging Lounge & First Aid", "exp": "Confirmed immediately after correction."},
            {"id": "l22q3", "q": "What time is the afternoon rocket demo?", "options": ["11:30 a.m.", "2:00 p.m.", "3:00 p.m."], "ans": "3:00 p.m.", "exp": "11:30 is morning; 3:00 is afternoon."}
        ]
    },
    {
        "id": "l23", "part": "Part 2", "title": "23. Campus Health & Wellbeing Week Radio Ad",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Student Wellbeing Week kicks off Monday! Every morning features free yoga on the South Lawn — unless it rains, in which case mats move inside Dance Studio 2."},
            {"speaker": "A", "voice": "male", "text": "On Wednesday afternoon, nutritionists will host a budget meal-prep demo. You don't need to pre-book for yoga, yet Wednesday's cooking demo has only thirty seats so grab a free ticket online."}
        ],
        "questions": [
            {"id": "l23q1", "q": "Where is yoga held if it rains?", "options": ["South Lawn", "Dance Studio 2", "Dining Hall"], "ans": "Dance Studio 2", "exp": "'unless it rains' gives indoor backup."},
            {"id": "l23q2", "q": "Which event requires reserving a free online ticket?", "options": ["Morning yoga", "Wednesday cooking demo", "Both events"], "ans": "Wednesday cooking demo", "exp": "Yoga needs no booking; cooking demo has 30 seats."},
            {"id": "l23q3", "q": "How many seats are available for the meal-prep demo?", "options": ["15", "30", "50"], "ans": "30", "exp": "'only thirty seats'."}
        ]
    },
    {
        "id": "l24", "part": "Part 2", "title": "24. Community Theatre Volunteer Ushers",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Thanks for joining our theatre usher team! Doors open forty-five minutes before curtain up, so ushers must sign in by six fifteen for a seven thirty show — wait, math check: forty-five minutes before seven thirty is six forty-five, though our briefing starts at six thirty!"},
            {"speaker": "A", "voice": "female", "text": "Please wear black trousers and white shirts; we supply the burgundy waistcoats and torches."}
        ],
        "questions": [
            {"id": "l24q1", "q": "What time must ushers attend the briefing?", "options": ["6:15 p.m.", "6:30 p.m.", "6:45 p.m."], "ans": "6:30 p.m.", "exp": "'wait, math check' clarifies briefing is 6:30 p.m."},
            {"id": "l24q2", "q": "When do public doors open for a 7:30 show?", "options": ["6:30 p.m.", "6:45 p.m.", "7:00 p.m."], "ans": "6:45 p.m.", "exp": "45 minutes before 7:30 = 6:45."},
            {"id": "l24q3", "q": "What clothing does the theatre provide?", "options": ["Black trousers", "White shirts", "Burgundy waistcoats"], "ans": "Burgundy waistcoats", "exp": "Ushers wear own trousers/shirts; theatre supplies waistcoats."}
        ]
    },
    {
        "id": "l25", "part": "Part 2", "title": "25. Historic Canal Boat Restoration Talk",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Good afternoon! When volunteers found the 1924 cargo barge sunk in Lock 7, engineers predicted five years to restore her hull. Surprisingly, oak planks were remarkably intact under the mud, so hull work finished in eighteen months!"},
            {"speaker": "A", "voice": "male", "text": "The biggest headache wasn't wood rot at all — it was sourcing authentic brass engine valves that hadn't been manufactured since 1950."}
        ],
        "questions": [
            {"id": "l25q1", "q": "How long did restoring the barge's hull actually take?", "options": ["5 years", "18 months", "Since 1950"], "ans": "18 months", "exp": "5 years was the initial prediction; mud preserved oak planks."},
            {"id": "l25q2", "q": "What caused the biggest difficulty in restoration?", "options": ["Rotting oak planks", "Raising the barge from Lock 7", "Finding authentic brass engine valves"], "ans": "Finding authentic brass engine valves", "exp": "'The biggest headache wasn't wood rot at all...'."},
            {"id": "l25q3", "q": "When was the original cargo barge built?", "options": ["1924", "1950", "1918"], "ans": "1924", "exp": "'1924 cargo barge'."}
        ]
    },
    {
        "id": "l26", "part": "Part 2", "title": "26. University Career Fair Prep Guide",
        "lines": [
            {"speaker": "A", "voice": "female", "text": "Before entering Tuesday's Career Fair, skip printing twenty paper CVs — nearly ninety percent of employers here scan QR codes linked to your digital profile."},
            {"speaker": "A", "voice": "female", "text": "Stop by Booth 4 first for a two-minute CV clinic! Oh, hang on, Booth 4 is now the Visa Advisory desk; the CV clinic moved upstairs to Room 202."}
        ],
        "questions": [
            {"id": "l26q1", "q": "How do most employers at the fair collect CVs?", "options": ["20 printed copies", "QR codes to digital profiles", "Postal mail"], "ans": "QR codes to digital profiles", "exp": "'skip printing... 90% scan QR codes'."},
            {"id": "l26q2", "q": "What is currently at Booth 4?", "options": ["CV clinic", "Visa Advisory desk", "Tech recruiters"], "ans": "Visa Advisory desk", "exp": "'Oh, hang on' swaps Booth 4's function."},
            {"id": "l26q3", "q": "Where is the CV clinic located now?", "options": ["Booth 4", "Room 202", "Main entrance"], "ans": "Room 202", "exp": "Moved upstairs to Room 202."}
        ]
    },
    {
        "id": "l27", "part": "Part 2", "title": "27. Municipal Noise & Curfew Regulations",
        "lines": [
            {"speaker": "A", "voice": "male", "text": "Council update for apartment tenants: construction drilling is permitted Monday to Friday from eight a.m. to six p.m. Many residents think weekend drilling is allowed from nine, yet Saturday hours run from ten a.m. to two p.m. only, and Sundays allow zero noisy machinery."},
            {"speaker": "A", "voice": "male", "text": "Noise complaints go to the Environmental Line on extension 411 — sorry, extension 414 after hours."}
        ],
        "questions": [
            {"id": "l27q1", "q": "What hours are allowed for drilling on Saturdays?", "options": ["8 a.m. - 6 p.m.", "9 a.m. - 5 p.m.", "10 a.m. - 2 p.m."], "ans": "10 a.m. - 2 p.m.", "exp": "'yet Saturday hours run from ten a.m. to two p.m. only'."},
            {"id": "l27q2", "q": "Are power drills permitted on Sundays?", "options": ["Yes, 10-2", "No (zero noisy machinery)", "Only indoors"], "ans": "No (zero noisy machinery)", "exp": "Sundays allow zero noisy machinery."},
            {"id": "l27q3", "q": "Which phone extension handles after-hours complaints?", "options": ["411", "414", "441"], "ans": "414", "exp": "'sorry, extension 414 after hours'."}
        ]
    }
]
