"""Builds the LAWCET 90-day plan files (Markdown + one HTML page).

Run:  python3 lawcet/build.py
Outputs: lawcet/LAWCET_90_Day_Plan.md, lawcet/Day01.md, lawcet/Day01_Answer_Key.md,
         lawcet/Progress_Tracker.md, lawcet/site/index.html
"""
import datetime as dt
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START = dt.date(2026, 12, 29)
WEEKDAY_H, WEEKEND_H = 2, 4  # assumed hours; change here and rebuild

# ---------------------------------------------------------------- timetable
# (topic, learning objective, kind)  kind: learn | week | milestone | revise | mock | final
P = []
def add(t, o, k="learn"): P.append((t, o, k))

# Week 1 - Constitution I
add("Exam pattern + Making of the Constitution & the Preamble", "Know the LAWCET pattern; recall Constituent Assembly facts, sources of the Constitution and every word of the Preamble")
add("Salient features; Union & its territory (Art 1-4); Citizenship (Art 5-11)", "Explain federal/unitary features, how new states are formed and modes of acquiring/losing citizenship")
add("Fundamental Rights I: 'State' (Art 12), Art 13, Right to Equality (Art 14-18)", "Apply reasonable classification, equality of opportunity and reservation principles")
add("Fundamental Rights II: Art 19-22 (freedoms, Art 21, arrest safeguards)", "Distinguish the six freedoms, their restrictions and the expanding scope of Art 21")
add("Fundamental Rights III: Art 23-35 and the five writs", "Identify rights against exploitation, religious/cultural rights and when each writ lies")
add("Directive Principles (Part IV) & Fundamental Duties (Part IVA)", "Classify DPSPs, state their link with FRs (Minerva Mills) and list the 11 duties")
add("WEEK 1 REVIEW + cumulative test (Days 1-6)", "Consolidate Constitution I; sort topics into Strong / Needs Revision / Weak", "week")
# Week 2 - Constitution II
add("Union Executive: President & Vice-President", "Recall election, powers, ordinance, pardon (Art 72) and impeachment")
add("PM, Council of Ministers, Attorney General, CAG", "Explain collective responsibility and roles of constitutional functionaries")
add("Parliament: structure, sessions, bills, budget, privileges", "Trace how a bill becomes law; money vs financial bills; joint sitting")
add("Judiciary: Supreme Court & High Courts, judicial review, PIL", "Know jurisdictions, appointment (collegium) and removal of judges")
add("State executive & legislature; Centre-State relations; Schedules", "Explain Governor's role, the three Lists and Art 356 limits (S.R. Bommai)")
add("Emergency, Amendment (Art 368), Basic Structure, constitutional bodies, local government", "Link major amendments and landmark cases; know ECI, UPSC, Finance Commission, 73rd/74th Amendments")
add("WEEK 2 REVIEW + cumulative test (Days 8-13)", "Consolidate Constitution II", "week")
# Week 3 - Legal aptitude: maxims, torts, contracts
add("Legal maxims & legal terminology", "Translate and apply 60+ high-frequency maxims and legal terms")
add("Law of Torts I: general principles & defences", "Use injuria sine damno, damnum sine injuria, volenti, necessity, act of God")
add("Law of Torts II: negligence, strict & absolute liability, vicarious liability, nuisance, defamation", "Solve principle-fact problems in torts")
add("Indian Contract Act I: offer, acceptance, consideration, capacity", "Decide whether a valid contract exists on given facts")
add("Indian Contract Act II: free consent, void/voidable, quasi-contracts, breach, special contracts", "Apply remedies; distinguish indemnity, guarantee, bailment, agency")
add("Legal reasoning lab: principle-fact questions (torts + contracts)", "Answer strictly from the given principle, not from outside knowledge")
add("WEEK 3 REVIEW + cumulative test (Days 15-20)", "Consolidate legal aptitude I", "week")
# Week 4 - Criminal, family, property, jurisprudence
add("Bharatiya Nyaya Sanhita 2023 I: general principles & general exceptions", "Map IPC to BNS; apply private defence, mistake, insanity, intoxication")
add("BNS II: offences against body & property", "Distinguish culpable homicide/murder, theft/extortion/robbery/dacoity, cheating")
add("BNSS 2023 & Bharatiya Sakshya Adhiniyam 2023 basics", "Know FIR, arrest, bail, cognizable offences, confession, dying declaration")
add("Family law: Hindu, Muslim & special marriage laws; adoption; succession basics", "Recall conditions of valid marriage, divorce grounds and key cases")
add("Property law: Transfer of Property Act basics; easements; limitation", "Distinguish sale, mortgage, lease, gift, actionable claims")
add("Jurisprudence: sources, schools, rights & duties, ownership, possession", "Name jurists and their theories; classify rights")
add("WEEK 4 REVIEW + cumulative test (Days 22-27)", "Consolidate legal aptitude II", "week")
add("Landmark judgments & legal GK", "Link 50 landmark cases with their principle and year")
add("MILESTONE: Monthly Exam (Days 1-29)", "Full 120-question, 90-minute paper + 25-question core section; diagnose weak areas", "milestone")
# Week 5 - Static GK
add("Ancient & medieval Indian history", "Recall dynasties, rulers, art & literature (incl. Andhra/Telangana dynasties)")
add("Modern Indian history & the freedom movement", "Sequence events 1757-1947, Acts, sessions and leaders")
add("Indian & world geography; Andhra Pradesh & Telangana geography", "Know rivers, physiography, climate, resources and state facts")
add("Indian economy: basics, budget, banking, RBI, taxation", "Explain GDP, inflation, monetary policy tools, GST")
add("WEEK 5 REVIEW + cumulative test (Days 29, 31-34)", "Consolidate static GK I", "week")
add("General science in everyday life", "Answer common physics, chemistry, biology and health questions")
add("Static GK: organisations, books & authors, important days, firsts", "Build quick-recall lists")
# Week 6 - Mental ability
add("Reasoning I: number & letter series, analogies, odd one out", "Spot patterns in under 40 seconds a question")
add("Reasoning II: coding-decoding, blood relations", "Use family-tree and substitution methods")
add("Reasoning III: directions, ranking, seating arrangement", "Draw quick diagrams for arrangement problems")
add("Reasoning IV: syllogisms, statements-assumptions/conclusions", "Use Venn diagrams; separate fact from inference")
add("WEEK 6 REVIEW + cumulative test (Days 36-41)", "Consolidate GK II + reasoning", "week")
add("Arithmetic I: percentages, ratio, averages, profit & loss", "Solve with shortcuts and approximation")
add("Arithmetic II: time & work, speed-distance, SI/CI, clocks & calendars", "Apply standard formulas accurately")
# Week 7 - Current affairs
add("Current affairs: national, Jan-Jun 2026", "Record events, laws, judgments, schemes")
add("Current affairs: national, Jul 2026 onwards", "Keep a running list up to the exam month")
add("International affairs: summits, organisations, treaties", "Know host cities, heads and themes")
add("Andhra Pradesh & Telangana affairs, state schemes", "Recall state-level appointments, schemes and budgets")
add("WEEK 7 REVIEW + cumulative test (Days 43-48)", "Consolidate arithmetic + current affairs I", "week")
add("Sports, awards, appointments, science & technology", "Build tables of winners, venues and office-holders")
add("Government schemes, reports & indices", "Link scheme to ministry, launch year and aim")
# Week 8 - Special laws & reasoning
add("Consumer Protection Act 2019; RTI Act 2005", "Know fora, pecuniary limits, timelines and exemptions")
add("Environmental law; IT Act 2000; Digital Personal Data Protection Act 2023", "Recall key provisions, authorities and landmark environment cases")
add("Human rights; women & child protection laws; labour codes", "Know NHRC, POCSO, DV Act and the four labour codes")
add("International law, the UN and the ICJ", "Recall UN organs, ICJ composition and treaty basics")
add("WEEK 8 REVIEW + cumulative test (Days 50-55)", "Consolidate special laws", "week")
add("Advanced legal reasoning: mixed principle-fact sets", "Increase speed and accuracy on application questions")
add("Reading comprehension & critical reasoning on legal passages", "Find the main point, assumption and inference")
add("Constitution rapid recall: articles, parts, schedules, amendments", "Recall 100 key article numbers")
add("MILESTONE: Cumulative Exam (Days 1-59)", "Full 120-question paper + 25-question core section; rank all topics", "milestone")
# Days 61-75 revision
add("Revision: Fundamental Rights, DPSP, Duties (weak-area focus)", "Fix errors from the Day 60 exam", "revise")
add("Revision: Union & State government, judiciary, amendments", "Re-test Constitution II", "revise")
add("WEEK 9 REVIEW + mixed test (Days 57-62)", "Track improvement over Day 60", "week")
add("Revision: torts, contracts, maxims - mixed practice", "Reach 85%+ in legal aptitude I", "revise")
add("Revision: criminal law & procedure - mixed practice", "Reach 85%+ in criminal law", "revise")
add("Revision: family, property, jurisprudence, special laws", "Close remaining legal gaps", "revise")
add("Revision: history & geography", "Rapid recall drills", "revise")
add("Revision: economy, science, static GK", "Rapid recall drills", "revise")
add("Revision: mental ability speed drills", "Under 45 seconds a question", "revise")
add("WEEK 10 REVIEW + mixed test (Days 64-69)", "Re-rank topics", "week")
add("Current affairs consolidation I", "One-page notes per month", "revise")
add("Current affairs consolidation II (latest months)", "Update to the newest month", "revise")
add("Legal maxims + landmark cases rapid fire", "100 items in 30 minutes", "revise")
add("Error-log review: mixed sectional practice", "Re-attempt every question missed so far", "revise")
add("MILESTONE: Comprehensive Revision Exam", "Full 120-question paper; target 90+", "milestone")
# Days 76-89 mocks
mocks = ["Mock 1", "Mock 1 analysis + WEEK 11 REVIEW", "Mock 2", "Mock 3", "Mock 2-3 analysis", "Mock 4",
         "Mock 5", "Mock 4-5 analysis", "Mock 6 + WEEK 12 REVIEW", "Mock 7", "Mock 6-7 analysis", "Mock 8",
         "Mock 9", "Mock 10 + final revision sheet"]
