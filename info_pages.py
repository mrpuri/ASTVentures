"""Content for the nine "Information" pages (nav dropdown, 3 x 3).

Each page answers one group of searches. Rules the content follows:
  - every section opens with a 30-60 word answer that makes sense on its own
  - facts about AST come from the rest of the site; outside numbers carry a source link
  - update UPDATED (and re-check the salary table) whenever the content is reviewed
build_site.py renders these and writes the matching JSON-LD, so edit text here only.
"""

PUBLISHED = "2026-12-22"
UPDATED = "2026-12-22"

SEAT = "trainings.html#book-seat"
WEB = "webinar.html"


def T(head, rows, caption=""):
    cap = f'<p class="tbl-cap">{caption}</p>' if caption else ""
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return cap + f'<div class="table-scroll" tabindex="0" role="region" aria-label="{caption or head[0]}"><table class="tbl"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def UL(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def OL(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def P(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


# ---- outside sources (each one opened and checked on 22 December 2026) ----
AB = "https://www.ambitionbox.com/profile/"
SRC = {
    "bain": ("Bain &amp; Company forecast, reported by People Matters, 11 March 2025",
             "https://www.peoplematters.in/news/ai-and-emerging-tech/india-must-upskill-1-million-workers-by-2027-to-meet-ai-talent-demand-report-44710"),
    "deloitte": ("Deloitte&ndash;Nasscom report, covered by Business Standard, 20 August 2024",
                 "https://business-standard.com/industry/news/demand-for-indian-ai-talent-to-double-by-2027-but-quality-a-hurdle-report-124082000896_1.html"),
    "wef": ("World Economic Forum, Future of Jobs Report 2025, summarised by the EU Digital Skills &amp; Jobs Platform",
            "https://digital-skills-jobs.europa.eu/en/latest/news/great-skills-reset-wefs-future-jobs-report-2025-catch-22-future-work"),
    "ab_da": ("AmbitionBox: Data Analyst salary in India", AB + "data-analyst-salary"),
    "ab_py": ("AmbitionBox: Python Developer salary in India", AB + "python-developer-salary"),
    "ab_fs": ("AmbitionBox: Full Stack Developer salary in India", AB + "full-stack-developer-salary"),
    "ab_pe": ("AmbitionBox: Prompt Engineer salary in India", AB + "prompt-engineer-salary"),
    "ab_ai": ("AmbitionBox: AI Engineer salary in India", AB + "ai-engineer-salary"),
    "ab_ml": ("AmbitionBox: Machine Learning Engineer salary in India", AB + "machine-learning-engineer-salary"),
    "ab_ds": ("AmbitionBox: Data Scientist salary in India", AB + "data-scientist-salary"),
    "flex": ("Flexiple: Prompt Engineer salary in India, August 2026", "https://flexiple.com/salary/prompt-engineer"),
}

ROUTES = T(
    ["Programme", "Length", "Where", "Fee", "Best for"],
    [
        ["<a href='webinar.html'>Live AI webinar</a>", "One session, 12 PM or 8 PM IST", "Online", "₹499, credited to the 30-day course", "Trying it before you commit"],
        ["<a href='webinar.html'>30-Day AI Course, online</a>", "30 days, 60 hours", "Online, live", "₹7,999", "BTech and BCA students, any year"],
        ["<a href='webinar.html'>30-Day AI Course, in person</a>", "30 days, 60 hours", "Morinda centre", "₹13,500", "Students who want labs in the room"],
        ["<a href='trainings.html'>Industrial training</a>", "Summer or semester-long", "Jalandhar, near Chandigarh University, or your campus", "On enquiry; ₹500 books a seat", "College training requirement"],
        ["<a href='programs.html'>AI Career Program</a>", "6 months, full time", "Jalandhar, Morinda, Ludhiana", "On enquiry; instalments available", "Graduates from any stream"],
        ["<a href='programs.html'>Young AI Innovators</a>", "Weekend batches", "Jalandhar, Morinda, Ludhiana", "On enquiry; sibling discounts", "School students, grades 6&ndash;12"],
    ], "AST Ventures AI programmes, December 2026")

