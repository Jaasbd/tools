C = {}

C["ssc-hsc-gpa-calculator"] = dict(
  h1="SSC and HSC GPA Calculator Bangladesh with 4th Subject",
  tldr="To calculate SSC or HSC GPA in Bangladesh, convert each subject grade to its point (A+ 5.00, A 4.00, A- 3.50, B 3.00, C 2.00, D 1.00, F 0.00), add the points of the main subjects, add the 4th subject points above 2.00, and divide by the number of main subjects. Any F in a main subject gives 0.00.",
  bn_name="এসএসসি ও এইচএসসি জিপিএ ক্যালকুলেটর",
  bn_kw=["এসএসসি জিপিএ ক্যালকুলেটর", "এইচএসসি জিপিএ ক্যালকুলেটর", "জিপিএ হিসাব করার নিয়ম", "জিপিএ ক্যালকুলেটর বাংলাদেশ", "চতুর্থ বিষয়সহ জিপিএ হিসাব", "৪র্থ বিষয় জিপিএ ক্যালকুলেটর", "জিপিএ কিভাবে হিসাব করে", "এসএসসি রেজাল্ট জিপিএ হিসাব", "এইচএসসি রেজাল্ট জিপিএ হিসাব", "জিপিএ ৫ কিভাবে পাওয়া যায়", "গ্রেড পয়েন্ট হিসাব", "জিপিএ বের করার নিয়ম", "অনলাইন জিপিএ ক্যালকুলেটর", "এসএসসি গ্রেড পয়েন্ট তালিকা", "এইচএসসি গ্রেডিং সিস্টেম", "চতুর্থ বিষয়ের নম্বর কিভাবে যোগ হয়", "জিপিএ ক্যালকুলেটর বাংলা", "এসএসসি জিপিএ হিসাব ফ্রি", "জিপিএ ৫ এর হিসাব", "অতিরিক্ত বিষয়ের জিপিএ"],
  kw_extra=["how to calculate ssc gpa with 4th subject", "how to calculate hsc gpa", "ssc gpa calculation formula", "hsc gpa calculation formula bangladesh", "gpa calculator for ssc 2026", "grade point table bangladesh", "a plus 5.00 a 4.00 a minus 3.50", "4th subject rule ssc", "4th subject points above 2 explained", "gpa with 4th subject calculator", "gpa without 4th subject", "can gpa be more than 5", "what is gpa 5 in ssc", "what is gpa 4.5 grade", "f in 4th subject gpa", "fail in one subject gpa", "ssc marks to grade conversion", "marks to gpa bangladesh", "80 marks is which grade", "ssc result gpa calculation online", "subject wise gpa calculator", "gpa calculator for class 9 10", "hsc gpa calculator with optional subject", "ssc gpa kivabe hishab kore", "gpa calculator bangla", "4th subject gpa kivabe jog hoy", "gpa 5 kivabe pabo", "bangladesh board gpa calculator", "gpa to percentage bangladesh", "total gpa calculation for admission", "ssc hsc combined gpa"],
  what=[
    "GPA stands for Grade Point Average. In Bangladesh, the SSC and HSC examinations give each subject a letter grade, and each letter grade carries a fixed grade point. The final GPA is a single number out of 5.00 that summarises the whole result, and it is the number colleges, universities and employers look at first.",
    "The scale is A+ 5.00, A 4.00, A- 3.50, B 3.00, C 2.00, D 1.00 and F 0.00. A grade of F means failure in that subject. Under the standard rule, an F in any main (compulsory) subject makes the overall GPA 0.00, even if every other subject is excellent.",
    "The 4th subject (optional or additional subject) works differently. Only the points above 2.00 are added to the total of the main subjects, and the sum is still divided by the number of main subjects, not by the number including the 4th. So an A+ in the 4th subject adds 3.00 points, a B adds 1.00, and a C or lower adds nothing. This calculator applies exactly that rule, so you can check your result or plan which subject to pick as 4th before you sit the exam."
  ],
  steps=[
    ("Pick a grade for each subject", "Choose the letter grade you received, or expect to receive, for every main subject. The calculator converts each one to its grade point."),
    ("Add or remove subjects", "Match the number of main subjects in your group and class. Science, business studies and humanities groups can have different subject counts."),
    ("Mark one subject as 4th", "Select the subject you chose as additional. Only its points above 2.00 are added, and a low grade there never reduces your total."),
    ("Read the GPA", "The tool adds the main-subject points and the 4th subject bonus, divides by the number of main subjects, and shows the result rounded to two decimals."),
    ("Try other grades", "Change one grade at a time to see how much a single subject moves your GPA. This helps when planning a retake or improvement.")
  ],
  formula=dict(
    title="Grade points and the GPA formula",
    body=[
      "GPA = (sum of main subject grade points + 4th subject points above 2.00) / number of main subjects. The GPA is capped at 5.00 under the standard rule, and any F in a main subject gives 0.00.",
      "Per-subject marks ranges below are the commonly used ones for 100-mark subjects. Boards can publish conversions for other mark totals, so use your own marksheet as the final reference."
    ],
    table=[["Marks (of 100)", "Letter grade", "Grade point"], ["80 to 100", "A+", "5.00"], ["70 to 79", "A", "4.00"], ["60 to 69", "A-", "3.50"], ["50 to 59", "B", "3.00"], ["40 to 49", "C", "2.00"], ["33 to 39", "D", "1.00"], ["0 to 32", "F", "0.00"]]
  ),
  example=dict(
    title="Worked example with a 4th subject",
    body="A student has seven main subjects and one 4th subject. The grades are hypothetical.",
    rows=[["Bangla, English, Maths", "A (4.00), A- (3.50), A+ (5.00)"], ["Science, Social Science, Religion, ICT", "A (4.00), A- (3.50), A+ (5.00), A (4.00)"], ["Main subject total", "29.00 points"], ["4th subject", "A+ (5.00), so 5.00 - 2.00 = 3.00 bonus points"], ["Total with bonus", "29.00 + 3.00 = 32.00"], ["GPA with 4th subject", "32.00 / 7 = 4.57"], ["GPA without 4th subject", "29.00 / 7 = 4.14"]]
  ),
  tips=[
    "Check the number of main subjects for your group before calculating. Dividing by the wrong count is the most common cause of a mismatch with the board result.",
    "Choose your 4th subject from the subject where you expect at least a B. Anything below B adds nothing, so a strong 4th subject is worth more than a weak one.",
    "Do not average the letter grades. Always convert to points first, then add and divide.",
    "Remember the 4th subject cannot lower your GPA. A low grade there simply adds zero, so it is only a bonus.",
    "If one main subject is F, the standard result is 0.00. Use the calculator to see the impact, but follow the board's published result and rules for your exam.",
    "Round only at the end. Rounding each subject early can shift the final figure by a few hundredths.",
    "Keep the official marksheet as the source of truth. Use this tool for planning and double-checking, not as a replacement for the board result.",
    "For admission scoring, many universities use SSC and HSC GPA separately, so note both values rather than a combined average."
  ],
  usecases=[
    "SSC and HSC examinees checking a result before the official marksheet arrives",
    "Students deciding which subject to take as the 4th subject",
    "Parents and teachers estimating a child's GPA from class test grades",
    "Applicants filling university or college admission forms that ask for GPA",
    "Students planning how many grades they must raise to reach GPA 5.00"
  ],
  faqs=[
    ("What is the maximum GPA in SSC and HSC?", "The maximum GPA is 5.00. It needs A+ in every main subject. Even with a strong 4th subject bonus, the standard rule caps the final GPA at 5.00, so extra points cannot push the result above it."),
    ("How many subjects are counted in the GPA?", "The divisor is the number of main subjects in your group, which can differ between science, business studies and humanities. The 4th subject is not counted in the divisor. Check your registration or marksheet for the exact count before calculating."),
    ("Does a fail in the 4th subject make me fail?", "Under the usual rule, the 4th subject only adds bonus points, so a low grade there does not reduce the GPA. The tool treats it as adding zero. Always confirm special cases against your board's published rules."),
    ("Can I get GPA 5 with a B in some subject?", "Not by main subjects alone, because a B is 3.00 and drags the average below 5.00. A strong 4th subject adds bonus points, and the total is capped at 5.00, so a high 4th subject can sometimes compensate under the standard rule."),
    ("How is GPA different from CGPA?", "GPA here is the single Bangladesh board result out of 5.00 for SSC or HSC. CGPA is used in universities, on a 4.00 scale in most cases, and is weighted by course credits. The two scales should not be compared directly."),
    ("Should I enter marks or grades in the calculator?", "Enter grades. If you only have marks, convert each subject using the marks ranges in the table above or on your marksheet, then pick the matching letter grade. The calculator works from grade points, not raw marks."),
    ("Is this the official board result?", "No. It is a calculation aid that follows the standard grading rule. The official GPA is the one published by the education board and printed on your marksheet, and that always takes priority over any online calculator."),
    ("Why is my calculated GPA slightly different from my result?", "Common reasons are a different subject count, a wrong 4th subject selection, or rounding. Recheck that you entered the correct main subjects and that only one subject is marked as the 4th subject."),
    ("Does the same rule apply to HSC and SSC?", "Yes, the grade scale and the 4th subject rule are the same in principle for both. The subjects and the number of main subjects differ by level and group, so enter your own list of subjects."),
    ("Can I use this to estimate before results are published?", "Yes. Enter the grades you expect and see the projected GPA. Treat it as an estimate only, because actual grades depend on marks and the board's scoring.")
  ],
  sources=[("Bangladesh Education Board Results", "https://www.educationboardresults.gov.bd"), ("Ministry of Education Bangladesh", "https://moedu.gov.bd")],
  related=["cgpa-calculator", "admission-marks-calculator", "formula-sheet", "class-routine-maker"],
)