for m in mocks:
    if "analysis" in m and "Mock 1 " not in m:
        add(f"{m}: error log, weak-topic repair", "Turn every wrong answer into a one-line rule", "mock")
    else:
        add(f"Timed {m}: 120 questions / 90 minutes", "Simulate exam conditions; then 25-question targeted drill", "mock")
add("FINAL: Exam-readiness review & exam-day strategy", "Final readiness assessment; time plan, OMR strategy, checklist", "final")
assert len(P) == 90, len(P)

ACT = {
    "learn": "Read notes -> worked examples -> make 10 flash points -> 25-Q test -> log score",
    "week": "Weekly summary sheet -> 25-Q cumulative test -> rate topics -> plan next week",
    "milestone": "Timed full paper (90 min) -> 25-Q core section -> detailed error analysis",
    "revise": "Re-read flash points -> redo past errors -> 25-Q mixed test -> update weak list",
    "mock": "Timed mock or analysis -> 25-Q targeted drill on weakest topic -> log",
    "final": "Final 25-Q readiness check -> strategy sheet -> rest",
}
REV = {
    "learn": "15-min recall: write key points from memory, then check",
    "week": "Re-read the week's flash points",
    "milestone": "Review every wrong answer",
    "revise": "Rewrite your weakest 10 points",
    "mock": "Update error log",
    "final": "Read final revision sheet",
}

def day_date(n):
    return START + dt.timedelta(n - 1)

def hours(n, kind):
    wk = day_date(n).weekday() >= 5
    h = WEEKEND_H if wk else WEEKDAY_H
    if kind in ("milestone", "mock") and not wk:
        h = 2.5
    return f"{h:g} h"

def phase(n):
    if n <= 60: return "Learn"
    if n <= 75: return "Revise"
    if n <= 89: return "Mock"
    return "Final"

ROWS = []
for i, (t, o, k) in enumerate(P, 1):
    ROWS.append(dict(day=i, date=day_date(i).strftime("%a %d %b %Y"), topic=t, obj=o,
                     act=ACT[k], rev=REV[k], test="25 Qs" + (" + full paper" if k in ("milestone",) or "Timed" in t else ""),
                     time=hours(i, k), kind=k, phase=phase(i)))