PAGES = [
    # ------------------------------------------------------------------ 1
    {
        "file": "ai-course-in-jalandhar.html", "group": "Courses", "icon": "pin",
        "nav": "AI course in Jalandhar", "blurb": "Programmes, centre, certificate",
        "title": "AI Course in Jalandhar: Fees, Duration, Certificate | AST Ventures",
        "desc": "AI courses in Jalandhar: industrial training opposite the bus stand, a 6-month career program and a 30-day live online course at ₹7,999. Compare all options.",
        "h1": "AI course in Jalandhar",
        "answer": "AST Ventures runs AI training in Jalandhar at its centre opposite the bus stand: industrial training for college students and a 6-month, full-time AI Career Program for graduates. A 30-day live course is also available online for ₹7,999. Every course ends with work you built and a certificate.",
        "facts": [("Centre", "Opposite the Jalandhar bus stand"), ("Shortest course", "30 days, 60 hours"), ("Longest course", "6 months, full time"),
                  ("Published fee", "₹7,999 online"), ("Languages", "English, Hindi, Punjabi"), ("Certified so far", "750 students")],
        "sections": [
            ("Which AI courses can you take in Jalandhar?",
             "You can train in person in Jalandhar through industrial training or the 6-month AI Career Program, or join the 30-day course live online from home. Pick by how much time you have: 30 days builds a first set of projects, and six months prepares graduates for an AI job search.",
             ROUTES + P("The 30-day course has its in-person labs at the Morinda centre. If you want to stay in Jalandhar, take that course online or choose one of the two routes taught here.")),
            ("What will you learn?",
             "You learn to build working AI software, not only to use AI tools. Topics run from Python and prompt engineering to document search, AI agents and deployment. In the 30-day course each student ships four deployed projects and makes 25 or more GitHub commits, which an interviewer can open and check.",
             UL("<b>Weeks 1&ndash;2:</b> Python for AI, prompt engineering, structured outputs, embeddings and document search (RAG)",
                "<b>Weeks 3&ndash;4:</b> AI agents with LangGraph and MCP, guardrails, cost control and deployment",
                "<b>End:</b> a capstone built in a team of three and defended in front of a panel")
             + P("Prefer data and prediction to chatbots and agents? See the <a href='machine-learning-data-science-course-jalandhar.html'>machine learning and data science page</a>.")),
            ("Do you get a certificate?",
             "Yes. AST Ventures issues a certificate for its programmes, and the 30-day course grades it on shipped work: 60 marks to complete, 75 for merit and 90 for distinction, with 80% attendance. A NASSCOM certification pathway exists for select programmes and is confirmed in writing before enrolment opens.",
             P("There is no written exam in the 30-day course. All 100 marks come from labs, projects, the capstone and Demo Day.")),
            ("Do the courses include placement help?",
             "The AI Career Program includes interview preparation, mock panels, a portfolio of six to eight projects, and placement support with referrals. The 30-day course includes interview coaching. This is support, not a job guarantee, and any institute that promises a guaranteed AI job deserves careful questions.",
             P("See what employers pay at each stage in our <a href='ai-jobs-salary-india.html'>AI jobs and salary guide</a>.")),
            ("Where is the Jalandhar centre?",
             "The AST Ventures training centre in Jalandhar is opposite the city bus stand, so students can arrive directly by bus from nearby towns. If you are coming from Model Town, BMC Chowk or the PIMS area, give the bus stand as your landmark. The office is open Monday to Saturday, 9:00 to 18:00.",
             P("Call or WhatsApp <a href='tel:+919711668999'>+91 97116 68999</a> before you visit, so someone from admissions is free to meet you.")),
        ],
        "faqs": [
            ("Which is the best AI institute in Jalandhar?", "The best institute for you is one that shows you recent student projects, names its trainers, publishes its fee and syllabus, and lets you try a session first. Ask every institute, including us, for those four things. Our guide on choosing an AI course has a full checklist."),
            ("Is there an AI course for beginners in Jalandhar?", "Yes. The webinar needs no prior AI knowledge. The 30-day course asks for basic programming in any language, and first-year, BCA and non-CS students get a six-hour bridge pack before Class 1."),
            ("Can I join if I live outside Jalandhar?", "Yes. The 30-day course runs live online. In-person options also exist in Morinda and Ludhiana, near Chandigarh University, and on your own campus."),
            ("How do I book a seat?", "For industrial training, open the Trainings page, enter your details and pay the ₹500 booking amount by UPI. Your seat is confirmed once the payment is verified. Seats are first come, first served."),
        ],
        "sources": [], "courses": ["30", "career"],
        "related": ["ai-course-fees-punjab.html", "is-an-ai-course-worth-it.html", "ai-course-after-12th-bca-btech-mba.html"],
    },
    # ------------------------------------------------------------------ 2
    {
        "file": "machine-learning-data-science-course-jalandhar.html", "group": "Courses", "icon": "growth",
        "nav": "ML, data science & Python", "blurb": "What to learn, in what order",
        "title": "Machine Learning, Data Science &amp; Python Course in Jalandhar | AST Ventures",
        "desc": "Learn Python, data and machine learning in Jalandhar in a 6-month program. See the month-by-month plan, project ideas, entry rules and who it suits.",
        "h1": "Machine learning, data science and Python course in Jalandhar",
        "answer": "In Jalandhar, AST Ventures teaches Python, data and machine learning inside its 6-month, full-time AI Career Program. Month 1 covers Python, data and how models work; month 2 covers machine learning and a first shipped project. You finish with six to eight projects. Graduates from any stream can apply.",
        "facts": [("Programme", "AI Career Program"), ("Length", "6 months, full time"), ("Python and data", "Month 1"),
                  ("Machine learning", "Month 2"), ("Projects", "6 to 8 shipped"), ("Entry", "Any stream; aptitude test")],
        "sections": [
            ("What does the machine learning course cover?",
             "The AI Career Program starts with Python, data and machine learning fundamentals, then moves to generative AI, application building and a capstone on a real brief. Machine learning is taught as the base for modern AI work, so you learn both how to train a model and how to ship one.",
             T(["Month", "Focus"], [
                 ["1", "Python, data, and how models actually work"], ["2", "Machine learning fundamentals and your first shipped project"],
                 ["3", "Generative AI: prompting, retrieval, agents"], ["4", "Building applications: APIs, interfaces, deployment"],
                 ["5", "Capstone on a real brief, reviewed weekly"], ["6", "Portfolio, interviews and placement support"]],
               "AI Career Program, month by month")),
            ("Should you learn Python before machine learning?",
             "Yes. Python comes first because almost every machine learning library is used through it. You need variables, loops, functions, lists, dictionaries and file handling, which most beginners can cover in a few weeks of daily practice. You do not need advanced algorithms or software engineering before your first model.",
             P("A sensible order for a beginner:") + OL("Python basics, then reading and cleaning a table of data with pandas", "Averages, spread, probability and simple charts",
                "Regression and classification with scikit-learn", "Testing honestly: train/test split, accuracy, precision and recall", "One full project with a question you care about", "Neural networks and generative AI")),
            ("What live projects should a machine learning course include?",
             "Look for projects with messy real data, a clear question and a result someone could use. Three good ones beat ten copied notebooks. Each should be on GitHub with a short note on what failed, because interviewers ask about choices and mistakes more than about final accuracy.",
             UL("<b>Prediction:</b> mandi prices, house rents or electricity use from past data", "<b>Classification:</b> loan risk, spam or crop disease, with precision and recall reported",
                "<b>Business analysis:</b> a shop or factory's sales data turned into three decisions the owner can act on")
             + P("Use these examples to judge any course. In the AI Career Program, month 5 is a capstone on a real brief, reviewed every week.")),
            ("Is this the same as a data science course?",
             "Not exactly. A pure data science course spends more time on statistics, SQL and reporting. AST's programme covers Python, data and machine learning and then turns towards building AI applications. Choose it if you want an AI developer role; if you only want analyst work, tell us before you enrol.",
             P("The difference between the fields is explained in <a href='ai-vs-machine-learning-vs-data-science.html'>AI vs machine learning vs data science</a>.")),
        ],
        "faqs": [
            ("Is there a short Python or machine learning course in Jalandhar?", "Industrial training in Jalandhar covers four tracks: Agentic and Generative AI, Full Stack with AI, Cybersecurity and Blockchain. Python is taught in the Agentic and Generative AI track. Machine learning as a subject sits in the 6-month program."),
            ("Do I need maths for machine learning?", "Class 12 level maths is enough to start: averages, probability, basic algebra and reading graphs. You need more linear algebra and calculus only if you move towards research or building new model types."),
            ("Can arts or commerce graduates join?", "Yes. The AI Career Program accepts graduates from any stream and uses an aptitude test at admission. Expect to work hard at code, because the program is full time and assessed on your portfolio."),
            ("Where are classes held near Model Town or PIMS?", "The Jalandhar training centre is opposite the city bus stand. Batch locations are confirmed at admission, so check with the team on +91 97116 68999 before you plan travel."),
        ],
        "sources": [], "courses": ["career"],
        "related": ["ai-vs-machine-learning-vs-data-science.html", "generative-ai-course-jalandhar.html", "ai-jobs-salary-india.html"],
    },
    # ------------------------------------------------------------------ 3
    {
        "file": "generative-ai-course-jalandhar.html", "group": "Courses", "icon": "spark",
        "nav": "Generative AI & prompt engineering", "blurb": "ChatGPT skills to AI agents",
        "title": "Generative AI &amp; Prompt Engineering Course in Jalandhar | AST Ventures",
        "desc": "Learn prompt engineering, RAG and AI agents in a 60-hour live course with 4 deployed projects. Week-by-week syllabus, tools and fees for Jalandhar students.",
        "h1": "Generative AI and prompt engineering course in Jalandhar",
        "answer": "AST Ventures teaches generative AI to Jalandhar students in two ways: in-person industrial training in the Agentic and Generative AI track, and a 30-day live online course costing ₹7,999. The 30-day course runs 60 hours and goes from prompt engineering to document search and AI agents, with four deployed projects.",
        "facts": [("Course", "30 days, 60 hours"), ("Live classes", "22 classes of 2 hours"), ("Projects", "4 deployed"),
                  ("Online fee", "₹7,999"), ("Batch size", "30 to 40 students"), ("You need", "Basic programming, any language")],
        "sections": [
            ("What is taught in the generative AI course?",
             "The course covers four things in four weeks: prompting with Python, document search (RAG), AI agents, and safe deployment. Each class includes a 55-minute guided lab and ends with code pushed to GitHub, so by Day 30 you have a public record of what you built.",
             T(["Week", "Topic", "You build"], [
                 ["1", "How LLMs work, Python, prompt engineering, structured outputs, tools and memory", "Campus Helpdesk Bot"],
                 ["2", "Embeddings, vector databases, RAG and how to evaluate it", "Ask My Notes: cited answers from your PDFs"],
                 ["3", "Agents, LangGraph, human approval, MCP, multi-agent teams", "Placement Prep Agent"],
                 ["4", "Guardrails, cost, open models, deployment", "Capstone product, defended on Demo Day"]],
               "30-Day AI Course, Generative and Agentic AI track")),
            ("Is a ChatGPT course the same as a generative AI course?",
             "No. A ChatGPT course teaches you to get better results from one ready-made app. A generative AI course teaches you to build your own tools using models such as Gemini, GPT and Claude. The first helps in any office job; the second is what developer interviews test.",
             T(["", "ChatGPT / prompt skills", "Generative AI development"], [
                 ["You learn", "Clear instructions, examples, checking answers", "APIs, RAG, agents, deployment"],
                 ["Coding", "None", "Basic programming needed"],
                 ["Useful for", "Teachers, business owners, marketers", "Students and developers"],
                 ["Proof of skill", "Better daily work", "Live apps and GitHub code"]], "ChatGPT skills compared with generative AI development")
             + P("No coding background? Start with <a href='learn-ai-without-coding.html'>learning AI without coding</a>.")),
            ("What does prompt engineering involve?",
             "Prompt engineering means writing and testing instructions so an AI model gives reliable results. The useful part is testing: you write several versions, score them on the same inputs and keep the winner. In our course, students score ten prompt variants on a test sheet before using any of them.",
             P("A prompt that works well usually has five parts:") + OL("<b>Task:</b> what you want, in one sentence", "<b>Context:</b> who it is for and what the model must know", "<b>Example:</b> one good sample answer",
                "<b>Format:</b> table, list, JSON or word limit", "<b>Limits:</b> what to do when the answer is not known")),
            ("Which tools will you use?",
             "Students in the Generative and Agentic AI track use Python with the Gemini, OpenAI and Claude APIs, LangChain, LangGraph, CrewAI, ChromaDB, MCP, Streamlit and FastAPI. The tools change quickly, so the course teaches the idea behind each one first: retrieval, tool use, memory, evaluation and approval.",
             P("The second track, Full Stack with AI, uses JavaScript, TypeScript, React, Next.js, PostgreSQL and the Vercel AI SDK. The <a href='webinar.html'>₹499 webinar</a> helps you choose.")),
        ],
        "faqs": [
            ("How much does the generative AI course cost?", "₹7,999 online and ₹13,500 in person at the Morinda centre. The ₹499 webinar fee is credited in full, which brings them to ₹7,500 and ₹13,001. Industrial training fees in Jalandhar are shared on enquiry."),
            ("Do I need to know Python first?", "No. You need any programming language, and C is enough. Python is taught from Class 1. Beginners get a six-hour bridge pack before the course starts."),
            ("Can I attend the 30-day course in person in Jalandhar?", "The in-person batch of the 30-day course is held at the Morinda centre. In Jalandhar you can join the same course online, or take industrial training at the centre opposite the bus stand."),
            ("Who teaches the course?", "Mentors are industry professionals who build AI products. The webinar is led by Dr. Harmanpreet Singh Puri, a TEDx speaker and author of Why Blockchain. There is one trainer and one teaching assistant for every 20 students."),
        ],
        "sources": [], "courses": ["30"],
        "related": ["learn-ai-without-coding.html", "ai-course-fees-punjab.html", "ai-jobs-salary-india.html"],
    },
    # ------------------------------------------------------------------ 4
    {
        "file": "ai-course-after-12th-bca-btech-mba.html", "group": "Find your fit", "icon": "student",
        "nav": "After 12th, BCA, B.Tech or MBA", "blurb": "The right start for your stage",
        "title": "AI Course After 12th, BCA, B.Tech, MBA or Graduation | AST Ventures",
        "desc": "Which AI course suits you after 12th, in BCA or B.Tech, or after an MBA? A stage-by-stage guide for Punjab students, including PTU industrial training.",
        "h1": "Which AI course should you take after 12th, BCA, B.Tech or MBA?",
        "answer": "After 12th, start a degree and add a short AI course from first year. During BCA or B.Tech, take a 30-day course or industrial training. After graduation or an MBA, a 6-month full-time program makes more sense, because you are preparing for a job rather than for exams.",
        "facts": [("After 12th", "Degree plus a short course"), ("BCA / B.Tech", "30 days or industrial training"), ("Graduates, any stream", "6-month program"),
                  ("MBA", "AI tools first, then code if needed"), ("School students", "Weekend batches, grades 6&ndash;12"), ("Coding needed", "Basic, for the 30-day course")],
        "sections": [
            ("Which AI course fits your stage?",
             "Match the course to the time you have and the coding you already know. Students in a degree should choose short, project-based training they can finish alongside college. Graduates who can study full time get more from six months. The table shows the usual starting point for each stage.",
             T(["You are", "Start with", "Entry requirement", "Why"], [
                 ["In grades 6&ndash;12", "<a href='programs.html'>Young AI Innovators</a>, weekends", "None at Explorer level", "Runs around school and board exams"],
                 ["Just finished 12th", "A degree, then the 30-day course", "C or basic Python", "Most developer jobs still ask for a degree"],
                 ["BCA, or 1st&ndash;2nd year B.Tech", "<a href='webinar.html'>30-Day AI Course</a>", "Any programming language", "Bridge pack covers the gaps"],
                 ["3rd&ndash;4th year B.Tech", "<a href='trainings.html'>Industrial training</a>", "Interest in one track", "A project, report and certificate for your college"],
                 ["Graduate, any stream", "<a href='programs.html'>AI Career Program</a>", "Aptitude test", "Full time, with interview preparation"],
                 ["MBA", "AI tools, then the Career Program if you want to build", "None for tools", "Managers need judgement before code"]],
               "AI courses by education stage")),
            ("What should you do after 12th if you want a career in AI?",
             "Choose a degree with programming in it, such as B.Tech, BCA or B.Sc. in computer science or data, and start building small projects in first year. A short AI course adds current tools that a syllabus updates slowly. It does not replace the degree for most campus placements.",
             P("Commerce and arts students can do this too. BCA is open to many of them, depending on the college, and Python is the same for everyone.") + UL("Learn one language well, preferably Python", "Put every project on GitHub from the first month", "Pick a track in second or third year, not in the first week")),
            ("Which AI course is best after graduation?",
             "After graduation, the best AI course is one that is full time, ends in a portfolio and includes interview practice. Six months is a realistic length for someone starting from a non-computing degree. If you already program, a 30-day project course may be enough to refresh your skills and your GitHub.",
             T(["Your degree", "Realistic first role", "What to focus on"], [
                 ["B.Tech / BCA / MCA", "AI, full stack or Python developer", "RAG, agents, deployment"],
                 ["B.Sc. / B.Com", "Data analyst, AI analyst", "Python, SQL, dashboards, one ML project"],
                 ["BA / BBA", "AI operations, content or support automation", "AI tools, workflows, basic Python"],
                 ["MBA", "Product, operations or analytics", "Use cases, data reading, AI project scoping"]], "First roles by degree")),
            ("Does AI training count as PTU industrial training?",
             "AST's industrial training is aligned with what PTU students are asked to submit: a project, a report in your college's format, a presentation and a certificate. The number of weeks and the semester depend on your scheme and batch, so confirm both with your training and placement cell before you book.",
             OL("Ask your college which training is due and for how many weeks", "Choose a track: Agentic and Generative AI, Full Stack with AI, Cybersecurity or Blockchain", "Book a seat in Jalandhar, near Chandigarh University, or ask your college to host a batch", "Submit the report, demo and certificate")),
        ],
        "faqs": [
            ("Can I do an AI course after 12th without maths?", "Yes for using AI tools and for basic programming. For machine learning you will need class 12 level statistics and probability, which you can learn alongside the course."),
            ("Is B.Tech in AI better than B.Tech in computer science?", "Neither is better for everyone. A computer science degree keeps more options open; an AI degree starts specialised topics earlier. Your projects and internships usually matter more than the branch name."),
            ("Can first-year students join the 30-day course?", "Yes. First-years follow the same 30 days, get a six-hour bridge pack before Class 1 and are paired with a senior in the labs."),
            ("Is an AI course useful for MBA students?", "Yes. An MBA graduate who can judge which tasks suit AI, estimate the saving and brief a technical team is useful in operations, marketing and product roles. You do not need to code to do that well."),
        ],
        "sources": [], "courses": ["30", "career"],
        "related": ["is-an-ai-course-worth-it.html", "ai-course-in-jalandhar.html", "machine-learning-data-science-course-jalandhar.html"],
    },
    # ------------------------------------------------------------------ 5
    {
        "file": "learn-ai-without-coding.html", "group": "Find your fit", "icon": "hand",
        "nav": "AI without coding", "blurb": "For work, school or business",
        "title": "Can I Learn AI Without Coding? A Guide for Professionals | AST Ventures",
        "desc": "Yes, you can learn AI without coding. What teachers, business owners, doctors and marketers can start with, and how n8n, Zapier and Make compare.",
        "h1": "Can you learn AI without coding?",
        "answer": "Yes. You can learn to use AI tools, write good prompts and automate routine work without writing code, and most people see useful results within a few weeks of regular practice. You need coding only to build your own AI software or to apply for developer and data science jobs.",
        "facts": [("Without code", "AI tools, prompts, automation"), ("With code", "Apps, agents, machine learning"), ("First step", "One task you repeat weekly"),
                  ("Evening option", "Live webinar, 8 PM IST"), ("For school staff", "5-day faculty programme"), ("Languages", "English, Hindi, Punjabi")],
        "sections": [
            ("What can you do with AI without coding?",
             "Without coding you can draft and translate documents, summarise long files, analyse spreadsheets, prepare lessons or presentations, and connect apps so routine work runs by itself. The skill is in choosing the right task, giving clear instructions and checking the result before anyone relies on it.",
             T(["If you are a", "Start with", "Always check"], [
                 ["Teacher", "Lesson plans, worksheets at three levels, question papers", "Facts, syllabus match, student privacy"],
                 ["Business owner", "Quotations, customer replies, stock and sales summaries", "Prices, GST figures, commitments"],
                 ["Doctor or clinic", "Patient leaflets in Punjabi, appointment messages, reading research", "Every medical statement; never paste patient details into public tools"],
                 ["Digital marketer", "Ad variations, content calendars, campaign reports", "Claims, brand tone, image rights"],
                 ["Office professional", "Meeting notes, reports, email drafts, Excel formulas", "Numbers and names"]], "Where to start with AI, by profession")),
            ("How do n8n, Zapier and Make compare?",
             "All three connect your apps so that one event triggers the next step, and all three now include AI steps. Zapier is the easiest to start with, Make gives you a visual map for complex flows, and n8n offers the most control because you can host it yourself.",
             T(["Tool", "Best for", "Coding", "Where it runs"], [
                 ["Zapier", "Simple links between popular apps", "None", "Zapier's cloud"],
                 ["Make", "Visual workflows with branches", "None to little", "Make's cloud"],
                 ["n8n", "Larger workflows, AI agents, data you want to keep in-house", "Some helps", "Cloud or your own server"]], "n8n, Zapier and Make compared")
             + P("A good first automation: a website enquiry goes into a sheet, AI drafts a reply, and a person approves it before it is sent.",
                 "These tools are not part of AST's published 30-day syllabus, which builds agents in Python. If your team needs automation training, <a href='contact.html#enquiry'>tell us the workflow</a> and we will say honestly whether we can help. Companies can also look at <a href='intellistudio.html'>Intellistudio</a>, our own automation platform.")),
            ("Are there AI classes for working professionals in Jalandhar?",
             "AST does not currently list a weekend batch for working professionals. The closest options are the live online webinar at 8 PM IST for ₹499 and the 30-day course, which runs live online. Schools and colleges can book a 5-day faculty programme on their own campus. Ask us about group sessions.",
             P("Our weekend batches are for school students in grades 6 to 12. In our 5-day programme with Chief Khalsa Diwan in Amritsar, 100 teachers from 19 schools were trained. <a href='schools.html'>See what schools get</a>.")),
            ("How should a beginner start learning AI?",
             "Pick one task you repeat every week and use AI for it for a month. Write down how long it took before and after. This teaches you more than trying twenty tools, and it gives you a number to show your manager, your principal or yourself.",
             OL("<b>Week 1:</b> use one assistant for one task; save the prompts that work", "<b>Week 2:</b> add an example and a fixed format to each prompt", "<b>Week 3:</b> try the same prompts on a second tool and compare", "<b>Week 4:</b> automate one step, with a person approving the result")),
            ("When does coding become necessary?",
             "You need code when you want to build a product, work with your own data at scale, or apply for developer, machine learning or data science roles. Basic Python is enough to begin. Many people start without code, reach a limit in the tools, and then learn Python with a clear purpose.",
             P("When you reach that point, the <a href='generative-ai-course-jalandhar.html'>generative AI course page</a> shows what comes next.")),
        ],
        "faqs": [
            ("Can I get an AI job without coding?", "Some roles use AI heavily without much code, such as content, support operations, AI data work and project coordination. Titles such as AI engineer, ML engineer and data scientist expect programming."),
            ("Is ChatGPT enough to learn AI?", "It is enough to learn prompting and everyday use. It will not teach you how to check an answer you do not understand, so keep it to subjects where you can judge the result."),
            ("Can I learn AI in Punjabi or Hindi?", "Yes. AST teaches and gives support in English, Hindi and Punjabi. Technical terms stay in English because the tools and interviews use them."),
            ("Is the 30-day AI course suitable for non-technical people?", "Only if you are ready to learn basic programming first. The course expects any one programming language. If you want AI for daily work, start with the webinar and ask which option suits you."),
        ],
        "sources": [], "courses": [],
        "related": ["generative-ai-course-jalandhar.html", "is-an-ai-course-worth-it.html", "ai-course-fees-punjab.html"],
    },
    # ------------------------------------------------------------------ 6
    {
        "file": "ai-course-fees-punjab.html", "group": "Find your fit", "icon": "rupee",
        "nav": "AI course fees & duration", "blurb": "Costs, online vs offline",
        "title": "AI Course Fees in Jalandhar &amp; Punjab: Cost and Duration | AST Ventures",
        "desc": "What an AI course costs in Punjab: ₹7,999 online or ₹13,500 in person for 60 hours at AST. Compare cost per hour, duration, and online vs offline.",
        "h1": "AI course fees in Jalandhar and Punjab",
        "answer": "At AST Ventures, a 60-hour AI course costs ₹7,999 online or ₹13,500 in person, and a trial webinar costs ₹499. Elsewhere in Jalandhar, one national training provider lists AI course fees from ₹30,000 to ₹1,70,000 depending on level and length. Always compare the cost per course hour.",
        "facts": [("Trial webinar", "₹499, credited to the course"), ("30 days, online", "₹7,999"), ("30 days, in person", "₹13,500"),
                  ("Cost per hour, online", "About ₹133"), ("Cost per hour, in person", "₹225"), ("6-month program", "On enquiry; instalments")],
        "sections": [
            ("How much does an AI course cost in Punjab?",
             "Short AI courses at AST Ventures cost ₹7,999 online and ₹13,500 in person for 60 hours. Longer programs are quoted on enquiry. Across the market, prices vary mostly with length, live teaching and brand, so a higher fee does not by itself mean more teaching or better projects.",
             T(["Course", "Hours or length", "Fee", "After ₹499 webinar credit"], [
                 ["Live webinar", "One session", "₹499", "Credited in full"],
                 ["30-Day AI Course, online", "60 hours", "₹7,999", "₹7,500"],
                 ["30-Day AI Course, in person (Morinda)", "60 hours", "₹13,500", "₹13,001"],
                 ["Industrial training", "Summer or semester", "On enquiry; ₹500 books a seat", "&mdash;"],
                 ["AI Career Program", "6 months, full time", "On enquiry; instalments available", "&mdash;"]], "AST Ventures fees, December 2026")
             + P("The ₹30,000 to ₹1,70,000 range is what DataMites stated on its Jalandhar page when we read it on 22 December 2026. Check any provider's current fee before you decide.")),
            ("How do you compare AI course fees fairly?",
             "Divide the total fee by the hours of live teaching and project work, then check what is included. AST's 30-day course works out at about ₹133 per hour online and ₹225 in person. A recorded course may look cheaper, but it gives you nobody to ask when your code fails.",
             P("Before you pay any institute, ask:") + UL("Is tax included in the fee?", "How many hours are live, and how many are recordings?", "What is the student-to-trainer ratio?", "Which projects will I have at the end?", "What is the refund rule, in writing?", "Are there extra charges for the certificate, exam or placement help?")),
            ("Should you choose a 30-day, 4-month or 6-month AI course?",
             "Choose 30 days if you are in college and can already program a little. Choose about four months to go deeper in one track. Choose six months full time if you are a graduate changing direction and need fundamentals, projects and interview practice. Length helps only if you build throughout.",
             T(["Length", "Suits", "What you can expect"], [
                 ["30 days", "BTech and BCA students, any year", "4 deployed projects, 60 hours"],
                 ["4 months", "Students continuing after the 30-day course", "Depth in Generative and Agentic AI, or Full Stack with AI"],
                 ["6 months", "Graduates from any stream", "6 to 8 projects, interviews and placement support"]], "Course length compared")
             + P("Looking for a three-month course? Tell us your dates. Industrial training can run for a summer or a full semester.")),
            ("Is an online or offline AI course better?",
             "Choose online if you have a laptop, steady internet and the habit of asking questions. Choose in person if you lose focus at home or want help beside you. At AST both versions use the same syllabus, projects and trainer ratio; the in-person batch adds labs and mentor clinics at the centre.",
             T(["", "Online", "In person"], [
                 ["30-day fee", "₹7,999", "₹13,500"], ["Place", "Anywhere in Punjab or India", "Morinda centre"], ["Projects", "4 deployed", "4 deployed"],
                 ["Support", "1:1 booking link, Discord community", "The same, plus labs and clinics in the room"], ["Trainer ratio", "1 trainer and 1 assistant per 20", "1 trainer and 1 assistant per 20"]], "Online and in-person versions of the 30-day course")),
        ],
        "faqs": [
            ("Can I pay the AI course fee in instalments?", "Instalments are available for the 6-month AI Career Program. Ask admissions for the current schedule."),
            ("Does the ₹500 seat booking apply to every course?", "The ₹500 amount books a seat in industrial training. The seat is confirmed after the payment is verified. The 30-day course starts with the ₹499 webinar instead."),
            ("Are there free ways to learn AI?", "Yes. Free videos, documentation and model playgrounds are enough to test your interest. People usually pay for structure, feedback, deadlines and someone who can explain why their project failed."),
            ("Can I study AI in Punjabi or Hindi?", "Yes. Teaching and support at AST are available in English, Hindi and Punjabi. Tell admissions which you prefer when you apply."),
        ],
        "sources": [], "courses": ["30"],
        "related": ["is-an-ai-course-worth-it.html", "ai-course-in-jalandhar.html", "generative-ai-course-jalandhar.html"],
    },
    # ------------------------------------------------------------------ 7
    {
        "file": "ai-vs-machine-learning-vs-data-science.html", "group": "Guides", "icon": "network",
        "nav": "AI vs ML vs data science", "blurb": "The difference, in plain words",
        "title": "AI vs Machine Learning vs Data Science: The Difference | AST Ventures",
        "desc": "AI is the goal, machine learning is a method, and data science turns data into decisions. A plain comparison with one example, tools, jobs and pay in India.",
        "h1": "AI vs machine learning vs data science: what is the difference?",
        "answer": "Artificial intelligence is the broad aim of making computers do tasks that need human judgement. Machine learning is one way to do that, by learning patterns from data. Data science uses statistics, code and sometimes machine learning to answer questions from data. Generative AI is a newer branch of machine learning.",
        "facts": [("AI", "The goal"), ("Machine learning", "A method: learn from data"), ("Deep learning", "ML with large neural networks"),
                  ("Generative AI", "Deep learning that creates content"), ("Data science", "Answers and decisions from data"), ("Shared base", "Python and statistics")],
        "sections": [
            ("How do AI, machine learning and data science compare?",
             "AI builds systems that act, machine learning builds models that predict, and data science explains what the data means for a decision. They overlap, and one person often does parts of all three. The clearest way to tell them apart is to ask what is delivered at the end.",
             T(["", "Artificial intelligence", "Machine learning", "Data science"], [
                 ["Main question", "Can a computer do this task?", "Can it learn this from examples?", "What does the data tell us?"],
                 ["Delivers", "An assistant, agent or product", "A trained, tested model", "An analysis, forecast or dashboard"],
                 ["Core skills", "APIs, RAG, agents, software", "Python, statistics, model testing", "SQL, statistics, charts, business sense"],
                 ["Common tools", "LangChain, FastAPI, model APIs", "scikit-learn, PyTorch", "pandas, SQL, Power BI"],
                 ["Typical job title", "AI engineer", "ML engineer", "Data analyst, data scientist"]], "AI, machine learning and data science side by side")),
            ("What does the difference look like in a real business?",
             "Take a tractor-parts maker in Jalandhar with late orders. Data science finds which products and months cause the delays. Machine learning predicts which new orders will be late. An AI agent reads each order, warns the manager and drafts a message to the customer. It is one problem with three layers.",
             P("This is an illustration, not a client story. It also shows the usual order of work: understand the data, predict, then act. Companies that skip the first step often automate the wrong thing.")),
            ("Where does generative AI fit in?",
             "Generative AI is a part of deep learning, which is a part of machine learning, which is a part of AI. It creates text, images, audio or code instead of only predicting a number or a label. ChatGPT, Gemini and Claude are products built on this kind of model.",
             UL("<b>Traditional ML</b> answers: will this customer pay late?", "<b>Generative AI</b> answers: write a polite reminder to this customer in Punjabi", "<b>Agentic AI</b> goes further: check who is late, write the reminders, wait for approval and send them")),
            ("Which one should you learn first?",
             "Learn Python and basic statistics first, since all three use them. Then choose by the work you enjoy. Pick data science if you like finding answers in numbers, machine learning if you like testing and improving models, and AI engineering if you like building things people use.",
             T(["You enjoy", "Choose", "First project"], [
                 ["Spreadsheets, questions, explaining", "Data science", "Analyse one year of sales or mandi prices"],
                 ["Maths, experiments, accuracy", "Machine learning", "Predict rent or exam results, and test it honestly"],
                 ["Building apps, seeing users", "AI engineering", "A bot that answers from your college syllabus"]], "Choose by the work you enjoy")
             + P("In Jalandhar, see the <a href='machine-learning-data-science-course-jalandhar.html'>machine learning and Python route</a> or the <a href='generative-ai-course-jalandhar.html'>generative AI route</a>.")),
            ("Which pays more in India?",
             "On AmbitionBox in December 2026, average pay was ₹15.1&ndash;16.7 lakh for data scientists, ₹15.2 lakh for AI engineers and ₹12.7&ndash;14 lakh for machine learning engineers. Data analysts averaged ₹6.8 lakh but also hire beginners. These averages include experienced staff, so freshers should expect less.",
             P("Full table by experience: <a href='ai-jobs-salary-india.html'>AI jobs and salaries in India</a>.")),
        ],
        "faqs": [
            ("Is machine learning part of AI?", "Yes. Machine learning is the most widely used approach within AI today. AI also includes older approaches such as rule-based systems, which follow instructions written by people and do not learn from data."),
            ("Is data science harder than AI?", "They are hard in different ways. Data science asks for more statistics and careful interpretation. AI engineering asks for more software building. Beginners usually find the one they enjoy easier."),
            ("Do data scientists need generative AI now?", "It helps. Many use it to write code, clean text data and draft reports. The core skill has not changed: knowing whether an answer from data can be trusted."),
        ],
        "sources": ["ab_ds", "ab_ai", "ab_ml", "ab_da"], "courses": [],
        "related": ["ai-jobs-salary-india.html", "machine-learning-data-science-course-jalandhar.html", "is-an-ai-course-worth-it.html"],
    },
    # ------------------------------------------------------------------ 8
    {
        "file": "is-an-ai-course-worth-it.html", "group": "Guides", "icon": "shield",
        "nav": "Is an AI course worth it?", "blurb": "And how to choose an institute",
        "title": "Is an AI Course Worth It in India? How to Choose One | AST Ventures",
        "desc": "An AI course is worth it if you leave with projects you can explain. See India's AI demand figures and 8 questions to ask before you pay an institute.",
        "h1": "Is an AI course worth it in India?",
        "answer": "An AI course is worth it if you leave with projects you can show and explain, and if you will practise after it ends. Demand is strong: Bain forecasts 2.3 million AI job openings in India by 2027 against about 1.2 million trained people. A certificate alone will not get you one.",
        "facts": [("AI openings by 2027", "2.3 million (Bain)"), ("Talent by 2027", "About 1.2 million (Bain)"), ("Worth it when", "You build and can explain it"),
                  ("Not worth it when", "You only want a certificate"), ("Cheapest test", "Free videos, or a ₹499 webinar"), ("Checklist", "8 questions below")],
        "sections": [
            ("Is there real demand for AI skills in India?",
             "Yes. Bain &amp; Company forecasts 2.3 million AI job openings in India by 2027 and a talent pool of about 1.2 million. A Deloitte&ndash;Nasscom report expects AI talent to grow from 6&ndash;6.5 lakh to 12.5 lakh people over a similar period. The forecasts differ in method, but both point upwards.",
             T(["Source", "What it says"], [
                 ["Bain &amp; Company, March 2025", "2.3 million AI openings in India by 2027; talent pool about 1.2 million"],
                 ["Deloitte&ndash;Nasscom, August 2024", "AI talent rising from 6&ndash;6.5 lakh to 12.5 lakh by 2027, with a possible shortage and a need to improve quality"],
                 ["World Economic Forum, 2025", "AI and big data top the list of fastest-growing skills; 86% of employers expect AI to change their business"]], "What the reports say about AI skills demand")
             + P("A forecast is not a job offer. The same Deloitte&ndash;Nasscom report warns about the quality of trained people, which is why proof of skill matters.")),
            ("When is an AI course a waste of money?",
             "A course is a waste if it only gives you recordings and a certificate, if every student submits the same project, or if you will not practise between classes. It is also a poor buy if free material already keeps you moving. Test yourself with two weeks of free learning first.",
             UL("You cannot see any past student's project", "The trainer's name is not given until you pay", "The syllabus still stops at theory and older tools", "The institute guarantees a job or a salary", "You are told to pay today to keep a discount")),
            ("How do you choose the best AI institute in Jalandhar?",
             "Compare institutes on evidence, not adverts. Ask for recent projects, trainer names, a written syllabus, total fee, live hours, batch size, assessment method and what happens after the course. Any good institute will answer all eight in one conversation. The table shows AST's own answers, so you can compare.",
             T(["Ask any institute", "AST Ventures' answer"], [
                 ["What exactly will I build?", "Four deployed projects, listed week by week on the <a href='webinar.html'>course page</a>"],
                 ["Who teaches?", "Mentors who build AI products, led by Dr. Harmanpreet Singh Puri"],
                 ["Is the syllabus written down?", "Yes, class by class, for both tracks"],
                 ["What is the total fee?", "₹7,999 online or ₹13,500 in person for the 30-day course"],
                 ["How many live hours?", "44 hours of classes, 6 of labs and 10 of guided project work"],
                 ["How big is a batch?", "30&ndash;40 students, with one trainer and one assistant per 20"],
                 ["How am I assessed?", "100 marks for shipped work; no written exam"],
                 ["What happens afterwards?", "Interview support and a Discord community for project help"]], "Eight questions to ask before you pay")),
            ("Is an AI certificate enough to get a job?",
             "No. A certificate can help your résumé get read, but interviews test whether you can explain what you built. Two or three working projects with public code usually say more. Choose a course where the certificate is based on shipped work and where you present that work to other people.",
             P("AST's 30-day certificate needs at least 60 marks, a deployed capstone and 80% attendance. So far 750 students have been certified through our programmes.")),
            ("Will AI courses still be useful as the tools change?",
             "Yes, if the course teaches ideas that outlast the tools. Prompting, retrieval, evaluation, approval steps and cost control apply whichever model you use. Tool names will change, so check that the syllabus was updated this year, and judge the course by the thinking it builds.",
             P("Ask one simple question at any demo class: &ldquo;How would you know if this AI answer is wrong?&rdquo; A good trainer will enjoy answering it.")),
        ],
        "faqs": [
            ("Can I learn AI on my own instead?", "Yes. Many people do, using free courses and documentation. Self-study works if you set deadlines and publish projects. A course helps if you get stuck often, need feedback or want interview practice."),
            ("How long does it take to learn AI?", "With basic programming, about 30 focused days are enough to build and deploy simple AI apps. From a non-computing background, plan for about six months of full-time work before applying for technical jobs."),
            ("Is AI a good career in Punjab?", "It can be. Remote work is possible, and companies in Punjab are beginning to use AI in manufacturing, sales and billing. Most large employers are still in cities such as Bengaluru, Hyderabad and Gurugram, so be open to remote or relocation at first."),
        ],
        "sources": ["bain", "deloitte", "wef"], "courses": [],
        "related": ["ai-jobs-salary-india.html", "ai-course-fees-punjab.html", "ai-course-after-12th-bca-btech-mba.html"],
    },
    # ------------------------------------------------------------------ 9
    {
        "file": "ai-jobs-salary-india.html", "group": "Guides", "icon": "project",
        "nav": "AI jobs & salaries in India", "blurb": "Roles, pay, prompt engineering",
        "title": "AI Jobs and Salary in India 2026: Roles, Pay, Prompt Engineer | AST Ventures",
        "desc": "What AI jobs pay in India: salaries for seven roles by experience, prompt engineering salary, first jobs after an AI course and what interviews check.",
        "h1": "AI jobs and salaries in India: what can you get after an AI course?",
        "answer": "After an AI course, beginners usually start as Python or full stack developers, data analysts or junior AI developers. On AmbitionBox in December 2026, first-year averages ran from ₹3.2 lakh for Python developers to ₹5.3 lakh for prompt engineers. AI engineers with 1&ndash;3 years averaged ₹10.8 lakh.",
        "facts": [("Data analyst, 0&ndash;1 year", "₹4.3 lakh"), ("Prompt engineer, 0&ndash;1 year", "₹5.3 lakh"), ("AI engineer, 1&ndash;3 years", "₹10.8 lakh"),
                  ("Data scientist, 1&ndash;3 years", "₹11.3&ndash;12.5 lakh"), ("Source", "AmbitionBox, self-reported"), ("Read on", "22 December 2026")],
        "sections": [
            ("What do AI jobs pay in India?",
             "Pay depends far more on experience than on the job title. In AmbitionBox data read on 22 December 2026, entry-level averages ran from ₹3.2 lakh for Python developers to ₹5.3 lakh for prompt engineers. By 3&ndash;6 years, AI engineers averaged ₹16.2 lakh and data scientists ₹15&ndash;16.5 lakh.",
             T(["Role", "0&ndash;1 year", "1&ndash;3 years", "3&ndash;6 years", "All levels", "Salaries counted"], [
                 ["Python developer", "₹3.2 L", "₹4.6 L", "₹8.2 L", "₹7.4 L", "17,300"],
                 ["Data analyst", "₹4.3 L", "₹5.5 L", "₹7.6 L", "₹6.8 L", "1.5 lakh"],
                 ["Full stack developer", "₹4.3 L", "₹5.6 L", "₹9.8 L", "₹9.5 L", "56,100"],
                 ["Prompt engineer", "₹5.3 L", "₹5.7 L", "₹8.3 L", "₹6.3 L", "388"],
                 ["Machine learning engineer", "Not shown", "₹9.2&ndash;10.2 L", "₹13.1&ndash;14.5 L", "₹12.7&ndash;14 L", "10,000"],
                 ["AI engineer", "Not shown", "₹10.8 L", "₹16.2 L", "₹15.2 L", "5,900"],
                 ["Data scientist", "Not shown", "₹11.3&ndash;12.5 L", "₹15&ndash;16.5 L", "₹15.1&ndash;16.7 L", "62,300"]],
               "Average yearly pay in lakh rupees, AmbitionBox, 22 December 2026")
             + P("These are self-reported national averages, not Punjab figures and not what AST trainees earn. &ldquo;Not shown&rdquo; means AmbitionBox gave no figure for that band.")),
            ("What is the prompt engineering salary in India?",
             "Prompt engineers in India average ₹6.3 lakh a year on AmbitionBox, with ₹5.3 lakh in the first year and ₹8.3 lakh at 3&ndash;6 years. Flexiple, using 104 records, puts the median at ₹6.1 lakh. The top 10% earn more than ₹9 lakh on AmbitionBox.",
             P("Look at the sample size before you plan a career around the title. AmbitionBox counted 388 prompt engineer salaries against 62,300 for data scientists. Few people hold the job title, while many jobs now expect the skill. Prompting pays best when combined with software, data or knowledge of an industry.")),
            ("What jobs can you get after an AI course?",
             "The most realistic first jobs are Python developer, full stack developer, data analyst, junior AI developer and AI support or operations roles. Titles such as machine learning engineer and data scientist usually come after one to three years, or after a stronger maths and project background.",
             T(["Role", "What you do", "What interviews check"], [
                 ["AI / GenAI developer", "Build assistants, RAG systems and agents", "A deployed app, API skills, how you test answers"],
                 ["Full stack developer", "Build web apps, now often with AI features", "A live product, database design, GitHub history"],
                 ["Data analyst", "Turn data into reports and decisions", "SQL, Excel, charts, a clear explanation"],
                 ["Python developer", "Back-end services, scripts, automation", "Python basics, APIs, debugging"],
                 ["ML engineer", "Train, test and run models", "Statistics, model evaluation, deployment"]], "First jobs after an AI course")),
            ("How do you get your first AI job as a fresher?",
             "Build two or three projects that solve a real problem, put them online with clear notes, and practise explaining them aloud in five minutes. Then apply to smaller companies and internships as well as large ones. Employers forgive a small project more easily than a project you cannot explain.",
             OL("Choose one role from the table and read twenty job adverts for it", "List the five skills that appear most often", "Build two projects that use them, with a live link", "Write one page on what failed and what you changed", "Do mock interviews until the explanation feels easy", "Apply every week, and track replies in a sheet")
             + P("AST's <a href='programs.html'>AI Career Program</a> covers this with mock panels, referrals and placement support. It does not guarantee a job.")),
            ("Is AI hiring growing in India?",
             "Forecasts say yes. Bain expects 2.3 million AI job openings in India by 2027 with about 1.2 million trained people available. The World Economic Forum ranks AI and big data as the fastest-growing skill area worldwide. Entry-level roles remain competitive, so projects and communication still decide who is hired.",
             P("Read the figures and their limits in <a href='is-an-ai-course-worth-it.html'>is an AI course worth it?</a>")),
        ],
        "faqs": [
            ("Can a fresher become an AI engineer?", "Yes, though many start as Python or full stack developers and move across within one to three years. Deployed projects and clear explanations shorten that route."),
            ("Which AI job needs the least coding?", "Data analyst roles usually need the least: SQL, Excel and some Python. AI operations and content roles may need none, though they pay less and vary a lot by company."),
            ("Are there AI jobs in Punjab?", "Yes, though fewer than in Bengaluru or Gurugram. Look at software firms in Mohali, manufacturers starting to automate, and remote roles. AST also works with companies that want to open capability centres in Punjab."),
            ("Does AST Ventures guarantee placement?", "No. We provide a portfolio, interview preparation, mock panels and referrals in the AI Career Program. The hiring decision belongs to the employer."),
        ],
        "sources": ["ab_py", "ab_da", "ab_fs", "ab_pe", "ab_ml", "ab_ai", "ab_ds", "flex", "bain", "wef"], "courses": [],
        "related": ["is-an-ai-course-worth-it.html", "ai-vs-machine-learning-vs-data-science.html", "ai-course-in-jalandhar.html"],
    },
]
BY_FILE = {p["file"]: p for p in PAGES}
GROUPS = [("Courses", "Courses in Jalandhar"), ("Find your fit", "Find your fit"), ("Guides", "Guides")]