C["cgpa-calculator"] = dict(
  h1="CGPA Calculator for University Students (4.00 Scale)",
  tldr="CGPA is your credit-weighted average grade point. Multiply each course's credits by its grade point, add all those products, then divide by the total credits attempted. Most Bangladeshi universities use a 4.00 scale, but retake and failed-course rules vary, so match your calculation to your own university's policy.",
  bn_name="সিজিপিএ ক্যালকুলেটর",
  bn_kw=["সিজিপিএ ক্যালকুলেটর", "সিজিপিএ হিসাব করার নিয়ম", "সিজিপিএ কিভাবে হিসাব করে", "ইউনিভার্সিটি সিজিপিএ ক্যালকুলেটর", "জাতীয় বিশ্ববিদ্যালয় সিজিপিএ", "এনইউ সিজিপিএ হিসাব", "ক্রেডিট অনুযায়ী সিজিপিএ", "সিজিপিএ ও জিপিএ পার্থক্য", "সেমিস্টার জিপিএ হিসাব", "টার্ম জিপিএ ক্যালকুলেটর", "প্রাইভেট ইউনিভার্সিটি সিজিপিএ", "সিজিপিএ ৪ স্কেল", "সিজিপিএ বাড়ানোর উপায়", "রিটেক করলে সিজিপিএ", "সিজিপিএ বের করার সূত্র", "অনার্স সিজিপিএ হিসাব", "সিজিপিএ অনলাইন হিসাব", "গ্রেড পয়েন্ট ও ক্রেডিট হিসাব", "ডিগ্রি রেজাল্ট সিজিপিএ", "সিজিপিএ ক্যালকুলেটর বাংলা"],
  kw_extra=["cgpa calculator bangladesh", "how to calculate cgpa", "cgpa calculation formula", "cgpa calculator 4.00 scale", "nu cgpa calculation honours", "national university cgpa calculator", "private university cgpa calculator", "cgpa calculator with credits", "credit weighted gpa calculator", "semester gpa to cgpa", "tgpa to cgpa", "how to calculate cgpa from sgpa", "cgpa after retake", "cgpa with failed course", "cgpa improvement calculator", "what cgpa do i need for 3.5", "cgpa to percentage bangladesh", "cgpa 3.5 means what", "cgpa vs gpa difference", "cgpa of 4.00 how", "university grading scale bangladesh", "grade point 3.75 which grade", "average cgpa calculator", "cgpa kivabe hishab kore", "cgpa kivabe barano jay", "cgpa calculator for bsc", "cgpa calculator for bba", "cgpa calculator for engineering student", "target cgpa calculator", "total credits cgpa formula", "gpa credit hour calculator"],
  what=[
    "CGPA means Cumulative Grade Point Average. It summarises your performance across all the courses you have completed at a university, giving more weight to courses with more credits. A 3-credit course counts three times as much as a 1-credit lab, so one heavy course can move your CGPA more than several light ones.",
    "The calculation is straightforward. For every course, multiply credits by the grade point you earned to get quality points. Add all quality points together and divide by the total number of credits. Most public and private universities in Bangladesh use a 4.00 maximum scale, where 4.00 is the top grade point.",
    "Universities differ in the details. Some count only the best attempt of a retaken course, some include every attempt, and some exclude courses with an F from the credit total while others keep them in. The grade point attached to each letter also differs between institutions, so always enter the grade point printed on your own transcript. This tool does the weighted arithmetic and leaves those policy choices to you by letting you add or remove rows."
  ],
  steps=[
    ("List your courses", "Add one row per course. Use the course list from your transcript or grade sheet so nothing is missed."),
    ("Enter credits for each", "Type the credit value of the course, such as 3 for a theory course or 1.5 for a lab. Decimals are fine."),
    ("Enter the grade point", "Use the grade point your university awarded, for example 3.75 or 4.00, not the letter grade or marks."),
    ("Apply your retake policy", "Remove rows for failed or replaced attempts if your university excludes them. Keep them if it counts every attempt."),
    ("Read the CGPA", "The tool shows total credits, total quality points and the final CGPA to two decimals.")
  ],
  formula=dict(
    title="CGPA formula and a sample grade scale",
    body=[
      "CGPA = sum of (course credits x grade point) / sum of course credits. The same formula gives a single-semester GPA if you only enter that semester's courses.",
      "The table below shows a commonly seen 4.00 scale. It is an illustration only. Universities publish their own letter grades and mark ranges, so use the scale from your university's grading policy."
    ],
    table=[["Letter grade", "Typical grade point"], ["A+", "4.00"], ["A", "3.75"], ["A-", "3.50"], ["B+", "3.25"], ["B", "3.00"], ["B-", "2.75"], ["C+", "2.50"], ["C", "2.25"], ["D", "2.00"], ["F", "0.00"]]
  ),
  example=dict(
    title="Worked CGPA example",
    body="A student has finished five courses in a term. The numbers are hypothetical.",
    rows=[["Course 1", "3 credits x 3.75 = 11.25"], ["Course 2", "3 credits x 3.50 = 10.50"], ["Course 3", "3 credits x 4.00 = 12.00"], ["Lab course", "1.5 credits x 3.00 = 4.50"], ["Course 5", "3 credits x 3.25 = 9.75"], ["Total credits", "13.5"], ["Total quality points", "48.00"], ["CGPA", "48.00 / 13.5 = 3.56"]]
  ),
  tips=[
    "Enter the grade point, not the letter or the percentage. Different universities map the same letter to different points.",
    "Do not average semester GPAs unless every semester had the same total credits. Use total quality points over total credits instead.",
    "Check how your university treats retakes before deciding which rows to keep. This is the most common reason for a mismatch.",
    "Non-credit or pass/fail courses usually do not enter the CGPA. Leave them out unless your policy says otherwise.",
    "Use the tool to plan. Enter your target grades for next term to see what CGPA you could reach.",
    "Credits can be decimals such as 1.5 or 0.75. Type them exactly as on your grade sheet.",
    "Keep your official transcript as the final reference. Online calculators cannot know every university-specific rule.",
    "Check the scale. If your university uses a 4.00 scale, do not mix in marks from a 5.00 scale such as SSC or HSC GPA."
  ],
  usecases=[
    "University students tracking progress after each semester",
    "Students checking eligibility for scholarships, stipends or honours lists",
    "Final-year students preparing job or higher-study applications that ask for CGPA",
    "Students planning retakes to improve a low CGPA",
    "Advisers and parents estimating a result before the transcript is issued"
  ],
  faqs=[
    ("What is a good CGPA in Bangladesh?", "It depends on the university, program and goal. Scholarships, honours lists and employers set their own cutoffs, often published in their circulars. Check the specific requirement instead of relying on a general number, and compare against the 4.00 scale only."),
    ("What is the difference between SGPA, TGPA and CGPA?", "SGPA or TGPA is the average for one semester or term, while CGPA is the running average across all terms. Both use the same credit-weighted formula. CGPA simply includes every course you have counted so far."),
    ("How do I calculate CGPA from semester GPAs?", "Multiply each semester GPA by that semester's total credits, add the results, and divide by the grand total credits. A plain average of semester GPAs is only correct when every semester had equal credits."),
    ("How does a retake change CGPA?", "It depends on your university. Some replace the old grade with the new one, some average the attempts, and some count both. Remove or keep rows in the calculator to match your policy, then compare with your transcript."),
    ("Are failed courses included in CGPA?", "Policies differ. Some universities include an F with 0.00 points in the credit total, which lowers CGPA, and others exclude failed attempts after a pass in the retake. Follow your university rule and edit the rows to match."),
    ("Can I convert CGPA to a percentage?", "There is no single official formula. Some employers or foreign universities publish their own conversion. Ask the institution that needs it, and use the method they specify rather than an unofficial multiplier."),
    ("Does the National University use the same formula?", "The credit-weighted idea is the same, but NU programs have their own grading tables and result rules for honours, degree and masters. Enter the grade points given on your NU result or marksheet."),
    ("Why is my CGPA different from the transcript?", "Usually the cause is retake handling, a missed course, a wrong credit value, or rounding. Compare your rows with the transcript line by line, and make sure you used grade points rather than letters."),
    ("What is the highest possible CGPA?", "On a 4.00 scale, the top is 4.00, which needs the highest grade point in every course. Some institutions use other scales, so check your own grading policy before comparing numbers."),
    ("Can I use decimals for credits?", "Yes. Many universities assign 1.5 credits to labs and 3 credits to theory courses. Enter the exact credit value from your course list, and the weighted total will be correct.")
  ],
  sources=[("National University Bangladesh", "https://www.nu.ac.bd"), ("University Grants Commission of Bangladesh", "https://www.ugc.gov.bd")],
  related=["ssc-hsc-gpa-calculator", "admission-marks-calculator", "cv-generator", "class-routine-maker"],
)