# ---------------------------------------------------------------- Day 1 notes
# blocks: ("h", text) ("p", text) ("ul", [..]) ("table", [hdr], [[row]...]) ("note", text)
NOTES = [
    ("h", "Part 1 - Know your exam"),
    ("p", "AP LAWCET and TS LAWCET (3-year LL.B.) usually follow the same pattern. Verify every figure below against the 2027 official notification of your state's council (APSCHE for Andhra Pradesh, TGCHE for Telangana)."),
    ("table", ["Part", "Section", "Questions", "Marks"], [
        ["A", "General Knowledge & Mental Ability", "30", "30"],
        ["B", "Current Affairs", "30", "30"],
        ["C", "Aptitude for the Study of Law", "60", "60"],
        ["", "Total (90 minutes, computer-based)", "120", "120"],
    ]),
    ("ul", [
        "One mark per question; no negative marking has been the rule so far, so **never leave a question blank** (verify for 2027).",
        "90 minutes for 120 questions = **45 seconds per question**.",
        "Qualifying mark has been 35% (42/120) for general candidates; no minimum for SC/ST (verify).",
        "Part C (60 marks) carries half the paper: Constitution, legal aptitude and legal reasoning are your top priority.",
        "The exam is usually held in May-June. This 90-day plan ends on 28 March 2027, leaving a buffer for extra mocks and fresh current affairs.",
    ]),
    ("h", "Part 2 - Making of the Indian Constitution"),
    ("table", ["Year / date", "Event"], [
        ["1934", "M.N. Roy first proposed a Constituent Assembly for India"],
        ["1935", "Indian National Congress officially demanded one"],
        ["1940", "August Offer: British accepted the demand in principle"],
        ["1946", "Cabinet Mission Plan: Assembly constituted (total strength 389)"],
        ["9 Dec 1946", "First meeting; Dr Sachchidananda Sinha temporary chairman (oldest member)"],
        ["11 Dec 1946", "Dr Rajendra Prasad elected permanent President; H.C. Mukherjee & V.T. Krishnamachari vice-presidents"],
        ["13 Dec 1946", "Nehru moved the Objectives Resolution (adopted 22 Jan 1947)"],
        ["22 Jul 1947", "National Flag adopted"],
        ["29 Aug 1947", "Drafting Committee set up, chairman Dr B.R. Ambedkar"],
        ["26 Nov 1949", "Constitution adopted (Constitution Day / Samvidhan Divas since 2015)"],
        ["24 Jan 1950", "Last session: members signed; National Anthem and Song adopted; Rajendra Prasad elected first President"],
        ["26 Jan 1950", "Constitution came into force (Republic Day)"],
    ]),
    ("ul", [
        "**Composition:** 389 seats (292 British provinces, 93 princely states, 4 chief commissioners' provinces); 299 after Partition.",
        "**Election:** members from provinces were **indirectly elected** by provincial legislative assemblies by proportional representation (single transferable vote); princely-state members were nominated.",
        "**Constitutional adviser:** Sir B.N. Rau. **Symbol** of the Assembly: elephant.",
        "**Drafting Committee (7):** B.R. Ambedkar (chair), N. Gopalaswamy Ayyangar, Alladi Krishnaswamy Ayyar, K.M. Munshi, Syed Mohammad Saadulla, N. Madhava Rau (replaced B.L. Mitter), T.T. Krishnamachari (replaced D.P. Khaitan).",
        "**Major committees:** Union Powers & Union Constitution - Nehru; Provincial Constitution and Advisory Committee on FRs & Minorities - Sardar Patel; Rules of Procedure & Steering - Rajendra Prasad.",
        "**Time taken:** 2 years, 11 months, 18 days; 11 sessions.",
        "The Assembly also worked as independent India's first legislature (Dominion Parliament); G.V. Mavalankar presided when it sat as a legislature.",
        "**Why 26 January?** Purna Swaraj Day had been celebrated on 26 January 1930 after the Lahore Session (1929).",
        "**Art 394:** citizenship, elections, provisional Parliament and some temporary provisions came into force on 26 Nov 1949 itself.",
        "**Original Constitution:** Preamble, 395 articles, 22 parts, 8 schedules. Today 12 schedules; the article count changes with amendments (verify the current figure).",
        "Handwritten (calligraphy) by Prem Behari Narain Raizada; illustrated by Nandalal Bose and Beohar Rammanohar Sinha.",
    ]),
    ("h", "Part 3 - Borrowed features (sources)"),
    ("table", ["Source", "Features taken"], [
        ["Government of India Act 1935", "Federal scheme, Governor's office, judiciary, Public Service Commissions, emergency provisions (largest single source)"],
        ["United Kingdom", "Parliamentary government, rule of law, single citizenship, Cabinet system, writs, bicameralism"],
        ["United States", "Fundamental Rights, judicial review, independent judiciary, impeachment of President, removal of judges, Vice-President"],
        ["Ireland", "Directive Principles, method of electing the President, nomination to Rajya Sabha"],
        ["Canada", "Federation with a strong Centre, residuary powers with Centre, Centre appointing Governors, advisory jurisdiction of SC"],
        ["Australia", "Concurrent List, freedom of trade and commerce, joint sitting of Parliament"],
        ["USSR", "Fundamental Duties; ideals of social, economic & political justice in the Preamble"],
        ["France", "Republic; liberty, equality, fraternity"],
        ["Weimar Germany", "Suspension of Fundamental Rights during emergency"],
        ["South Africa", "Amendment procedure, election of Rajya Sabha members"],
        ["Japan", "'Procedure established by law' (Art 21)"],
    ]),
    ("h", "Part 4 - The Preamble"),
    ("p", "**Text:** WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a **SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC** and to secure to all its citizens: **JUSTICE**, social, economic and political; **LIBERTY** of thought, expression, belief, faith and worship; **EQUALITY** of status and of opportunity; and to promote among them all **FRATERNITY** assuring the dignity of the individual and the unity and integrity of the Nation; IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION."),
    ("p", "**Four components:** (1) source of authority - the people of India; (2) nature of the State - sovereign, socialist, secular, democratic, republic; (3) objectives - justice, liberty, equality, fraternity; (4) date of adoption - 26 November 1949."),
    ("table", ["Key word", "Meaning for the exam"], [
        ["Sovereign", "India is free to decide internal and external affairs; Commonwealth membership does not affect it"],
        ["Socialist", "Democratic socialism - a mixed economy; added by 42nd Amendment (1976)"],
        ["Secular", "State has no official religion and treats all religions equally (positive secularism); added by 42nd Amendment; part of basic structure (S.R. Bommai, 1994)"],
        ["Democratic", "Popular sovereignty, universal adult franchise, rule of the majority; political and social democracy"],
        ["Republic", "Head of State (President) is elected (indirectly), not hereditary"],
        ["Justice", "Social, economic and political - inspired by the Russian Revolution"],
        ["Liberty / Equality / Fraternity", "Inspired by the French Revolution"],
    ]),
    ("ul", [
        "**42nd Amendment, 1976** added three words: **Socialist, Secular, Integrity** ('unity of the Nation' became 'unity and integrity of the Nation'). It is the **only** amendment to the Preamble so far.",
        "**Berubari Union case (1960):** Preamble is a key to the minds of the makers but **not** part of the Constitution.",
        "**Kesavananda Bharati (1973, 13 judges, 7:6):** Preamble **is** part of the Constitution; it can be amended under Art 368 but not its basic structure.",
        "**LIC of India v. Consumer Education & Research Centre (1995):** Preamble is an integral part of the Constitution.",
        "**Dr Balram Singh v. Union of India (25 Nov 2024):** Supreme Court dismissed petitions challenging the insertion of 'socialist' and 'secular' by the 42nd Amendment (verify details before quoting).",
        "Preamble is **non-justiciable**: it is neither a source of power nor a limit on the legislature, and cannot be enforced in court - but it is used to **interpret** ambiguous provisions.",
        "Descriptions: 'identity card of the Constitution' - N.A. Palkhivala; 'horoscope of our sovereign democratic republic' - K.M. Munshi; 'soul of the Constitution' - Thakur Das Bhargava.",
    ]),
    ("h", "Worked examples"),
    ("ul", [
        "**Example 1 (factual):** 'When did the Constitution come into force?' - 26 January 1950. Trap option: 26 November 1949 (date of adoption).",
        "**Example 2 (concept):** 'Is India still sovereign though it is a Commonwealth member?' - Yes. Membership is voluntary and imposes no external control.",
        "**Example 3 (application):** A law is ambiguous between two readings, one of which promotes fraternity and dignity. The court may prefer that reading using the Preamble as an aid to interpretation, but it cannot strike down a clear law only for conflicting with the Preamble.",
        "**Example 4 (scenario):** Parliament amends the Preamble to remove 'Democratic'. Under Kesavananda Bharati the amendment power cannot destroy the basic structure; democracy is part of it, so the amendment would be struck down.",
    ]),
    ("h", "Revision activity (15 minutes)"),
    ("ul", [
        "Write the Preamble from memory, then underline what you missed.",
        "Without looking, fill in these dates: first meeting, Objectives Resolution adopted, adoption, commencement.",
        "Name the source country for: DPSP, Fundamental Duties, Concurrent List, judicial review, writs.",
        "Say aloud the three words added by the 42nd Amendment and the three key Preamble cases in order (1960, 1973, 1995).",
    ]),
]

