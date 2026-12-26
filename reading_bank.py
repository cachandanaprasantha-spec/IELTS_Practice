"""15 additional IELTS Academic reading passages (takes the curated set from 5 to 20)."""

READING_BANK_EXTRA = [
    {
        "id": "r_biochar",
        "title": "6. Biochar and Long-Term Carbon Storage",
        "passage": (
            "When organic matter such as crop residue is heated in the near-absence of oxygen, a process known as pyrolysis, it does not burn to ash but instead "
            "forms a stable, charcoal-like solid called biochar. Unlike ordinary compost, which releases its carbon back into the atmosphere within a few years, "
            "biochar locks carbon into a structure that can persist in soil for centuries. Farmers who incorporate it report improved water retention and a "
            "reduced need for synthetic fertiliser.\n\n"
            "Nevertheless, enthusiasm among policymakers has been tempered by questions of scale. Producing biochar in quantities large enough to influence the "
            "global carbon budget would require vast volumes of feedstock, and critics caution that diverting crop residue from fields may deprive soils of "
            "nutrients they would otherwise recover. Proponents counter that, provided only genuinely surplus biomass is used, biochar remains one of the few "
            "carbon-removal methods that is both low-technology and permanent."
        ),
        "questions": [
            {"id": "r6q1", "q": "True / False / Not Given: Biochar returns its carbon to the atmosphere faster than ordinary compost.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The passage states biochar locks carbon away for centuries, while compost releases it within a few years."},
            {"id": "r6q2", "q": "True / False / Not Given: Pyrolysis takes place with little or no oxygen present.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Pyrolysis is defined as heating organic matter 'in the near-absence of oxygen'."},
            {"id": "r6q3", "q": "True / False / Not Given: Biochar has been proven to outperform all other carbon-removal methods on cost.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "It is called low-technology and permanent, but no cost comparison against all other methods is made."},
            {"id": "r6q4", "q": "Complete (ONE WORD): Critics warn that removing crop ______ from fields may strip soils of nutrients.", "options": ["residue", "fertiliser", "water", "biomass"], "ans": "residue", "exp": "Matches 'diverting crop residue from fields may deprive soils of nutrients'."}
        ]
    },
    {
        "id": "r_nocturnal",
        "title": "7. Light Pollution and Nocturnal Pollinators",
        "passage": (
            "Discussion of pollinator decline usually centres on bees, which are active by day. Yet a substantial share of pollination is carried out after dark by "
            "moths and other nocturnal insects, and recent fieldwork suggests that these creatures are being disrupted by artificial light. Street lamps draw moths "
            "away from the flowers they would normally visit, and plants in brightly lit verges set measurably less fruit than those in darker locations nearby.\n\n"
            "Encouragingly, the remedy may be inexpensive. Because many nocturnal insects are far less sensitive to warm amber wavelengths than to the harsh blue-white "
            "light of modern LEDs, simply switching to warmer street lighting, or dimming lamps after midnight, appears to restore much of the lost visitation. Several "
            "municipalities in central Europe have begun trialling such schemes, though researchers stress that long-term monitoring will be needed before the benefits "
            "can be confirmed across different landscapes."
        ),
        "questions": [
            {"id": "r7q1", "q": "True / False / Not Given: All pollination is carried out by insects active during daylight.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The passage says a substantial share of pollination is done after dark by moths and other nocturnal insects."},
            {"id": "r7q2", "q": "True / False / Not Given: Plants beside brightly lit roads produced less fruit than those in darker spots.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Matches 'plants in brightly lit verges set measurably less fruit than those in darker locations'."},
            {"id": "r7q3", "q": "Reference: What does 'these creatures' in paragraph 1 refer to?", "options": ["bees", "moths and other nocturnal insects", "street lamps", "flowers"], "ans": "moths and other nocturnal insects", "exp": "'These creatures' refers back to the nocturnal pollinators just introduced."},
            {"id": "r7q4", "q": "Complete (ONE WORD): Switching to warmer ______ lighting appears to restore insect visitation.", "options": ["amber", "blue", "bright", "daylight"], "ans": "amber", "exp": "Nocturnal insects are less sensitive to warm amber wavelengths."}
        ]
    },
    {
        "id": "r_roman_concrete",
        "title": "8. The Durability of Roman Concrete",
        "passage": (
            "Many Roman harbour structures have survived two thousand years of battering by seawater, whereas modern marine concrete often begins to crumble within "
            "decades. For a long time the Roman recipe, which combined volcanic ash with lime and seawater, was admired but not fully understood. Analysis of core "
            "samples has now revealed that the ancient material was not inert: seawater percolating through tiny cracks reacted with the volcanic ash to grow new "
            "interlocking crystals, effectively healing the damage from within.\n\n"
            "This finding overturns a basic assumption of modern engineering, which treats any chemical reaction inside concrete as a threat to its integrity. "
            "Researchers are cautious, however, about declaring that Roman methods should simply be revived. The volcanic ash the Romans relied upon is not available "
            "everywhere, and modern construction demands concrete that hardens in days rather than curing slowly over years. The more realistic prize is to design "
            "new blends that imitate the self-healing chemistry while meeting contemporary deadlines."
        ),
        "questions": [
            {"id": "r8q1", "q": "True / False / Not Given: Modern marine concrete typically lasts longer than Roman harbour structures.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Roman structures survived two thousand years, while modern concrete crumbles within decades."},
            {"id": "r8q2", "q": "True / False / Not Given: Seawater reacting with the Roman material helped repair cracks over time.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Seawater reacted with volcanic ash to grow crystals, 'effectively healing the damage from within'."},
            {"id": "r8q3", "q": "True / False / Not Given: The volcanic ash used by the Romans can be sourced in every region today.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The passage states the ash 'is not available everywhere'."},
            {"id": "r8q4", "q": "Which statement best captures the researchers' view on reviving Roman methods?", "options": ["They should be copied exactly.", "They should be abandoned as useless.", "Their chemistry should inspire new blends suited to modern needs.", "They only work in freshwater."], "ans": "Their chemistry should inspire new blends suited to modern needs.", "exp": "The 'more realistic prize' is new blends that imitate the self-healing chemistry while meeting deadlines."}
        ]
    },
    {
        "id": "r_sleep",
        "title": "9. Sleep and the Consolidation of Memory",
        "passage": (
            "It was once widely believed that sleep was simply a period of rest during which the brain fell idle. Research over the past three decades has "
            "comprehensively dismantled this view. Far from being inactive, the sleeping brain replays and reorganises the experiences of the preceding day, "
            "transferring fragile new memories from temporary storage in the hippocampus to more durable networks in the cortex. Volunteers deprived of sleep after "
            "learning a task consistently perform worse than those allowed to sleep, even when both groups are tested after the same interval.\n\n"
            "Different stages of sleep appear to serve different functions. Slow-wave sleep, which dominates the early night, is strongly associated with the "
            "consolidation of factual knowledge, whereas the rapid-eye-movement phases that lengthen towards morning seem more important for procedural skills and "
            "emotional regulation. This division helps explain why a night cut short at either end may impair quite different kinds of learning."
        ),
        "questions": [
            {"id": "r9q1", "q": "True / False / Not Given: The brain remains largely inactive during sleep.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The passage says research has dismantled this view; the sleeping brain replays and reorganises experience."},
            {"id": "r9q2", "q": "True / False / Not Given: Sleep-deprived learners performed worse than those who slept, tested after the same interval.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Matches the finding that deprived volunteers 'consistently perform worse'."},
            {"id": "r9q3", "q": "Complete (ONE WORD): New memories move from the hippocampus to the ______ during sleep.", "options": ["cortex", "retina", "spine", "stomach"], "ans": "cortex", "exp": "Memories transfer 'to more durable networks in the cortex'."},
            {"id": "r9q4", "q": "True / False / Not Given: REM sleep is linked more to procedural skills than to factual recall.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "REM phases 'seem more important for procedural skills and emotional regulation'."}
        ]
    },
    {
        "id": "r_cacao",
        "title": "10. The Uncertain Future of Cacao",
        "passage": (
            "Chocolate begins as the seed of the cacao tree, a species that is notoriously fussy about where it will grow. It thrives only within a narrow band of "
            "latitudes near the equator, in humid lowland forests with stable temperatures and reliable rainfall. This dependence makes the crop acutely exposed to "
            "a warming climate, and several studies project that large areas currently suited to cacao will become marginal within a few decades as dry seasons "
            "lengthen.\n\n"
            "Growers are responding on two fronts. Some are moving cultivation to higher, cooler ground, though suitable land is limited and often already forested. "
            "Others are pinning their hopes on breeding programmes that cross commercial varieties with hardier wild relatives, aiming for trees that tolerate heat "
            "and drought without sacrificing flavour. Neither route offers a quick fix: a newly planted cacao tree takes several years to bear fruit, so decisions "
            "taken today will shape supply well into the future."
        ),
        "questions": [
            {"id": "r10q1", "q": "True / False / Not Given: Cacao can be grown successfully across a wide range of climates.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The tree thrives 'only within a narrow band of latitudes' with specific conditions."},
            {"id": "r10q2", "q": "True / False / Not Given: Moving cacao to higher ground is limited by a shortage of suitable land.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Suitable higher land 'is limited and often already forested'."},
            {"id": "r10q3", "q": "True / False / Not Given: Breeding programmes have already produced trees fully immune to drought.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "NOT GIVEN", "exp": "The passage says growers are 'aiming for' such trees; it does not state the goal has been achieved."},
            {"id": "r10q4", "q": "Why does the passage say 'Neither route offers a quick fix'?", "options": ["Because cacao cannot be bred", "Because new trees take years to bear fruit", "Because higher ground is warmer", "Because flavour is unimportant"], "ans": "Because new trees take years to bear fruit", "exp": "A newly planted tree 'takes several years to bear fruit'."}
        ]
    },
    {
        "id": "r_citizen_science",
        "title": "11. Citizen Science and Data Quality",
        "passage": (
            "Projects that recruit members of the public to gather scientific data, often grouped under the label 'citizen science', have expanded rapidly with the "
            "spread of smartphones. Volunteers now log bird sightings, photograph wildflowers and measure water clarity on a scale no professional team could match. "
            "The appeal is obvious: a dispersed network of observers can cover far more ground, and far more often, than a handful of specialists.\n\n"
            "Sceptics have long worried that amateur data must be unreliable, but the evidence is more nuanced. Errors by individual contributors are real, yet they "
            "tend to be random rather than systematic, and the sheer volume of observations allows statistical methods to filter out much of the noise. Well-designed "
            "projects reduce error further by providing clear protocols and by flagging improbable records for expert review. The conclusion emerging from the field "
            "is not that citizen data are flawless, but that, handled carefully, they can be fit for serious research."
        ),
        "questions": [
            {"id": "r11q1", "q": "True / False / Not Given: Citizen science has grown partly because smartphones are now widespread.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "The field 'expanded rapidly with the spread of smartphones'."},
            {"id": "r11q2", "q": "True / False / Not Given: The passage says errors by volunteers are usually systematic rather than random.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "It states errors 'tend to be random rather than systematic'."},
            {"id": "r11q3", "q": "Complete (ONE WORD): Improbable records are flagged for ______ review in well-designed projects.", "options": ["expert", "public", "random", "amateur"], "ans": "expert", "exp": "Projects flag 'improbable records for expert review'."},
            {"id": "r11q4", "q": "Which best states the conclusion of the final paragraph?", "options": ["Citizen data are flawless.", "Citizen data are worthless.", "Citizen data, handled carefully, can be fit for serious research.", "Only professionals can gather data."], "ans": "Citizen data, handled carefully, can be fit for serious research.", "exp": "This paraphrases the final sentence directly."}
        ]
    },
    {
        "id": "r_saffron",
        "title": "12. Why Saffron Remains So Expensive",
        "passage": (
            "Gram for gram, saffron is among the most costly agricultural products in the world, and the reason lies almost entirely in how it is harvested. The spice "
            "consists of the three slender crimson stigmas found inside each flower of a particular autumn-flowering crocus. The flowers open for only a short window, "
            "must be picked by hand at dawn before the heat wilts them, and each must then be opened individually so that the stigmas can be removed with the fingertips.\n\n"
            "Because roughly one hundred and fifty flowers are needed to yield a single gram of dried saffron, the crop is extraordinarily labour-intensive, and attempts "
            "to mechanise the process have repeatedly failed: machines bruise the delicate stigmas and cannot distinguish them from the surrounding petals. As a result, "
            "production remains concentrated in regions where skilled seasonal labour is available and relatively affordable, and the price has stayed stubbornly high "
            "even as other spices have become cheap commodities."
        ),
        "questions": [
            {"id": "r12q1", "q": "True / False / Not Given: The high price of saffron is explained mainly by its harvesting method.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "The reason 'lies almost entirely in how it is harvested'."},
            {"id": "r12q2", "q": "True / False / Not Given: Machines have successfully replaced hand-picking of saffron stigmas.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Attempts to mechanise 'have repeatedly failed'."},
            {"id": "r12q3", "q": "Complete (A NUMBER): About ______ flowers are needed for one gram of dried saffron.", "options": ["150", "15", "1,500", "50"], "ans": "150", "exp": "'Roughly one hundred and fifty flowers' per gram."},
            {"id": "r12q4", "q": "True / False / Not Given: Saffron flowers must be picked in the late afternoon.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "They 'must be picked by hand at dawn'."}
        ]
    },
    {
        "id": "r_fire_ecology",
        "title": "13. Fire as an Ecological Tool",
        "passage": (
            "For much of the twentieth century, forest management in many countries was built on a simple principle: suppress every fire as quickly as possible. The "
            "policy was well intentioned, but it has had unintended consequences. In ecosystems that evolved with regular low-intensity fires, decades of suppression "
            "have allowed dead wood and dense undergrowth to accumulate, so that when a fire eventually does take hold, it burns far hotter and more destructively than "
            "it would have done naturally.\n\n"
            "Ecologists now argue that some fire is not merely tolerable but necessary. Certain pine species, for instance, hold their seeds in cones sealed with resin "
            "that melts only in the heat of a blaze, so that the next generation germinates in the cleared, ash-enriched ground. Managed burning, carried out "
            "deliberately under safe conditions, can reduce the fuel load and mimic this natural cycle. Persuading the public to accept intentional fire, however, "
            "remains a formidable obstacle wherever homes now border the forest."
        ),
        "questions": [
            {"id": "r13q1", "q": "True / False / Not Given: Decades of fire suppression allowed fuel to build up in some forests.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Suppression let 'dead wood and dense undergrowth accumulate'."},
            {"id": "r13q2", "q": "True / False / Not Given: Fire suppression made later fires milder than natural ones.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Fires burn 'far hotter and more destructively than naturally' after suppression."},
            {"id": "r13q3", "q": "Complete (ONE WORD): Some pine cones are sealed with ______ that melts only in a fire.", "options": ["resin", "ash", "wax", "sap"], "ans": "resin", "exp": "Seeds are held in cones 'sealed with resin that melts only in the heat'."},
            {"id": "r13q4", "q": "According to the passage, what is the main obstacle to managed burning?", "options": ["Lack of pine trees", "Public acceptance where homes border forests", "Too much rainfall", "Shortage of ash"], "ans": "Public acceptance where homes border forests", "exp": "Persuading the public 'remains a formidable obstacle wherever homes now border the forest'."}
        ]
    },
    {
        "id": "r_standardisation",
        "title": "14. The Hidden Power of Standardisation",
        "passage": (
            "The shipping container is often cited as one of the most transformative inventions of the twentieth century, yet its genius lies not in any sophisticated "
            "technology but in agreement. A steel box is a simple object; what made it revolutionary was the decision, reached after years of commercial wrangling, that "
            "every box should share the same dimensions and corner fittings. Only once a container could be lifted by any crane, stacked on any ship and locked onto any "
            "lorry anywhere in the world did the full gains in efficiency appear.\n\n"
            "This story illustrates a pattern that recurs throughout industrial history. Standards for screw threads, railway gauges and electrical plugs each unlocked "
            "enormous value, but each also required rival firms and nations to surrender a measure of independence. The economic benefit of a common standard is clear in "
            "hindsight; at the time, the negotiations are frequently slow and contentious, because the party whose own design is not chosen must bear the cost of switching."
        ),
        "questions": [
            {"id": "r14q1", "q": "True / False / Not Given: The shipping container's impact came mainly from advanced technology.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Its genius 'lies not in any sophisticated technology but in agreement'."},
            {"id": "r14q2", "q": "Complete (ONE WORD): The containers became revolutionary once every box shared the same ______.", "options": ["dimensions", "colour", "weight", "price"], "ans": "dimensions", "exp": "Agreement that 'every box should share the same dimensions and corner fittings'."},
            {"id": "r14q3", "q": "True / False / Not Given: Standardisation negotiations are often quick and uncontroversial.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Negotiations are 'frequently slow and contentious'."},
            {"id": "r14q4", "q": "Why is the party whose design is rejected disadvantaged?", "options": ["It must bear the cost of switching.", "It loses its customers entirely.", "It cannot use containers.", "It must pay a fine."], "ans": "It must bear the cost of switching.", "exp": "That party 'must bear the cost of switching' to the chosen standard."}
        ]
    },
    {
        "id": "r_antibiotic_soil",
        "title": "15. Searching the Soil for New Antibiotics",
        "passage": (
            "The great majority of antibiotics in clinical use were originally derived from soil-dwelling microbes, which produce these compounds to compete with their "
            "neighbours. For decades, though, the pipeline of new drugs slowed almost to a halt, in part because the same easily cultured organisms were being "
            "rediscovered again and again. The overwhelming majority of soil bacteria simply refuse to grow under standard laboratory conditions, and so their chemical "
            "arsenals went unexamined.\n\n"
            "A recent advance has begun to change this. By sealing individual bacterial cells inside tiny chambers and burying them back in their native soil, researchers "
            "can coax previously 'uncultivable' species to grow in something close to their natural environment. Screening the resulting cultures has already yielded "
            "candidate compounds effective against resistant strains. The approach is no panacea, since turning a promising molecule into an approved medicine takes "
            "many years, but it has reopened a source that many had written off as exhausted."
        ),
        "questions": [
            {"id": "r15q1", "q": "True / False / Not Given: Most clinically used antibiotics originally came from soil microbes.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "'The great majority of antibiotics in clinical use were originally derived from soil-dwelling microbes'."},
            {"id": "r15q2", "q": "True / False / Not Given: Most soil bacteria grow readily under standard laboratory conditions.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "'The overwhelming majority of soil bacteria simply refuse to grow' in standard conditions."},
            {"id": "r15q3", "q": "Complete (ONE WORD): The new method grows cells inside tiny chambers buried in their native ______.", "options": ["soil", "water", "glass", "agar"], "ans": "soil", "exp": "Cells are sealed in chambers and buried 'back in their native soil'."},
            {"id": "r15q4", "q": "Why does the passage say the approach 'is no panacea'?", "options": ["Because the compounds are toxic", "Because turning a molecule into an approved medicine takes many years", "Because soil has been exhausted", "Because bacteria cannot be sealed"], "ans": "Because turning a molecule into an approved medicine takes many years", "exp": "Drug approval 'takes many years', so it is not an instant cure for the shortage."}
        ]
    },
    {
        "id": "r_tulip",
        "title": "16. The First Speculative Bubble",
        "passage": (
            "In the Dutch Republic of the 1630s, the tulip, a flower only recently introduced from the eastern Mediterranean, became the object of a buying frenzy that "
            "is often described as the first recorded speculative bubble. The most prized bulbs produced vividly streaked petals, an effect now known to have been caused "
            "by a virus, and their rarity drove prices to astonishing heights. Contracts changed hands many times over before any bulb was lifted from the ground, with "
            "buyers wagering that they could sell on at a profit to someone else.\n\n"
            "When confidence finally evaporated in early 1637, prices collapsed within weeks, leaving those holding contracts at the peak with heavy paper losses. "
            "Historians continue to debate how much real economic damage followed; some argue the episode was confined to a small circle of traders and did little harm "
            "to the wider economy. What is less disputed is the enduring lesson it offers about markets in which an asset is bought not for its own use but purely in "
            "the expectation that its price will keep rising."
        ),
        "questions": [
            {"id": "r16q1", "q": "True / False / Not Given: The streaked petals of prized tulips were caused by a virus.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "The effect is 'now known to have been caused by a virus'."},
            {"id": "r16q2", "q": "True / False / Not Given: Historians fully agree on how much economic damage the collapse caused.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Historians 'continue to debate how much real economic damage followed'."},
            {"id": "r16q3", "q": "True / False / Not Given: Tulip contracts were often resold before the bulbs were dug up.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "'Contracts changed hands many times over before any bulb was lifted from the ground'."},
            {"id": "r16q4", "q": "What enduring lesson does the passage draw from the episode?", "options": ["Tulips are bad investments", "The danger of buying an asset purely because its price is expected to rise", "Viruses ruin flowers", "The Dutch economy was weak"], "ans": "The danger of buying an asset purely because its price is expected to rise", "exp": "The 'enduring lesson' concerns assets bought only in the expectation of rising prices."}
        ]
    },
    {
        "id": "r_birdsong",
        "title": "17. How Young Birds Learn to Sing",
        "passage": (
            "The songs of many birds are not entirely innate but must be learned, and the process bears a striking resemblance to the way human infants acquire speech. "
            "A young songbird first listens to adults of its own species during a sensitive period early in life, forming a kind of internal template. Only later does it "
            "begin to vocalise, at first producing a rambling, variable 'subsong' that is gradually refined, through constant practice and self-correction, until it "
            "matches the remembered model.\n\n"
            "Experiments have shown how fragile this sequence can be. A bird raised in isolation, with no adult tutor to hear, develops only an abnormal song, and one "
            "deafened before it can practise never produces normal song at all, even though it heard adults earlier. These findings demonstrate that the bird relies on "
            "hearing its own voice to match it against the stored template. The parallel with human language, in which both exposure and feedback are essential, has made "
            "the songbird a favourite subject for researchers studying how brains learn complex sequences."
        ),
        "questions": [
            {"id": "r17q1", "q": "True / False / Not Given: Birdsong in these species is entirely innate and needs no learning.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Their songs 'must be learned', not entirely innate."},
            {"id": "r17q2", "q": "Complete (ONE WORD): The young bird's early rambling vocalisation is called ______.", "options": ["subsong", "template", "birdcall", "echo"], "ans": "subsong", "exp": "It first produces 'a rambling, variable subsong'."},
            {"id": "r17q3", "q": "True / False / Not Given: A bird deafened before practising still develops normal song.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "One deafened before practice 'never produces normal song at all'."},
            {"id": "r17q4", "q": "Why has the songbird become a favourite research subject?", "options": ["Its song is loud", "Its learning parallels human language, needing exposure and feedback", "It cannot be deafened", "It sings only at night"], "ans": "Its learning parallels human language, needing exposure and feedback", "exp": "The parallel with human language makes it a favourite for studying how brains learn sequences."}
        ]
    },
    {
        "id": "r_jevons",
        "title": "18. When Efficiency Increases Consumption",
        "passage": (
            "It seems self-evident that making a technology more efficient should reduce the resources it consumes. Yet economists have long recognised a counter-"
            "intuitive effect, first described in the nineteenth century, whereby improvements in efficiency can sometimes increase total consumption. The logic is that "
            "a more efficient device is cheaper to run, which encourages people to use it more, and the extra use can outweigh the saving per use.\n\n"
            "The strength of this 'rebound' varies greatly. For a household appliance such as a refrigerator, the effect is usually small: people do not buy many more "
            "fridges simply because each one is cheaper to power. For other technologies, particularly those that open up entirely new uses, the rebound can be large. "
            "The practical implication is not that efficiency is pointless, which would be a serious misreading, but that efficiency gains alone cannot be relied upon to "
            "cut total consumption; they generally need to be paired with pricing or policy that discourages the additional demand they unleash."
        ),
        "questions": [
            {"id": "r18q1", "q": "True / False / Not Given: Greater efficiency always reduces the total resources a technology consumes.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "The passage describes how efficiency 'can sometimes increase total consumption'."},
            {"id": "r18q2", "q": "True / False / Not Given: The rebound effect was first described in the nineteenth century.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "The effect was 'first described in the nineteenth century'."},
            {"id": "r18q3", "q": "True / False / Not Given: For refrigerators, the rebound effect is usually large.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "For a fridge 'the effect is usually small'."},
            {"id": "r18q4", "q": "What does the passage warn would be 'a serious misreading'?", "options": ["Concluding that efficiency is pointless", "Believing fridges are cheap", "Trusting economists", "Ignoring the nineteenth century"], "ans": "Concluding that efficiency is pointless", "exp": "The implication is not that efficiency is pointless, 'which would be a serious misreading'."}
        ]
    },
    {
        "id": "r_mangrove",
        "title": "19. Mangroves as Coastal Defences",
        "passage": (
            "Mangrove forests, which grow in the brackish water where rivers meet the sea, were for a long time regarded as little more than muddy wasteland, and vast "
            "tracts were cleared for shrimp farming and coastal development. A reassessment is now under way. Their dense, tangled roots dissipate the energy of incoming "
            "waves and bind the sediment, so that a healthy mangrove belt can reduce the height of a storm surge before it reaches inhabited land, sheltering communities "
            "that would otherwise bear the full force of the sea.\n\n"
            "The forests offer further benefits that are only now being quantified. They store carbon in their waterlogged soils at rates far exceeding those of most "
            "land forests, and they serve as nurseries for fish on which coastal fisheries depend. Several governments have accordingly shifted from clearing mangroves "
            "to restoring them, though replanting is not straightforward: seedlings must be matched carefully to local conditions, and a restored forest may take many "
            "years to deliver the protection that an undisturbed one provides."
        ),
        "questions": [
            {"id": "r19q1", "q": "True / False / Not Given: Mangroves were once cleared for shrimp farming and development.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "'Vast tracts were cleared for shrimp farming and coastal development'."},
            {"id": "r19q2", "q": "True / False / Not Given: Mangrove soils store carbon more slowly than most land forests.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "They store carbon 'at rates far exceeding those of most land forests'."},
            {"id": "r19q3", "q": "Complete (ONE WORD): Mangrove roots dissipate wave energy and bind the ______.", "options": ["sediment", "carbon", "fish", "salt"], "ans": "sediment", "exp": "The roots 'dissipate the energy of incoming waves and bind the sediment'."},
            {"id": "r19q4", "q": "True / False / Not Given: A newly restored mangrove protects the coast immediately.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "A restored forest 'may take many years to deliver the protection' of an undisturbed one."}
        ]
    },
    {
        "id": "r_loanwords",
        "title": "20. What Loanwords Reveal About History",
        "passage": (
            "Languages rarely develop in isolation, and the words one language borrows from another form a kind of fossil record of past contact. When speakers of one "
            "community adopt a word from another, they usually do so because the word names something new to them, so the direction of borrowing tends to follow the "
            "direction in which goods, techniques or institutions once travelled. A cluster of borrowed terms relating to seafaring, for instance, can indicate which "
            "neighbours were the dominant maritime power at a given period.\n\n"
            "Interpreting this record demands caution. A word may be borrowed and later fall out of use, leaving no trace, and borrowings can be passed along a chain of "
            "languages so that the immediate source is not the ultimate origin. Even so, when the linguistic evidence is read alongside archaeology and written records, "
            "loanwords can corroborate or occasionally challenge the historical picture drawn from other sources, offering a perspective that material remains alone "
            "cannot supply."
        ),
        "questions": [
            {"id": "r20q1", "q": "True / False / Not Given: Borrowed words can act as evidence of past contact between communities.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "TRUE", "exp": "Loanwords 'form a kind of fossil record of past contact'."},
            {"id": "r20q2", "q": "True / False / Not Given: A word's immediate source is always its ultimate origin.", "options": ["TRUE", "FALSE", "NOT GIVEN"], "ans": "FALSE", "exp": "Borrowings can pass along a chain 'so that the immediate source is not the ultimate origin'."},
            {"id": "r20q3", "q": "Complete (ONE WORD): Seafaring loanwords can show which neighbour was the dominant ______ power.", "options": ["maritime", "military", "economic", "colonial"], "ans": "maritime", "exp": "Such terms can indicate the dominant 'maritime power at a given period'."},
            {"id": "r20q4", "q": "According to the passage, loanword evidence is most reliable when read alongside what?", "options": ["Modern dictionaries", "Archaeology and written records", "Popular opinion", "Nothing else is needed"], "ans": "Archaeology and written records", "exp": "It is read 'alongside archaeology and written records' to corroborate the historical picture."}
        ]
    }
]