C["admission-marks-calculator"] = dict(
  h1="Admission Marks Calculator: Weighted Score and MCQ Marking",
  tldr="Admission score is a weighted sum: take each component (SSC GPA, HSC GPA, written or MCQ test), divide by its maximum, multiply by the weight in your university's circular, and add. For MCQ, marks equal correct answers minus the penalty for each wrong answer. Always take weights and penalties from the official circular.",
  bn_name="ভর্তি পরীক্ষার নম্বর ক্যালকুলেটর",
  bn_kw=["ভর্তি পরীক্ষার নম্বর ক্যালকুলেটর", "এডমিশন মার্কস ক্যালকুলেটর", "এমসিকিউ নেগেটিভ মার্কিং হিসাব", "নেগেটিভ মার্কিং ক্যালকুলেটর", "ভর্তি পরীক্ষার মেধা স্কোর", "মেধা তালিকা নম্বর হিসাব", "বিশ্ববিদ্যালয় ভর্তি নম্বর বণ্টন", "এসএসসি এইচএসসি জিপিএ ভর্তি নম্বর", "ভর্তি পরীক্ষার রেজাল্ট হিসাব", "ভুল উত্তরে ০.২৫ কাটা", "ভর্তি পরীক্ষা মার্কস হিসাব", "মেডিকেল ভর্তি নম্বর হিসাব", "ইউনিভার্সিটি এডমিশন স্কোর", "জিপিএ ও পরীক্ষার নম্বর যোগ", "এমসিকিউ মার্কস কিভাবে হিসাব করে", "ভর্তি পরীক্ষায় পাস নম্বর", "ওয়েটেড স্কোর ক্যালকুলেটর", "প্রশ্নের মান ও ঋণাত্মক নম্বর", "গুচ্ছ ভর্তি পরীক্ষা নম্বর হিসাব", "ভর্তি পরীক্ষা মেধাক্রম হিসাব"],
  kw_extra=["admission marks calculator bangladesh", "university admission score calculator", "mcq negative marking calculator", "negative marking 0.25 calculator", "how to calculate admission marks", "admission test merit score", "ssc hsc gpa weight admission", "weighted admission score formula", "gst admission marks calculator", "cluster admission marks calculation", "medical admission marks calculator", "engineering admission marks calculator", "bcs style negative marking", "mcq marks with wrong answers", "how much marks lost for wrong answer", "admission circular weight explained", "total admission marks formula", "converting gpa to marks admission", "ssc gpa 5 marks in admission", "hsc gpa marks in admission", "pass marks admission test", "what is merit score", "admission mark calculation kivabe hoy", "negative marking kivabe kate", "admission result calculator", "mcq score calculator", "exam marks with penalty", "admission test preparation score tracker", "mock test score calculator", "unit wise admission marks", "admission test mark distribution"],
  what=[
    "An admission score is the single number a university uses to rank applicants. Most Bangladeshi universities build it from several parts: SSC GPA, HSC GPA, and marks from an admission test that may be written, MCQ or both. Each part is given a weight, meaning the number of marks it contributes to the total.",
    "Because the weights are decided by each university and often differ by faculty or unit, no universal formula exists. The method is always the same, however. Convert each component to its share: divide your result by its maximum, multiply by its weight, and add the parts. The total is your admission score.",
    "Many tests also use negative marking in MCQ sections. Each correct answer earns one mark and each wrong answer deducts a fixed fraction, commonly 0.25 in many tests, but it is set by the circular. Unanswered questions normally score zero. This tool handles both calculations so you can check practice tests, estimate your merit position, and decide how risky guessing is. Use the official circular for the final weights."
  ],
  steps=[
    ("Collect the circular", "Download the admission circular for your university and unit. Note the weight of each part and the test total."),
    ("Enter your marks", "Type your SSC GPA, HSC GPA and test marks along with the maximum value of each, such as 5.00 for GPA."),
    ("Set the weights", "Enter the marks each component contributes to the total, exactly as the circular describes."),
    ("Calculate MCQ marks", "For MCQ, enter correct answers, wrong answers and the penalty per wrong answer to get net marks."),
    ("Read the total", "The tool shows the contribution of each part and the final admission score so you can compare it with last year's cutoffs.")
  ],
  formula=dict(
    title="Formulas used",
    body=[
      "Weighted component = (your result / maximum result) x weight. Admission score = sum of all weighted components. MCQ net marks = correct answers - (wrong answers x penalty per wrong answer).",
      "The table lists what to take from the circular. The values in the example are only for demonstration, because each university publishes its own numbers each year."
    ],
    table=[["Item", "Where to find it", "Used for"], ["Weight of SSC GPA", "Admission circular", "Weighted component"], ["Weight of HSC GPA", "Admission circular", "Weighted component"], ["Test total marks", "Admission circular", "Scaling the test score"], ["MCQ penalty", "Admission circular or exam instructions", "Net MCQ marks"], ["Minimum eligibility", "Admission circular", "Checking qualification"]]
  ),
  example=dict(
    title="Worked example with hypothetical weights",
    body="Assume a circular gives SSC GPA 15 marks, HSC GPA 25 marks and the admission test 60 marks. The student scored SSC 4.80, HSC 4.60 and 72 out of 100 in the test.",
    rows=[["SSC part", "4.80 / 5.00 x 15 = 14.40"], ["HSC part", "4.60 / 5.00 x 25 = 23.00"], ["Test part", "72 / 100 x 60 = 43.20"], ["Admission score", "14.40 + 23.00 + 43.20 = 80.60 out of 100"], ["MCQ section", "100 questions: 78 correct, 14 wrong, 8 blank, penalty 0.25"], ["MCQ net marks", "78 - (14 x 0.25) = 78 - 3.50 = 74.50"]]
  ),
  tips=[
    "Read the weights from the circular of the exact unit you are applying to. The same university can use different weights for different units.",
    "Check whether the test marks are scaled. Some circulars use the raw test score and others convert it to a different total.",
    "Verify the MCQ penalty. It is common to see 0.25 per wrong answer, but a circular can use another value, or none.",
    "Do not assume blank answers are penalised. In most tests an unanswered question scores zero, but confirm in the instructions.",
    "Use previous years' cutoffs only as a rough guide. Seat numbers, applicants and difficulty change every year.",
    "Keep full precision until the end. Rounding each component early can change your final score by a small amount.",
    "Practise with timed mock tests and calculate net marks each time to learn how much guessing helps or hurts you.",
    "Check eligibility rules separately, such as minimum GPA or required subjects. A high score does not help if you do not qualify."
  ],
  usecases=[
    "University admission candidates estimating their merit score",
    "Students practising with MCQ mock tests that use negative marking",
    "Coaching centres and teachers marking practice papers",
    "Parents comparing options across different universities and units",
    "Applicants checking if a risky guess is worth it under a given penalty"
  ],
  faqs=[
    ("How is negative marking calculated in MCQ?", "Subtract the penalty for each wrong answer from your correct answers. With 0.25 penalty, 60 correct and 16 wrong gives 60 - 4 = 56. The penalty value comes from the exam instructions, so confirm it before you rely on the result."),
    ("Is it worth guessing with negative marking?", "It depends on the penalty and how many options you can eliminate. With four options and a 0.25 penalty, the break-even chance of being right is one in five, so a blind guess (one in four) is slightly positive on average and eliminating an option helps more. Check your circular for the exact penalty."),
    ("Do unanswered questions lose marks?", "In most tests, a blank answer scores zero and is not penalised, while a wrong answer loses the penalty. Some exams differ, so read the instructions printed on the question paper or in the circular."),
    ("What if the circular uses percentages rather than marks?", "Treat the percentage as the weight out of 100. For example, 20 percent for HSC means a weight of 20 marks. Then use the same formula: result divided by maximum, multiplied by weight, summed across components."),
    ("Can I use this for medical or engineering admission?", "Yes, as long as you enter the weights and totals from that specific circular. Those admissions often add extra parts or minimum subject requirements, so check the official rules for eligibility as well as scoring."),
    ("Does the tool include the latest admission rules?", "No. It does not store any university's current rules or fees. You enter the weights yourself, which keeps the calculation correct for any year, as long as you copy them accurately from the circular."),
    ("How do I convert GPA to admission marks?", "Divide your GPA by the maximum, which is 5.00 for SSC and HSC, and multiply by the weight given for it. For example, 4.50 out of 5.00 with a weight of 20 gives 18 marks."),
    ("Why does my score differ from the university's published score?", "Common causes are a different weight, a scaled test score, a grade-based bonus, or rounding. Compare each component with the circular, and check whether the university applies extra rules such as quota or subject-specific bonuses."),
    ("What is a merit score?", "A merit score is the final number used to rank applicants for seats. Higher scores rank first. Whether you get a seat also depends on the number of seats and how other applicants score that year."),
    ("Can I calculate the score before the result is published?", "Yes. Use your expected test marks to estimate a range, for example a best case and a worst case. Treat it only as a planning estimate, because the actual marks decide the outcome.")
  ],
  sources=[("University Grants Commission of Bangladesh", "https://www.ugc.gov.bd"), ("Bangladesh Education Board Results", "https://www.educationboardresults.gov.bd")],
  related=["ssc-hsc-gpa-calculator", "cgpa-calculator", "formula-sheet", "cv-generator"],
)