# ---------------------------------------------------------------- Day 1 questions
# (question, [A,B,C,D], answer letter, explanation, type)
Q = [
 ("The Constitution of India was adopted by the Constituent Assembly on:", ["26 January 1950", "26 November 1949", "15 August 1947", "9 December 1946"], "B", "Adopted on 26 Nov 1949; it came into force on 26 Jan 1950.", "Factual"),
 ("Who first put forward the idea of a Constituent Assembly for India, in 1934?", ["Jawaharlal Nehru", "M.N. Roy", "B.R. Ambedkar", "Mahatma Gandhi"], "B", "M.N. Roy proposed it in 1934; the INC demanded it officially in 1935.", "Factual"),
 ("The Constituent Assembly was constituted under the:", ["Cripps Mission, 1942", "Cabinet Mission Plan, 1946", "Mountbatten Plan, 1947", "August Offer, 1940"], "B", "The Cabinet Mission Plan of 1946 fixed its composition (389 seats).", "Factual"),
 ("The first meeting of the Constituent Assembly was held on:", ["26 January 1946", "15 August 1947", "9 December 1946", "11 December 1946"], "C", "First meeting 9 Dec 1946; Rajendra Prasad was elected President on 11 Dec 1946.", "Factual"),
 ("Who was the temporary chairman of the Constituent Assembly?", ["Dr Rajendra Prasad", "H.C. Mukherjee", "G.V. Mavalankar", "Dr Sachchidananda Sinha"], "D", "Following French practice, the oldest member, Sachchidananda Sinha, presided temporarily.", "Factual"),
 ("The permanent President of the Constituent Assembly was:", ["Dr Rajendra Prasad", "Dr B.R. Ambedkar", "Jawaharlal Nehru", "Sardar Vallabhbhai Patel"], "A", "Rajendra Prasad was elected on 11 Dec 1946. Ambedkar chaired the Drafting Committee.", "Factual"),
 ("Who was the constitutional adviser to the Constituent Assembly?", ["K.M. Munshi", "Sir B.N. Rau", "Alladi Krishnaswamy Ayyar", "T.T. Krishnamachari"], "B", "Sir B.N. Rau prepared the initial draft as constitutional adviser.", "Factual"),
 ("The Objectives Resolution was moved by ____ and adopted on ____.", ["B.R. Ambedkar; 26 Nov 1949", "Rajendra Prasad; 9 Dec 1946", "Jawaharlal Nehru; 22 Jan 1947", "Jawaharlal Nehru; 13 Dec 1947"], "C", "Nehru moved it on 13 Dec 1946; it was adopted on 22 Jan 1947 and later shaped the Preamble.", "Factual"),
 ("The Drafting Committee was chaired by ____ and had ____ members.", ["B.R. Ambedkar; 7", "B.R. Ambedkar; 9", "Rajendra Prasad; 7", "Jawaharlal Nehru; 5"], "A", "Set up on 29 Aug 1947 with seven members under Ambedkar.", "Factual"),
 ("Who among the following was NOT a member of the Drafting Committee?", ["K.M. Munshi", "Alladi Krishnaswamy Ayyar", "Sardar Vallabhbhai Patel", "N. Gopalaswamy Ayyangar"], "C", "Patel headed the Provincial Constitution and Advisory Committees, not the Drafting Committee.", "Conceptual"),
 ("The original Constitution of India contained:", ["448 articles, 25 parts, 12 schedules", "395 articles, 22 parts, 8 schedules", "395 articles, 25 parts, 12 schedules", "390 articles, 22 parts, 9 schedules"], "B", "Original: Preamble, 395 articles, 22 parts, 8 schedules.", "Factual"),
 ("26 January was chosen as the date of commencement because:", ["The Constituent Assembly first met on that date", "India became a dominion on that date", "Gandhiji began the Dandi March on that date", "Purna Swaraj Day had been celebrated on 26 January 1930"], "D", "After the 1929 Lahore Session, 26 Jan 1930 was observed as Purna Swaraj Day.", "Conceptual"),
 ("Members of the Constituent Assembly from the provinces were:", ["Indirectly elected by provincial legislative assemblies", "Directly elected by adult franchise", "Nominated by the British Crown", "Nominated by the Indian National Congress"], "A", "Indirect election by proportional representation (single transferable vote); princely-state members were nominated.", "Conceptual"),
 ("The words added to the Preamble by the 42nd Amendment, 1976 are:", ["Sovereign, Socialist, Secular", "Socialist, Democratic, Integrity", "Socialist, Secular, Integrity", "Secular, Republic, Unity"], "C", "Socialist, Secular and Integrity; the only amendment to the Preamble so far.", "Factual"),
 ("The idea of Directive Principles of State Policy was borrowed from the Constitution of:", ["USA", "Ireland", "Canada", "Australia"], "B", "DPSP came from Ireland, which had taken it from Spain.", "Factual"),
 ("The ideals of liberty, equality and fraternity in the Preamble are inspired by the:", ["French Revolution", "Russian Revolution", "American Revolution", "Glorious Revolution of England"], "A", "Liberty, equality, fraternity: French Revolution. Social, economic, political justice: Russian Revolution.", "Conceptual"),
 ("In which case did the Supreme Court hold that the Preamble is NOT a part of the Constitution?", ["Kesavananda Bharati case", "Berubari Union case", "LIC of India case", "S.R. Bommai case"], "B", "In Re Berubari Union (1960). Kesavananda Bharati (1973) reversed this view.", "Factual"),
 ("In Kesavananda Bharati v. State of Kerala (1973), the Supreme Court held that the Preamble:", ["Is not part of the Constitution and cannot be amended", "Is part of the Constitution and can be amended without limit", "Is part of the Constitution and can be amended, but not its basic structure", "Is enforceable in a court of law"], "C", "13-judge bench, 7:6; laid down the basic structure doctrine.", "Conceptual"),
 ("The correct order of words describing India in the Preamble is:", ["Sovereign, Socialist, Secular, Democratic, Republic", "Sovereign, Democratic, Socialist, Secular, Republic", "Socialist, Sovereign, Secular, Democratic, Republic", "Sovereign, Secular, Socialist, Democratic, Republic"], "A", "Remember the order: S-S-S-D-R.", "Factual"),
 ("Which of the following is NOT mentioned as a liberty in the Preamble?", ["Liberty of thought", "Liberty of belief", "Liberty of worship", "Liberty of profession"], "D", "The Preamble lists thought, expression, belief, faith and worship. Freedom of profession is in Art 19(1)(g).", "Conceptual"),
 ("In Dr Balram Singh v. Union of India (November 2024), the Supreme Court:", ["Struck down 'socialist' and 'secular' from the Preamble", "Dismissed petitions challenging the insertion of 'socialist' and 'secular'", "Referred the question to a 9-judge bench", "Held that the Preamble cannot be amended at all"], "B", "The challenge to the 42nd Amendment's additions was dismissed. Verify case details from an official source before quoting.", "Current/legal GK"),
 ("A petitioner asks a High Court to strike down a clear statute solely because it is contrary to 'fraternity' in the Preamble. The court is most likely to:", ["Strike down the statute, as the Preamble is enforceable", "Refuse, because the Preamble is non-justiciable, though it may be used to interpret ambiguous laws", "Refer the matter to the President", "Strike down the statute under Article 13 because the Preamble is a fundamental right"], "B", "The Preamble is neither a source of power nor a limitation; it guides interpretation only.", "Application"),
 ("Parliament passes a constitutional amendment deleting the word 'Democratic' from the Preamble. Its validity would be:", ["Valid, because Art 368 allows any amendment", "Valid, because the Preamble is not part of the Constitution", "Invalid, because it would destroy the basic structure", "Valid only if ratified by half the states"], "C", "After Kesavananda, the Preamble can be amended but not so as to damage basic features such as democracy.", "Scenario"),
 ("According to the Preamble, the source of authority of the Constitution is:", ["The Constituent Assembly", "The Parliament of India", "The British Parliament (Indian Independence Act)", "The people of India"], "D", "'We, the people of India... give to ourselves this Constitution.'", "Conceptual"),
 ("Assertion (A): The whole Constitution of India came into force on 26 January 1950.\nReason (R): Article 394 provides that provisions on citizenship, elections and the provisional Parliament came into force on 26 November 1949.", ["Both A and R are true, and R explains A", "Both A and R are true, but R does not explain A", "A is true, but R is false", "A is false, but R is true"], "D", "Some provisions commenced on 26 Nov 1949 under Art 394, so the 'whole' Constitution did not begin on 26 Jan 1950.", "Assertion-Reason"),
]
assert len(Q) == 25