C["class-routine-maker"] = dict(
  h1="Class Routine Maker: Create and Print a Weekly Timetable",
  tldr="A class routine is a weekly grid of days and periods showing which subject or activity happens when. With this free maker, set the days and periods, type subjects and times into the cells, and print or save the result as PDF. The routine stays in your browser and is never uploaded.",
  bn_name="ক্লাস রুটিন মেকার",
  bn_kw=["ক্লাস রুটিন মেকার", "ক্লাস রুটিন তৈরি", "অনলাইন রুটিন মেকার", "সাপ্তাহিক ক্লাস রুটিন", "স্কুল রুটিন বানানোর নিয়ম", "পড়ার রুটিন তৈরি", "স্টাডি রুটিন প্রিন্ট", "কলেজ ক্লাস রুটিন", "বিশ্ববিদ্যালয় ক্লাস রুটিন", "রুটিন বানানোর অ্যাপ", "পরীক্ষার পড়ার রুটিন", "সাপ্তাহিক রুটিন ছক", "দৈনিক পড়ার রুটিন", "ক্লাস রুটিন পিডিএফ", "রুটিন প্রিন্ট করার ফ্রি টুল", "শিক্ষার্থীদের রুটিন", "রুটিন ডিজাইন", "ক্লাস টাইমটেবিল", "সপ্তাহের রুটিন", "ফ্রি রুটিন জেনারেটর"],
  kw_extra=["class routine maker online", "weekly class routine maker", "school routine maker", "college class routine template", "university class routine maker", "timetable maker online free", "weekly timetable maker printable", "study routine maker", "study routine for ssc", "study routine for hsc", "exam preparation routine maker", "daily routine maker student", "printable class routine pdf", "class routine pdf download", "class schedule maker", "class timetable generator", "routine maker without login", "routine maker for teachers", "routine for coaching center", "how to make a class routine", "how to make a study routine", "sunday to thursday routine", "class routine template word", "routine kivabe banabo", "class routine banano", "study routine banano online", "free routine maker bangladesh", "timetable with breaks", "weekly planner for students", "school period timetable", "routine maker print a4"],
  what=[
    "A class routine, also called a timetable, is a weekly grid with days along one side and time slots or periods along the other. Each cell holds the subject, teacher, room or activity for that slot. A clear routine helps students arrive prepared, helps teachers avoid clashes, and lets families plan travel and study time around the week.",
    "This tool gives you an editable grid. You choose the days and the number of periods, click a cell, and type. Add period times in the header so the routine shows both what and when. Everything you enter is stored in your own browser, so you can come back and edit later, and nothing is uploaded to a server.",
    "The same grid works for several purposes. Schools and colleges use it for class periods, university students use it to track courses and labs, and exam candidates use it as a personal study plan with blocks for each subject. When it is ready, use Print and choose Save as PDF to share the routine or stick a paper copy on the wall."
  ],
  steps=[
    ("Choose days and periods", "Set the days you need, for example Sunday to Thursday, and the number of periods or time blocks per day."),
    ("Add period times", "Type the start and end time of each period in the header row so the grid shows exact timings."),
    ("Fill in subjects", "Click a cell and type the subject, room or teacher. Short labels keep the printed page readable."),
    ("Add breaks and prayer time", "Mark recess, lunch or prayer breaks as separate slots so the day looks realistic and balanced."),
    ("Print or save as PDF", "Press Print, select A4, and choose Save as PDF as the printer to keep a copy or share it.")
  ],
  formula=dict(
    title="Planning the grid",
    body=[
      "Day length = number of periods x period length + break time. Total weekly slots = days x periods per day. Use these quick sums to check that your routine fits the available school or study hours.",
      "The table shows a sample layout for a school-style day. The subjects and times are placeholders to show the structure, not a prescribed routine."
    ],
    table=[["Period", "Time", "Sunday", "Monday"], ["1", "09:00 - 09:45", "Bangla", "English"], ["2", "09:45 - 10:30", "Maths", "Science"], ["3", "10:30 - 11:15", "English", "Maths"], ["Break", "11:15 - 11:35", "Recess", "Recess"], ["4", "11:35 - 12:20", "Science", "Bangla"], ["5", "12:20 - 13:05", "ICT", "Religion"], ["6", "13:05 - 13:50", "Social Science", "Games"]]
  ),
  example=dict(
    title="Worked example: time and slot planning",
    body="A class runs six periods of 45 minutes with one 20-minute break, five days a week, starting at 09:00.",
    rows=[["Teaching time per day", "6 x 45 = 270 minutes (4 hours 30 minutes)"], ["Break time", "20 minutes"], ["Total day length", "270 + 20 = 290 minutes (4 hours 50 minutes)"], ["Finish time", "09:00 + 4 h 50 min = 13:50"], ["Weekly slots", "5 days x 6 periods = 30 slots"], ["Maths with 5 periods a week", "5 of 30 slots, about one sixth of teaching time"]]
  ),
  tips=[
    "Put harder subjects in the earlier periods when students are fresher, and lighter or practical subjects later in the day.",
    "Avoid placing the same subject in consecutive periods for the whole week. Spread subjects so every day has variety.",
    "For a personal study routine, plan short blocks of 40 to 50 minutes with a 10-minute break rather than one long session.",
    "Leave one weekly slot free for revision or catch-up so a missed class does not break the whole plan.",
    "Use short labels or abbreviations such as Ban, Eng, Math so text fits when printed.",
    "Print a test copy first and check that it fits A4. Landscape orientation usually suits wide routines with many periods.",
    "Because the routine is saved in the browser, clearing site data removes it. Save a PDF copy as a backup.",
    "Review the routine after two weeks and adjust slots that do not work in practice."
  ],
  usecases=[
    "School teachers preparing the weekly period plan for a class",
    "University students organising lectures, labs and tutorials",
    "SSC, HSC and admission candidates building a daily study schedule",
    "Parents planning home study and tuition time for children",
    "Coaching centres and tutors publishing a batch schedule"
  ],
  faqs=[
    ("How many periods should a school routine have?", "There is no single rule, because it depends on the school's hours and the education authority's guidance. Many routines use five to seven periods with a break. Use your institution's official timetable rules when making the real routine."),
    ("Can I use it as a study routine?", "Yes. Rename the periods as study blocks, fill in subjects such as Maths or Physics, and add breaks. A routine with clear blocks is easier to follow than a loose list of goals."),
    ("Does it work on a phone?", "It works in a mobile browser, though a larger screen is easier for editing a wide grid. Printing is usually simpler from a computer, but you can also save a PDF from a phone using the Print option."),
    ("Will my routine be lost if I close the tab?", "No. It is saved in the browser on that device and loads again next time. It can be lost if you clear site data or use a private window, so save a PDF copy for safety."),
    ("Can I print it in landscape?", "Yes. In the print dialog, choose landscape orientation and A4 paper. Landscape gives more width for many periods or long subject names."),
    ("Can several teachers share one routine?", "The routine is stored on one device, so sharing means exporting. Print it to PDF and send the file, or print copies. Each person can then keep or edit their own copy."),
    ("How do I add a prayer or lunch break?", "Use a normal slot for it. Type Break, Lunch or Prayer into the cell and set its time in the header. That keeps the other periods' times accurate."),
    ("Can I make a university routine with labs?", "Yes. Add the lab as a longer block by using adjacent periods or by writing the combined time in a single cell. Include course codes if there is space."),
    ("What is the best day order for a routine?", "Follow your institution's week. Many schools in Bangladesh run Sunday to Thursday, but some include Saturday, so choose the days that match your calendar."),
    ("Is the tool free and without sign-up?", "Yes. You do not need an account or an email. Open the page, build the routine, and print. Your data stays in your browser.")
  ],
  sources=[("Ministry of Education Bangladesh", "https://moedu.gov.bd"), ("Bangladesh Education Board Results", "https://www.educationboardresults.gov.bd")],
  related=["formula-sheet", "ssc-hsc-gpa-calculator", "bangla-alphabet-chart", "cv-generator"],
)