# ---------------------------------------------------------------- renderers
def md_blocks(blocks):
    out = []
    for b in blocks:
        if b[0] == "h": out.append(f"\n### {b[1]}\n")
        elif b[0] == "p": out.append(b[1] + "\n")
        elif b[0] == "ul": out += [f"- {x}" for x in b[1]] + [""]
        elif b[0] == "table":
            out.append("| " + " | ".join(b[1]) + " |")
            out.append("|" + "---|" * len(b[1]))
            out += ["| " + " | ".join(r) + " |" for r in b[2]] + [""]
    return "\n".join(out)

def inline(s):
    s = html.escape(s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s).replace("\n", "<br>")

def html_blocks(blocks):
    out = []
    for b in blocks:
        if b[0] == "h": out.append(f"<h3>{inline(b[1])}</h3>")
        elif b[0] == "p": out.append(f"<p>{inline(b[1])}</p>")
        elif b[0] == "ul": out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
        elif b[0] == "table":
            cls = "stack" if len(b[1]) > 2 and len(b[2][0][1]) > 20 else ""
            out.append(f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{inline(h)}</th>" for h in b[1]) + "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table>")
    return "\n".join(out)

# ---------------------------------------------------------------- markdown files
HDR = ("> Exam: **AP / TS LAWCET 2027 (3-year LL.B.)** · Level: **Beginner** · Assumed time: **"
       f"{WEEKDAY_H} h weekdays, {WEEKEND_H} h weekends** · Start: **{START:%d %b %Y}** · Day 90: **{day_date(90):%d %b %Y}**\n"
       "> Exam date not yet announced (usually May-June). **Verify the syllabus, pattern and dates against the latest official notification (APSCHE / TGCHE).**\n")

plan = ["# LAWCET 90-Day Study Plan\n", HDR,
        "\n## Phases\n",
        "- **Days 1-60 Learn** - every topic once (Constitution -> legal aptitude -> criminal & civil law -> GK -> mental ability -> current affairs -> special laws)",
        "- **Days 61-75 Revise** - weak areas, mixed practice; Day 75 comprehensive exam",
        "- **Days 76-89 Mock** - timed 120-question mocks with analysis days",
        "- **Day 90 Final** - readiness assessment and exam strategy\n",
        "Weekly review days: 7, 14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84. Milestones: Day 30, 60, 75, 76-89, 90.\n",
        "**Daily sequence:** learn the topic -> worked examples -> revise key points -> 25 questions -> record score & weak areas.\n",
        "\n## Timetable\n",
        "| Day | Date | Topic | Learning Objective | Study Activities | Daily Revision | 25-Question Test | Expected Study Time |",
        "|---|---|---|---|---|---|---|---|"]
plan += [f"| {r['day']} | {r['date']} | {r['topic']} | {r['obj']} | {r['act']} | {r['rev']} | {r['test']} | {r['time']} |" for r in ROWS]
plan += ["\n## Weekly review template (every 7th day)\n",
         "1. **Weekly revision summary** - one page of the week's must-know points.",
         "2. **Cumulative test** - 25 questions across all topics of the week.",
         "3. **Performance categories** - Strong (80%+), Needs Revision (60-79%), Weak (below 60%).",
         "4. **Actions for next week** - 20 minutes a day on each Weak topic; re-test Needs Revision topics on the next review day.\n"]
(ROOT / "LAWCET_90_Day_Plan.md").write_text("\n".join(plan) + "\n")

d1 = [f"# Day 1 - {P[0][0]}\n", f"**Date:** {ROWS[0]['date']} · **Study time:** {ROWS[0]['time']} (notes 60 min, examples 15 min, revision 15 min, test 25 min, review 5 min)\n",
      "## Learning objectives\n", "- Know the LAWCET pattern and how marks are split.",
      "- Recall the key dates, people and committees of the Constituent Assembly.",
      "- Match borrowed features to their source countries.",
      "- Quote the Preamble, explain each key word and know the three leading Preamble cases.\n",
      "## Study notes\n", md_blocks(NOTES),
      "\n## 25-question test (25 minutes, no notes)\n",
      "_Answer key is in Day01_Answer_Key.md. Attempt all questions first._\n"]
for i, (q, opts, a, e, ty) in enumerate(Q, 1):
    d1.append(f"**Q{i}.** {q.replace(chr(10), '  ' + chr(10))}  \n" + "  \n".join(f"{L}) {o}" for L, o in zip("ABCD", opts)) + "\n")
d1.append("\n**Record:** score ___ / 25 · weak areas: ____________ · then update Progress_Tracker.md and say **\"Start Day 2\"**.\n")
(ROOT / "Day01.md").write_text("\n".join(d1))

ak = ["# Day 1 - Answer key with explanations\n", "| Q | Answer | Type | Explanation |", "|---|---|---|---|"]
ak += [f"| {i} | {a}) {opts['ABCD'.index(a)]} | {ty} | {e} |" for i, (q, opts, a, e, ty) in enumerate(Q, 1)]
ak += ["\n**Scoring:** 22-25 Strong · 15-21 Needs Revision · below 15 Weak - re-read Part 2-4 notes before Day 2."]
(ROOT / "Day01_Answer_Key.md").write_text("\n".join(ak) + "\n")

tr = ["# LAWCET progress tracker\n", "Category: Strong = 80%+ (20+/25) · Needs Revision = 60-79% (15-19) · Weak = below 60% (under 15)\n",
      "| Day | Date | Topic | Score /25 | % | Category | Weak areas | Revisit on |", "|---|---|---|---|---|---|---|---|"]
tr += [f"| {r['day']} | {r['date']} | {r['topic']} |  |  |  |  |  |" for r in ROWS]
tr += ["\n## Weekly summary\n", "| Week | Avg % | Strong topics | Needs Revision | Weak | Actions for next week |", "|---|---|---|---|---|---|"]
tr += [f"| {w} |  |  |  |  |  |" for w in range(1, 13)]
(ROOT / "Progress_Tracker.md").write_text("\n".join(tr) + "\n")

# ---------------------------------------------------------------- HTML page
PH = [("Learn", 60, "c1"), ("Revise", 15, "c2"), ("Mock", 14, "c3"), ("Final", 1, "c4")]
strip = "".join(f'<div class="{c}" style="flex:{n}"><b>{p}</b><span>Days {s}-{s+n-1}</span></div>' if n > 1 else
                f'<div class="{c}" style="flex:{n}"><b>{p}</b></div>'
                for (p, n, c), s in zip(PH, [1, 61, 76, 90]))
miles = "".join(f'<i style="left:{(d-0.5)/90*100:.2f}%" title="Day {d}"></i>' for d in [30, 60, 75, 90])
weeks = "".join(f'<u style="left:{(d-0.5)/90*100:.2f}%"></u>' for d in range(7, 90, 7))
rows_html = "".join(
    f'<tr class="k-{r["kind"]}"><td class="name">{r["day"]}<small>{html.escape(r["date"][4:10])}</small></td><td><b>{html.escape(r["topic"])}</b></td>'
    f'<td>{html.escape(r["obj"])}</td><td>{html.escape(r["act"])}</td><td>{html.escape(r["rev"])}</td><td>{html.escape(r["test"])}</td><td>{r["time"]}</td></tr>'
    for r in ROWS)
qs_html = "".join(
    f'<fieldset class="q" data-a="{a}"><legend><span>Q{i}</span> {inline(q)} <em>{ty}</em></legend>' +
    "".join(f'<label><input type="radio" name="q{i}" id="q{i}{L}" value="{L}"> <b>{L}</b> {html.escape(o)}</label>' for L, o in zip("ABCD", opts)) +
    f'<p class="ex">Answer {a}. {html.escape(e)}</p></fieldset>'
    for i, (q, opts, a, e, ty) in enumerate(Q, 1))
ak_html = "".join(f"<tr><td>{i}</td><td><b>{a}</b> {html.escape(opts['ABCD'.index(a)])}</td><td>{html.escape(e)}</td></tr>" for i, (q, opts, a, e, ty) in enumerate(Q, 1))
tr_html = "".join(f'<tr><td class="name">{r["day"]}</td><td>{html.escape(r["topic"])}</td><td></td><td></td><td></td></tr>' for r in ROWS[:14])

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LAWCET 90-day study plan</title>
<meta name="claude:search" content="A 90-day study plan for the LAWCET 3-year LL.B. entrance exam, with a phase timeline, a full day-by-day timetable, Day 1 study notes on the making of the Indian Constitution and the Preamble, a 25-question self-scoring practice test with answer key, and a progress tracker. Looks like a printed study guide with a green band and saffron accents.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0c1512);--ink:light-dark(#14201b,#e6efe9);--mut:light-dark(#4c5d55,#9fb3a9);--g:light-dark(#0b4d3b,#123f31);--gl:light-dark(#e8f2ee,#16271f);--s:#e8780c;--line:light-dark(#d5e2dc,#25392f)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.55 "Source Sans 3",system-ui,sans-serif;overflow-x:clip}}
pre,.scroll{{overflow-x:auto}}html{{scroll-padding-top:72px}}
h1,h2,h3{{font-family:"Source Serif 4",Georgia,serif;line-height:1.1;margin:0 0 .5em}}
h1{{font-size:clamp(32px,6vw,52px);line-height:1.05}}h2{{font-size:clamp(26px,4vw,36px);margin-top:.2em}}h3{{font-size:22px;margin-top:1.6em;color:var(--g)}}
:root[data-theme=dark] h3{{color:#8fd1b6}}@media(prefers-color-scheme:dark){{:root:not([data-theme=light]) h3{{color:#8fd1b6}}}}
.w{{max-width:1240px;margin:0 auto;padding:0 20px}}
header{{background:var(--g);color:#fff;padding:36px 0 30px}}header p{{max-width:70ch;color:#d7ebe2;margin:.4em 0}}
.facts{{display:flex;flex-wrap:wrap;gap:10px 28px;margin:22px 0}}.facts div{{font-size:14px;color:#cfe5db}}.facts b{{display:block;font:700 26px "Source Serif 4",serif;color:#fff}}
.strip{{position:relative;display:flex;gap:3px;margin-top:18px;height:84px}}.strip>div{{border-radius:4px;padding:10px;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden}}
.strip span{{font-size:13px;opacity:.9}}.c1{{background:#1f7a5c}}.c2{{background:#2f9c78}}.c3{{background:var(--s)}}.c4{{background:#fff;color:var(--g)!important;writing-mode:vertical-rl;justify-content:center!important;align-items:center;padding:4px!important}}
.strip i{{position:absolute;top:-8px;bottom:-8px;width:3px;background:#ffd59a;transform:translateX(-50%)}}.strip u{{position:absolute;bottom:0;height:12px;width:1px;background:#ffffff99}}
.legend{{font-size:13px;color:#cfe5db;margin-top:14px}}.legend i{{display:inline-block;width:10px;height:10px;background:#ffd59a;margin-right:6px}}
nav{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}}nav .w{{display:flex;gap:6px;overflow-x:auto}}
nav a{{flex:none;padding:12px 12px;color:var(--ink);text-decoration:none;font-weight:600;min-height:44px}}nav a:hover,nav a:focus-visible{{color:var(--s)}}
section{{padding:42px 0;border-bottom:1px solid var(--line)}}section.alt{{background:var(--gl)}}
.note{{border-left:4px solid var(--s);padding:10px 14px;background:var(--gl);margin:14px 0;max-width:80ch}}
.prose{{max-width:78ch}}.prose li{{margin:.3em 0}}
table{{border-collapse:collapse;width:100%;font-size:15px;margin:10px 0}}th,td{{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}}th{{font-weight:700;background:var(--gl)}}
#tt td small{{display:block;color:var(--mut);font-size:13px}}#tt tr.k-week td,#tt tr.k-milestone td{{background:color-mix(in srgb,var(--s) 13%,transparent)}}#tt tr.k-milestone td:first-child{{box-shadow:inset 4px 0 var(--s)}}
#tt table{{min-width:980px}}.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}}
button{{font:600 16px "Source Sans 3",sans-serif;min-height:44px;padding:0 16px;border-radius:6px;border:1px solid var(--g);background:transparent;color:var(--ink);cursor:pointer}}button[aria-pressed=true],button.p{{background:var(--g);color:#fff}}
button:focus-visible,input:focus-visible,a:focus-visible{{outline:3px solid var(--s);outline-offset:2px}}
.qs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:14px}}
.q{{border:1px solid var(--line);border-radius:8px;padding:14px 16px;margin:0;background:var(--bg)}}.q legend{{padding:0;font-weight:600;margin-bottom:8px;float:left;width:100%}}
.q legend span{{color:var(--s);font-weight:700}}.q legend em{{font-style:normal;font-size:13px;color:var(--mut);font-weight:400}}
.q label{{display:flex;gap:8px;align-items:flex-start;padding:8px 6px;border-radius:6px;cursor:pointer;clear:both}}.q label:hover{{background:var(--gl)}}.q input{{width:20px;height:20px;margin-top:2px;flex:none}}
.ex{{display:none;margin:8px 0 0;font-size:15px;color:var(--mut)}}.done .ex{{display:block}}.done label.ok{{background:color-mix(in srgb,#1f7a5c 22%,transparent)}}.done label.bad{{background:color-mix(in srgb,#c0392b 22%,transparent)}}
.score{{position:sticky;bottom:0;background:var(--g);color:#fff;padding:12px 0;margin-top:20px;z-index:4}}.score .w{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}}.score b{{font:700 24px "Source Serif 4",serif}}
.score button{{border-color:#fff;color:#fff}}.score button.p{{background:var(--s);border-color:var(--s)}}
details summary{{cursor:pointer;font-weight:700;min-height:44px;display:flex;align-items:center}}
footer{{padding:30px 0;color:var(--mut);font-size:14px}}
@media(max-width:600px){{table{{font-size:13px}}.scroll .name{{position:sticky;inset-inline-start:0;background:var(--bg);width:52px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;font-weight:600}}.stack td:empty{{display:none}}.strip{{height:70px}}.strip span{{display:none}}}}
</style><script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script></head><body>
<header><div class="w">
<h1>LAWCET in 90 days</h1>
<p>AP / TS LAWCET 2027, 3-year LL.B., beginner level. Learn everything by Day 60, revise to Day 75, sit timed mocks to Day 89, and finish with a readiness check on {day_date(90):%d %B %Y}.</p>
<div class="facts"><div><b>120</b>questions in 90 minutes</div><div><b>60</b>marks from law aptitude</div><div><b>45 s</b>per question</div><div><b>25</b>practice questions daily</div><div><b>{WEEKDAY_H} h / {WEEKEND_H} h</b>weekday / weekend (assumed)</div></div>
<div class="strip">{strip}{miles}{weeks}</div>
<div class="legend"><i></i>Milestone exams: Day 30, 60, 75, 90 · ticks mark weekly reviews</div>
</div></header>
<nav><div class="w"><a href="#day-1">Day 1 notes</a><a href="#test">Day 1 test</a><a href="#answers">Answer key</a><a href="#plan">90-day timetable</a><a href="#tracker">Tracker</a></div></nav>
<section id="day-1"><div class="w">
<h2>Day 1 · Making of the Constitution & the Preamble</h2>
<p class="note">{ROWS[0]['date']} · {ROWS[0]['time']}: notes 60 min, worked examples 15 min, revision 15 min, test 25 min, review 5 min. Figures about the exam pattern must be checked against the 2027 notification from APSCHE (Andhra Pradesh) or TGCHE (Telangana).</p>
<div class="prose"><h3>Learning objectives</h3><ul><li>Know the LAWCET pattern and how marks are split.</li><li>Recall the key dates, people and committees of the Constituent Assembly.</li><li>Match borrowed features to their source countries.</li><li>Quote the Preamble, explain each key word and know the three leading Preamble cases.</li></ul>
{html_blocks(NOTES)}</div></div></section>
<section id="test" class="alt"><div class="w">
<h2>Day 1 test · 25 questions, 25 minutes</h2>
<p>No notes. Pick one option per question, then press Check to see your score and explanations.</p>
<form id="f"><div class="qs">{qs_html}</div></form>
</div><div class="score"><div class="w"><span>Answered <b id="cnt">0</b>/25</span><span id="res" aria-live="polite"></span><span><button type="button" class="p" id="chk">Check answers</button> <button type="button" id="rst">Reset</button></span></div></div></section>
<section id="answers"><div class="w">
<h2>Answer key</h2>
<details><summary>Show all 25 answers with explanations</summary><table class="stack"><thead><tr><th>Q</th><th>Answer</th><th>Why</th></tr></thead><tbody>{ak_html}</tbody></table></details>
<p>Scoring: 22-25 Strong · 15-21 Needs Revision · below 15 Weak (re-read Parts 2-4 before Day 2).</p>
</div></section>
<section id="plan" class="alt"><div class="w">
<h2>90-day timetable</h2>
<p>Daily sequence: learn the topic, review worked examples, revise key points, take 25 questions, record score and weak areas. Highlighted rows are weekly reviews and milestone exams.</p>
<div class="filters" role="group" aria-label="Filter by phase"><button type="button" data-f="all" aria-pressed="true">All 90 days</button><button type="button" data-f="Learn" aria-pressed="false">Learn 1-60</button><button type="button" data-f="Revise" aria-pressed="false">Revise 61-75</button><button type="button" data-f="Mock" aria-pressed="false">Mock 76-90</button></div>
<div class="scroll" id="tt"><table><thead><tr><th>Day</th><th>Topic</th><th>Learning objective</th><th>Study activities</th><th>Daily revision</th><th>25-Q test</th><th>Time</th></tr></thead><tbody>{rows_html}</tbody></table></div>
<h3>Every 7th day</h3><ul class="prose"><li>Weekly revision summary: one page of the week's must-know points.</li><li>Cumulative 25-question test across the week's topics.</li><li>Rate each topic: Strong (80%+), Needs Revision (60-79%), Weak (below 60%).</li><li>Next week: 20 minutes a day on each Weak topic; re-test Needs Revision topics at the next review.</li></ul>
</div></section>
<section id="tracker"><div class="w">
<h2>Progress tracker</h2>
<p>The full 90-day tracker is in <code>lawcet/Progress_Tracker.md</code> in your repository. First two weeks:</p>
<table class="stack"><thead><tr><th>Day</th><th>Topic</th><th>Score /25</th><th>Category</th><th>Weak areas</th></tr></thead><tbody>{tr_html}</tbody></table>
<p class="note">When Day 1 is done, reply <b>"Start Day 2"</b> to get the Day 2 notes and test.</p>
</div></section>
<footer><div class="w">Study material prepared for self-study. Facts about the exam, recent judgments and article counts should be checked against official sources.</div></footer>
<script>{{
const f=document.getElementById('f'),cnt=document.getElementById('cnt'),res=document.getElementById('res');
const qs=[...document.querySelectorAll('.q')];
const count=()=>{{cnt.textContent=qs.filter(q=>q.querySelector('input:checked')).length}};
f.addEventListener('change',count);
document.getElementById('chk').addEventListener('click',()=>{{let s=0;qs.forEach(q=>{{const a=q.dataset.a,c=q.querySelector('input:checked');q.classList.add('done');q.querySelectorAll('label').forEach(l=>{{const v=l.querySelector('input').value;l.classList.toggle('ok',v===a);l.classList.toggle('bad',!!c&&v===c.value&&v!==a)}});if(c&&c.value===a)s++}});
const cat=s>=20?'Strong':s>=15?'Needs Revision':'Weak';res.innerHTML='Score <b>'+s+'/25</b> · '+cat;}});
document.getElementById('rst').addEventListener('click',()=>{{f.reset();qs.forEach(q=>{{q.classList.remove('done');q.querySelectorAll('label').forEach(l=>l.classList.remove('ok','bad'))}});res.textContent='';count()}});
document.querySelectorAll('[data-f]').forEach(b=>b.addEventListener('click',()=>{{const v=b.dataset.f;document.querySelectorAll('[data-f]').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('#tt tbody tr').forEach((r,i)=>{{const d=i+1,p=d<=60?'Learn':d<=75?'Revise':'Mock';r.hidden=!(v==='all'||v===p)}})}}));
count();
}}</script>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={{}},t={{}},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{{t[e.target.id]=1;h?.snapshot(()=>({{_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}}))}},true);h?.ready(async d=>{{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{{bubbles:true}}))}})}})</script>
</body></html>
"""
(ROOT / "site" / "index.html").write_text(page)
print("built", len(ROWS), "days,", len(Q), "questions")