C["bangla-alphabet-chart"] = dict(
  h1="Bangla Alphabet Chart (Ottoborno Sheet) Printable for Kids",
  tldr="The Bangla alphabet (borno mala) is taught as 11 vowels (shorborno) and 39 consonants (benjonborno), plus kar vowel signs and the digits ০ to ৯. This free chart shows them all on one printable A4 sheet, with an English alphabet tab, so children can practise reading and writing at home or school.",
  bn_name="বাংলা বর্ণমালা চার্ট",
  bn_kw=["বাংলা বর্ণমালা চার্ট", "অ আ ই ঈ চার্ট", "বর্ণমালা প্রিন্ট", "বাংলা বর্ণমালা ছবি", "স্বরবর্ণ ব্যঞ্জনবর্ণ তালিকা", "বাংলা বর্ণমালা pdf", "শিশুদের বর্ণমালা শেখা", "বাংলা অক্ষর শেখার চার্ট", "ক খ গ ঘ চার্ট", "বাংলা সংখ্যা ১ ২ ৩ চার্ট", "বাংলা স্বরবর্ণ ১১টি", "বাংলা ব্যঞ্জনবর্ণ ৩৯টি", "কার চিহ্ন তালিকা", "স্বরচিহ্ন আ কার ই কার", "বাংলা ও ইংরেজি বর্ণমালা", "বর্ণমালা শিট প্রিন্ট", "প্রথম শ্রেণির বর্ণমালা", "বাংলা বর্ণমালা শেখানোর উপায়", "অক্ষর পরিচিতি চার্ট", "বাংলা বর্ণমালা ডাউনলোড"],
  kw_extra=["bangla alphabet chart", "bangla alphabet chart printable", "bangla borno mala chart", "ottoborno sheet", "ottoborno chart pdf", "bangla alphabet for kids", "bangla vowels and consonants", "how many letters in bangla alphabet", "bangla shorborno benjonborno", "bangla kar chart", "bangla numbers chart 1 to 100", "bangla digits 0 to 9", "english alphabet chart printable", "a to z chart for kids", "alphabet chart a4 print", "bangla alphabet worksheet", "bangla letter tracing", "teach bangla letters to children", "bangla alphabet for class 1", "preschool bangla alphabet", "bangla alphabet with pictures", "bangla varnamala print", "bengali alphabet chart", "bengali vowels consonants chart", "bengali alphabet printable pdf", "borno porichoy chart", "bangla alphabet learning sheet", "ek theke dosh bangla", "bangla borno shikha", "kar chinho list bangla", "bangla and english alphabet together"],
  what=[
    "The Bangla alphabet, called borno mala, is the set of letters used to write the Bangla language. In school it is taught in two main groups: shorborno (vowels) and benjonborno (consonants). Alongside these, children learn kar signs, which are the vowel marks that attach to a consonant, and the Bangla digits.",
    "As commonly taught, Bangla has 11 vowels and 39 consonants. The vowels are অ, আ, ই, ঈ, উ, ঊ, ঋ, এ, ঐ, ও and ঔ. The consonant set runs from ক to হ, and also includes ড়, ঢ়, য় and the signs ৎ, ং, ঃ and ঁ as taught in primary books. A chart that puts all of this on one page lets a child see the whole system at once.",
    "This tool gives you a clean ottoborno sheet with vowels, consonants, vowel signs and digits, plus a second tab with the English alphabet. Press Print and choose A4 to get a sheet for the wall, a school bag or a home practice folder. Different textbooks may group or order a few letters slightly differently, so follow your child's school book if it differs from the chart."
  ],
  steps=[
    ("Open the Bangla tab", "Start with the vowel and consonant chart. Review the full set of letters before printing."),
    ("Switch to English if needed", "Use the second tab for the English A to Z sheet, useful for children learning both scripts together."),
    ("Press Print", "Click the Print button to open your browser's print dialog."),
    ("Choose A4 and quality", "Select A4 paper, and use a normal or high-quality print mode so the letters stay sharp."),
    ("Place it where kids see it", "Stick the sheet on a wall near the study table, or laminate it for repeated use.")
  ],
  formula=dict(
    title="Vowels, kar signs and digits at a glance",
    body=[
      "Shorborno (vowels): 11 letters. Benjonborno (consonants): 39 symbols as listed in the tool. Together that makes 50 letters for a child to learn, along with the kar signs and the digits.",
      "The first table shows each vowel with its kar sign (the form it takes when attached to a consonant). The vowel অ has no visible sign. Below it are the digits with their English forms and spoken names."
    ],
    table=[["Vowel", "Kar sign", "Example with ক"], ["অ", "(no sign)", "ক"], ["আ", "া", "কা"], ["ই", "ি", "কি"], ["ঈ", "ী", "কী"], ["উ", "ু", "কু"], ["ঊ", "ূ", "কূ"], ["ঋ", "ৃ", "কৃ"], ["এ", "ে", "কে"], ["ঐ", "ৈ", "কৈ"], ["ও", "ো", "কো"], ["ঔ", "ৌ", "কৌ"], ["Digit", "English", "Name"], ["০", "0", "শূন্য"], ["১", "1", "এক"], ["২", "2", "দুই"], ["৩", "3", "তিন"], ["৪", "4", "চার"], ["৫", "5", "পাঁচ"], ["৬", "6", "ছয়"], ["৭", "7", "সাত"], ["৮", "8", "আট"], ["৯", "9", "নয়"]]
  ),
  example=dict(
    title="Example: a 10-day practice plan",
    body="A child learns the 50 letters (11 vowels and 39 consonants) at a steady pace using the printed chart.",
    rows=[["Total letters to learn", "11 + 39 = 50"], ["Pace", "5 new letters a day"], ["Days needed", "50 / 5 = 10 days"], ["Days 1 to 3", "Vowels in groups of 4, 4 and 3"], ["Days 4 to 10", "Consonants, about 5 or 6 per day"], ["Daily routine", "Read the chart aloud, trace 5 letters, revise the previous day"]]
  ),
  tips=[
    "Teach a few letters at a time, and revise the previous day's letters before adding new ones. Short daily sessions work better than one long session.",
    "Say each letter aloud while pointing to it. Connecting the sound with the shape helps memory.",
    "Use the chart together with real words, such as আ for আম and ই for ইলিশ, so letters feel meaningful.",
    "Let the child trace letters with a finger first, then a pencil, before writing independently.",
    "Teach kar signs after the vowels are familiar. Show how ক becomes কা, কি and কু to make the pattern clear.",
    "Print on sturdy paper or laminate the sheet. Kids handle it a lot and it will last longer.",
    "Check the school's textbook for how it orders or groups letters, and match the chart's use to that book.",
    "Praise effort, not speed. Children learn letters at different rates, and confidence matters as much as accuracy."
  ],
  usecases=[
    "Parents teaching pre-primary and class one children at home",
    "Primary and kindergarten teachers who need a classroom wall chart",
    "Tutors preparing practice sheets for young learners",
    "Adults and non-Bangla speakers learning to read the script",
    "Schools and NGOs printing learning material for literacy programs"
  ],
  faqs=[
    ("How many letters are there in the Bangla alphabet?", "Bangla is taught with 11 vowels and 39 consonants, making 50 letters, plus vowel signs and digits. Some books list a few extra forms or compound letters separately, so check your child's textbook for the exact grouping."),
    ("What is the difference between shorborno and benjonborno?", "Shorborno are vowels, which can be pronounced on their own, such as অ and আ. Benjonborno are consonants, such as ক and খ, which are usually pronounced with a vowel sound attached. Children learn both groups together."),
    ("What are kar signs?", "Kar signs are the shapes vowels take when attached to a consonant. For example, the vowel আ becomes া, so ক plus া gives কা. The vowel অ has no visible kar sign."),
    ("At what age should a child start learning the alphabet?", "Children often begin recognising letters in pre-primary years, but readiness varies. Start with play and short sessions, and follow your child's pace and the school's guidance instead of pushing a fixed age."),
    ("Does the chart include Bangla digits?", "Yes. The chart shows the digits from ০ to ৯. Practising them next to the letters helps children read page numbers, dates and prices in Bangla books."),
    ("Can I print the English alphabet too?", "Yes. The second tab has an English A to Z sheet. This is useful for children learning both scripts in school, and you can print each tab as its own A4 page."),
    ("Which paper size and mode is best?", "A4 in portrait works well, with a normal or high print quality. If the letters look faint, check the printer settings for ink saving and turn it off."),
    ("Can adults use this to learn Bangla?", "Yes. Learners can use the sheet to learn letter shapes and vowel signs, and then practise with short words. For pronunciation, listening to a native speaker or a teacher helps alongside the chart."),
    ("Why do some books show different letter orders?", "Textbooks and publishers may group a few letters differently, for example the placement of ং, ঃ and ঁ. The chart follows a common teaching layout, so use your school book as the final reference."),
    ("Is it free to print for school use?", "The tool is free to use and print. For classroom use, print as many copies as needed. If you want to redistribute widely in a program, review the site's terms.")
  ],
  sources=[("National Curriculum and Textbook Board, Bangladesh", "https://www.nctb.gov.bd"), ("Ministry of Education Bangladesh", "https://moedu.gov.bd")],
  related=["class-routine-maker", "formula-sheet", "ssc-hsc-gpa-calculator", "application-generator"],
)

C["formula-sheet"] = dict(
  h1="Math and Physics Formula Sheet for SSC and HSC (Printable)",
  tldr="This free formula sheet collects the most used SSC and HSC formulas in algebra, geometry, trigonometry, mensuration and basic physics on one searchable, printable page. Filter by topic, copy a formula, or print a clean copy for revision. It covers common formulas, not the full syllabus.",
  bn_name="গণিত ও পদার্থবিজ্ঞান সূত্র তালিকা",
  bn_kw=["গণিতের সূত্র তালিকা", "এসএসসি গণিত সূত্র", "এইচএসসি পদার্থবিজ্ঞান সূত্র", "ম্যাথ ফর্মুলা বাংলা", "সূত্র শিট প্রিন্ট", "বীজগণিতের সূত্র", "জ্যামিতির সূত্র", "ত্রিকোণমিতির সূত্র", "পরিমিতির সূত্র", "পদার্থবিজ্ঞানের সূত্র", "পাইথাগোরাসের সূত্র", "ক্ষেত্রফলের সূত্র", "আয়তনের সূত্র", "সমীকরণের সূত্র", "গতির সূত্র", "ওহমের সূত্র", "সব সূত্র এক পাতায়", "পরীক্ষার আগে সূত্র রিভিশন", "ফর্মুলা শিট এসএসসি", "সূত্র মুখস্থ করার উপায়"],
  kw_extra=["formula sheet ssc math", "hsc physics formula list", "math formula sheet printable", "ssc math formula bangla", "algebra formulas class 9 10", "geometry formulas ssc", "trigonometry formulas ssc hsc", "mensuration formulas list", "area and volume formulas", "area of circle formula", "volume of cylinder formula", "volume of sphere formula", "pythagoras theorem formula", "quadratic formula bangladesh", "(a+b)^2 formula", "(a+b)^3 formula", "a^2 - b^2 formula", "sin cos tan formulas", "sin^2 + cos^2 = 1", "distance speed time formula", "equations of motion formula", "v = u + at", "newton second law formula", "ohm's law formula", "work energy power formulas", "physics formula sheet hsc", "formula cheat sheet for exam", "last minute formula revision", "formula list online filter", "how to remember math formulas", "formula sheet pdf print", "ssc hsc formula sheet bangladesh", "higher math formula hsc"],
  what=[
    "A formula sheet is a compact list of the equations you need again and again during study and exams. Instead of flipping through chapters, you see the algebra identities, geometry area and volume rules, trigonometric ratios and basic physics laws together. It is a revision aid, and the goal is to help you recall, not to replace understanding.",
    "This sheet groups core formulas by topic: algebra, geometry, trigonometry, mensuration and basic physics such as motion, force, work, energy and electric current. A filter box lets you type a word like circle or motion and jump straight to what you need. You can also copy any formula, or print the whole page for a desk, wall or exam-week folder.",
    "It covers the most used formulas for SSC and HSC level study, not the complete syllabus. Textbooks and your teacher decide what is required, and some chapters need extra formulas, derivations or conditions on when a formula applies. Use the sheet to refresh memory, then practise problems so each formula is tied to a method."
  ],
  steps=[
    ("Choose a topic", "Pick algebra, geometry, trigonometry, mensuration or physics to see formulas for that area only."),
    ("Use the filter box", "Type a keyword such as sphere or Ohm to narrow the list instantly."),
    ("Read the conditions", "Note when a formula applies, such as right-angled triangles for Pythagoras, before using it in a problem."),
    ("Copy or print", "Copy a single formula to your notes, or press Print to get the full sheet on A4."),
    ("Practise with problems", "Solve two or three questions per formula so you recall it with its method, not just its shape.")
  ],
  formula=dict(
    title="Sample of core formulas",
    body=[
      "The table lists a few widely used formulas as a quick sample. The tool contains the full grouped list. Symbols: r is radius, h is height, l is length, b is breadth, u is initial velocity, v is final velocity, a is acceleration, t is time.",
      "In mensuration problems, make sure all measurements use the same unit before applying a formula. In physics, use consistent SI units, such as metres, seconds and kilograms, unless the question says otherwise."
    ],
    table=[["Topic", "Formula", "Meaning"], ["Algebra", "(a + b)^2 = a^2 + 2ab + b^2", "Square of a sum"], ["Algebra", "a^2 - b^2 = (a + b)(a - b)", "Difference of squares"], ["Algebra", "x = (-b +/- sqrt(b^2 - 4ac)) / 2a", "Roots of ax^2 + bx + c = 0"], ["Geometry", "c^2 = a^2 + b^2", "Right-angled triangle"], ["Mensuration", "Area of circle = pi x r^2", "Circle area"], ["Mensuration", "Volume of cylinder = pi x r^2 x h", "Cylinder volume"], ["Trigonometry", "sin^2(x) + cos^2(x) = 1", "Basic identity"], ["Physics", "v = u + at", "Motion with constant acceleration"], ["Physics", "F = ma", "Newton's second law"], ["Physics", "V = IR", "Ohm's law"]]
  ),
  example=dict(
    title="Worked examples using the sheet",
    body="Two quick problems with hypothetical values show how to pick and apply a formula.",
    rows=[["Problem 1", "Volume of a cylinder with radius 7 cm and height 10 cm"], ["Formula", "V = pi x r^2 x h"], ["Working", "pi x 49 x 10 = 490 x pi"], ["Answer (pi = 3.14159)", "about 1539.38 cubic cm"], ["Answer (pi = 22/7)", "1540 cubic cm"], ["Problem 2", "A body starts at u = 5 m/s with a = 2 m/s^2 for t = 4 s"], ["Formula", "v = u + at"], ["Answer", "v = 5 + 2 x 4 = 13 m/s"]]
  ),
  tips=[
    "Understand where a formula comes from at least once. A formula you can derive is much harder to forget.",
    "Write each formula by hand twice in a notebook. Writing helps memory more than only reading a sheet.",
    "Note the units next to each formula. Many lost marks come from mixing centimetres and metres.",
    "Use pi = 3.14159 or 22/7 as your teacher or question requires. Different values give slightly different answers.",
    "Practise with mixed problems, not just topic-by-topic, so you learn to choose the right formula yourself.",
    "In exams, check the conditions, such as right-angled triangle or constant acceleration, before applying a formula.",
    "Keep a short personal list of formulas you forget often and review it daily in the last week before the exam.",
    "Check the textbook if a formula in the sheet seems different. Notation and syllabus can vary between curricula and years."
  ],
  usecases=[
    "SSC and HSC students revising before exams",
    "Admission candidates refreshing math and physics basics",
    "Teachers and tutors who need a quick reference for class",
    "Parents helping children with homework",
    "Anyone who needs a fast reminder of area, volume or motion formulas"
  ],
  faqs=[
    ("Does the sheet cover the full SSC and HSC syllabus?", "No. It covers the most used formulas, not every chapter or derivation. Higher math and some physics topics need more detail than a sheet can hold, so follow your textbook and teacher for the complete syllabus."),
    ("Can I use a formula sheet in the exam hall?", "Usually not. Exam rules generally do not allow notes or formula sheets in the hall unless the paper says so. Use the sheet for preparation and revision only, and follow the board's exam instructions."),
    ("How do I memorise formulas quickly?", "Group them by topic, write them from memory, and test yourself. Link each one to a worked example. Spaced revision, a little each day, works better than reading them all once the night before."),
    ("What is the formula for the area of a circle?", "The area of a circle is pi multiplied by the radius squared, written as pi x r^2. If the radius is 7 cm, the area is about 153.94 square cm using pi = 3.14159."),
    ("What are the equations of motion?", "For constant acceleration, v = u + at, s = ut + (1/2)at^2 and v^2 = u^2 + 2as. Here u is initial velocity, v is final velocity, a is acceleration, t is time and s is displacement."),
    ("What is the quadratic formula?", "For ax^2 + bx + c = 0, the roots are x = (-b +/- sqrt(b^2 - 4ac)) / 2a. The part under the root, b^2 - 4ac, decides whether the roots are real and distinct, equal or not real."),
    ("Does it include chemistry formulas?", "This sheet focuses on math and basic physics. For chemistry, use your textbook for equations, mole concepts and periodic table data, since those need more context than a short list."),
    ("Why do I get a slightly different answer from the book?", "The most common reasons are a different value of pi, early rounding, or mismatched units. Keep full precision until the final step and use the same constants as the book."),
    ("Can I print the sheet on one page?", "You can print it on A4 with the Print button. If the list is long, your browser may use more than one page. Print preview shows the page count before you print."),
    ("Is it updated to the current curriculum?", "The sheet focuses on stable, widely used formulas, but it cannot track every curriculum change. If your textbook uses different notation or adds topics, follow the textbook for your exam.")
  ],
  sources=[("National Curriculum and Textbook Board, Bangladesh", "https://www.nctb.gov.bd"), ("Bangladesh Education Board Results", "https://www.educationboardresults.gov.bd")],
  related=["ssc-hsc-gpa-calculator", "class-routine-maker", "admission-marks-calculator", "bangla-alphabet-chart"],
)
