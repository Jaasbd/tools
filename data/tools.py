# Tool registry. Each tool becomes /tools/<slug>/ . cat keys must exist in CATS.
CATS = [
 ("bangla-language","Bangla Language","#e5202e","Bijoy, Unicode, digits and text utilities for Bangla writers."),
 ("taka-finance","Taka & Finance","#0b6b78","Cheques, tax, VAT, loans, savings, zakat and mobile banking."),
 ("land-property","Land & Property","#b07a00","Convert katha, bigha, decimal and other land units."),
 ("date-religion","Date & Calendar","#3b4bb8","English, Bangla and Hijri dates and age."),
 ("govt-daily","Govt & Daily Life","#1f7a4d","Phone operator and NID number format checks."),
 ("education","Education","#7a3bb8","SSC, HSC and university grade calculators."),
 ("results","Results & Admission","#c2410c","Result link hub: NU results, medical, DU, GST and other admission results."),
]
T = []
def t(slug,cat,name,short,title,desc,kw,intro,how,faqs):
    T.append(dict(slug=slug,cat=cat,name=name,short=short,title=title,desc=desc,kw=kw,intro=intro,how=how,faqs=faqs))

t("taka-in-words","taka-finance","Taka in Words","Write any amount in Bangla and English words for cheques.",
 "Taka in Words Converter (Bangla & English) for Cheques",
 "Convert any taka amount into Bangla and English words with lakh and crore. Free tool for cheques, money receipts and bank forms.",
 "taka in words, amount in words bangla, cheque writing, taka to bangla words, lakh crore words",
 "Type an amount to see it written in Bangla and English words, using the lakh and crore system used in Bangladesh banks.",
 "Enter the amount in taka. Paisa is read from the decimal part. Copy the words into your cheque or receipt.",
 [("Does it follow the lakh and crore system?","Yes. Amounts are grouped as thousand, lakh and crore, the way Bangladeshi banks write them on cheques."),
  ("Is the wording valid for a bank cheque?","The words follow standard usage, but always check them against the figures before signing. Banks may reject a cheque if words and figures differ.")])

t("bangla-number-converter","bangla-language","Bangla ⇄ English Number Converter","Switch digits between ০১২৩ and 0123 instantly.",
 "Bangla Number to English Number Converter (০১২৩ ⇄ 0123)",
 "Convert Bangla digits to English digits and English digits to Bangla digits instantly. Paste any text; only the numbers change.",
 "bangla number to english, english number to bangla, bangla digits converter, ০১২৩",
 "Paste text containing numbers and get both versions at once. Letters and punctuation stay as they are.",
 "Paste or type your text. Copy the Bangla-digit or English-digit result.",
 [("Does it change the letters too?","No. Only the digits 0-9 and ০-৯ are converted. Everything else is left unchanged."),
  ("Can I convert a number into words?","Use the Taka in Words tool for that.")])

t("bangla-word-counter","bangla-language","Bangla Word & Character Counter","Count words, characters, sentences and reading time.",
 "Bangla Word Counter and Character Counter Online",
 "Count words, characters, sentences, paragraphs and reading time for Bangla and English text. Free online counter that works as you type.",
 "bangla word counter, bangla character counter, word count bangla, বাংলা শব্দ গণনা",
 "Paste your writing to count words, characters with and without spaces, sentences, paragraphs and estimated reading time.",
 "Type or paste text into the box. Counts update as you type.",
 [("Does it count Bangla characters correctly?","Yes. Bangla letters and conjuncts are counted by Unicode characters, and the Bangla-only count is shown separately."),
  ("How is reading time calculated?","It assumes about 200 words per minute, a typical silent reading speed.")])

t("vat-calculator","taka-finance","VAT Calculator","Add or remove VAT at 15%, 10%, 7.5%, 5% or your own rate.",
 "VAT Calculator Bangladesh (15%, 10%, 5%) - Add or Remove VAT",
 "Calculate VAT for Bangladesh. Add VAT to a price or find the VAT included in a price at 15%, 10%, 7.5%, 5% or a custom rate.",
 "vat calculator bangladesh, vat 15 percent, vat inclusive exclusive, mushak vat",
 "Choose whether your amount already includes VAT, pick a rate and see the VAT, net price and total.",
 "Enter the amount, choose a rate, and select whether VAT is included or not.",
 [("What is the standard VAT rate in Bangladesh?","The standard VAT rate is 15%. Some goods and services have reduced rates. Check NBR for your product."),
  ("How do I find VAT from a VAT-inclusive price?","Divide the price by (1 + rate), then subtract. This tool does that when you pick 'VAT included'.")])

t("emi-calculator","taka-finance","Loan EMI Calculator","Monthly instalment, total interest and repayment schedule.",
 "Bank Loan EMI Calculator Bangladesh with Repayment Schedule",
 "Calculate your monthly loan EMI, total interest and full repayment schedule for car, home or personal loans in Bangladesh.",
 "emi calculator bangladesh, bank loan calculator, home loan emi, car loan emi, personal loan",
 "Enter the loan amount, yearly interest rate and period to see your monthly instalment and the cost of borrowing.",
 "Fill in the amount, rate and tenure. The schedule shows how much of each instalment is principal and interest.",
 [("Which method does it use?","Reducing balance, which is how most Bangladeshi banks calculate EMI."),
  ("Why is my bank's figure slightly different?","Banks may add processing fees, charge on different dates or round differently. Treat this as a close estimate.")])

t("fdr-dps-calculator","taka-finance","FDR & DPS Profit Calculator","Estimate maturity value and interest after tax.",
 "FDR and DPS Profit Calculator Bangladesh - Interest After Tax",
 "Estimate FDR interest and DPS maturity amount in Bangladesh, including tax deducted at source. Compare banks by rate and period.",
 "fdr calculator, dps calculator, fixed deposit bangladesh, dps maturity, bank interest calculator",
 "Switch between a fixed deposit (FDR) and monthly savings (DPS) to see the estimated maturity value.",
 "Enter amount, rate and period. Set the tax rate to match your bank's deduction.",
 [("How much tax is deducted from interest?","Source tax is commonly 10% with a TIN and 15% without, but rules change. Check with your bank."),
  ("Is the result exact?","It is an estimate. Banks differ in compounding, rounding and excise duty.")])

t("zakat-calculator","taka-finance","Zakat Calculator","Work out zakat at 2.5% on your savings, gold and business assets.",
 "Zakat Calculator Bangladesh (Nisab in Taka)",
 "Calculate zakat on cash, bank savings, gold, silver, business stock and receivables. Enter today's silver price to get the nisab in taka.",
 "zakat calculator bangladesh, zakat nisab, zakat on gold, zakat 2.5 percent",
 "Add up your zakatable wealth, subtract debts due, and see whether you reach the nisab and how much zakat is due.",
 "Enter today's silver and gold prices per gram, then your assets and debts.",
 [("What is the nisab?","This tool uses the silver nisab of 612.36 g, a common lower threshold. Some scholars use the gold nisab of 87.48 g. Ask a trusted scholar if unsure."),
  ("What rate is used?","Zakat is 2.5% of eligible wealth held for a full lunar year.")])

t("income-tax-calculator","taka-finance","Income Tax Calculator","Estimate yearly tax from NBR individual slabs.",
 "Income Tax Calculator Bangladesh - Individual Tax Slabs",
 "Estimate individual income tax in Bangladesh using NBR slabs, tax-free threshold by taxpayer type and minimum tax by area.",
 "income tax calculator bangladesh, nbr tax slab, personal income tax bd, minimum tax",
 "Enter your yearly taxable income to see tax by slab. Slabs change with each budget and are kept up to date by our team.",
 "Enter yearly taxable income, choose taxpayer type and area. This does not include investment rebate.",
 [("Are these the latest slabs?","Slabs change with each Finance Act. Check NBR before you file. The date shown on the tool tells you which year's slabs it uses."),
  ("Does it include tax rebate?","No. Investment rebate and other credits are not included, so your final tax may be lower.")])

t("mobile-banking-cash-out-calculator","taka-finance","Cash Out Charge Calculator","Estimate bKash, Nagad and Rocket cash out charges.",
 "bKash, Nagad, Rocket Cash Out Charge Calculator",
 "Calculate cash out charges for bKash, Nagad and Rocket. See the fee and the amount you need to send or withdraw.",
 "bkash cash out charge, nagad cash out charge, rocket charge calculator, mobile banking fee",
 "Enter the amount to see the charge for each provider. You can edit a rate if your provider has changed it.",
 "Enter the amount. Adjust a rate if your provider has changed it.",
 [("Why can the charge differ?","Charges depend on the channel (agent, ATM, app) and can change. Always confirm in the provider's app."),
  ("Is the send money charge included?","No. This tool covers cash out only.")])

t("salary-overtime-pf-calculator","taka-finance","Salary, Overtime & PF Calculator","Hourly overtime pay and provident fund growth.",
 "Overtime and Provident Fund Calculator Bangladesh",
 "Calculate overtime pay per hour and monthly total, and estimate provident fund balance from basic salary, contribution and interest.",
 "overtime calculator bangladesh, provident fund calculator, pf calculator, salary calculator bd",
 "Overtime follows the Bangladesh Labour Act method of double the basic hourly rate. Provident fund shows an estimated balance.",
 "Enter basic salary and overtime hours. For PF, set contribution percent, years and yearly interest.",
 [("How is overtime calculated?","Hourly rate is monthly basic divided by 208, and overtime is paid at twice that rate. Check your contract or company policy."),
  ("Is the PF result exact?","No. It is an estimate that assumes steady salary and monthly compounding.")])

t("land-converter","land-property","Land Unit Converter","Katha, bigha, decimal, ojut, acre, square feet and more.",
 "Land Converter Bangladesh: Katha, Bigha, Decimal, Acre, Sq Ft",
 "Convert land area between katha, bigha, decimal (shotok), ojut, acre, hectare, square feet, square yard and square meter in Bangladesh.",
 "land converter bangladesh, katha to square feet, bigha to katha, decimal to katha, shotok to sq ft",
 "Convert between common Bangladeshi land units. Katha size differs by region, so you can set your own.",
 "Enter a value, choose the unit and read all other units. Change the katha size if your area uses a different one.",
 [("How many square feet in one katha?","The common Dhaka value is 720 sq ft, but it varies by region. Set the size used in your deed."),
  ("What is a bigha?","Here, 1 bigha is 20 katha. Some regions use other values, so check your local record.")])

t("date-converter","date-religion","English, Bangla & Hijri Date Converter","See any date in three calendars.",
 "English to Bangla and Hijri Date Converter (Bongabdo Calendar)",
 "Convert English dates to the Bangla (Bongabdo) calendar and Hijri date, or Bangla date back to English. Uses the revised Bangladesh calendar.",
 "english to bangla date, bangla date converter, bongabdo, hijri date converter",
 "Pick a date to see its Bangla and Hijri equivalents. Switch the mode to convert a Bangla date into English.",
 "Choose a mode, enter the date and read the result. Hijri dates may differ by a day from the local moon sighting.",
 [("Which Bangla calendar is used?","The revised Bangladesh calendar, where the new year starts on 14 April."),
  ("Why can the Hijri date differ?","Hijri dates follow moon sighting and can differ by a day between countries. Bangladesh may be one day behind Saudi-based calculations.")])

t("age-calculator","date-religion","Age Calculator","Exact age in years, months and days, plus next birthday.",
 "Age Calculator in Years, Months and Days (Bangla Digits Option)",
 "Find your exact age in years, months and days, total days lived and days to your next birthday. Option to show results in Bangla digits.",
 "age calculator, age calculator bangla, bcs age calculator, date of birth calculator",
 "Enter a date of birth and an as-of date to see exact age. Useful for job applications and exam eligibility.",
 "Enter the date of birth. The as-of date is today unless you change it.",
 [("Can I check age on a future date?","Yes. Change the as-of date, for example to a job circular's cut-off date."),
  ("Does it handle leap years?","Yes. It uses real calendar dates.")])

t("mobile-operator-detector","govt-daily","Mobile Operator Detector","Find the operator from a Bangladeshi number.",
 "Mobile Operator Detector Bangladesh (013-019 Prefix Checker)",
 "Check which operator a Bangladeshi mobile number belongs to from its prefix: Grameenphone, Robi, Banglalink or Teletalk.",
 "mobile operator checker bangladesh, 017 operator, 019 operator, sim operator detector",
 "Enter a mobile number with or without +880 to see its prefix and operator.",
 "Type the number. The result checks the format first, then the prefix.",
 [("Does it work after number porting?","Prefix shows the original operator. If the number was ported, it may now be on another network."),
  ("Which prefixes belong to whom?","013 and 017 Grameenphone, 014 and 019 Banglalink, 015 Teletalk, 016 and 018 Robi.")])

t("nid-number-checker","govt-daily","NID Number Format Checker","Check if an NID number has a valid length and pattern.",
 "NID Number Format Checker (10, 13 and 17 Digit)",
 "Check whether a Bangladesh NID number has a valid format: 10-digit smart card, 13-digit or 17-digit old number. Does not verify identity.",
 "nid number checker, nid 10 digit 13 digit 17 digit, bangladesh nid format",
 "This only checks the number's format. It does not contact the Election Commission and does not confirm who the number belongs to.",
 "Enter the NID number. Nothing is stored or sent anywhere.",
 [("Does this verify my NID?","No. It only checks length and basic pattern. For verification use the Election Commission service."),
  ("Is my number sent to a server?","No. The check runs in your browser.")])

t("ssc-hsc-gpa-calculator","education","SSC & HSC GPA Calculator","Compute GPA with the 4th subject rule.",
 "SSC & HSC GPA Calculator Bangladesh (With 4th Subject)",
 "Calculate your SSC or HSC GPA from subject grades, with 4th subject bonus and automatic fail on any F in a compulsory subject.",
 "ssc gpa calculator, hsc gpa calculator, gpa calculation bangladesh, 4th subject gpa",
 "Choose a grade for each subject. The 4th subject adds only points above 2.00.",
 "Pick grades. Add or remove subjects as needed. Mark one subject as 4th.",
 [("How is the 4th subject counted?","Points above 2.00 are added to the total, and the total is divided by the number of main subjects."),
  ("What if I get F in a subject?","A fail in any main subject gives a GPA of 0.00 under the standard rule.")])

t("cgpa-calculator","education","CGPA Calculator","Credit-weighted CGPA for university results.",
 "CGPA Calculator for University Students (4.00 Scale)",
 "Calculate CGPA from course credits and grade points on a 4.00 scale. Works for National University, private and public universities.",
 "cgpa calculator, nu cgpa calculator, university cgpa bangladesh, credit gpa calculator",
 "Add each course with credits and grade point. CGPA is total credit-weighted points divided by total credits.",
 "Enter credits and grade point per course. Add rows as needed.",
 [("Which scale does it use?","A 4.00 scale. Enter the grade point your university gives for each course."),
  ("Why does my university show a different value?","Some universities exclude failed or retaken courses. Remove those rows to match.")])

# ---------------- Phase 2A ----------------
t("bijoy-unicode-converter","bangla-language","Bijoy ⇄ Unicode Converter","Convert old Bijoy (ANSI) text to Unicode and back.",
 "Bijoy to Unicode Converter Online (Bijoy ⇄ Unicode Bangla)",
 "Convert Bijoy ANSI Bangla text to Unicode and Unicode to Bijoy online. Fix garbled Bijoy text from old documents and Facebook posts.",
 "bijoy to unicode, unicode to bijoy, bijoy converter, bijoy to unicode converter online, ansi to unicode bangla",
 "Paste garbled Bijoy text such as Avgvi to get Unicode Bangla, or paste Unicode Bangla to get Bijoy (SutonnyMJ) text.",
 "Choose a direction, paste your text and copy the result. Proofread the output, especially rare conjunct letters.",
 [("Why does my Bangla look like English letters?","Old software used Bijoy fonts, which store Bangla as ordinary English characters. Without the font, you see strange letters. This tool converts them to Unicode."),
  ("Is the conversion perfect?","Common letters, vowel signs, ya-fola, ra-fola and reph are handled. Some rare conjuncts may need a manual fix, so always proofread.")])

t("phonetic-bangla-typing","bangla-language","Phonetic Bangla Typing","Type Bangla with an English keyboard, Avro style.",
 "Online Phonetic Bangla Typing (Avro Style) - Type Bangla Free",
 "Type Bangla online with your English keyboard. Phonetic typing like Avro: type ami bangla bolte pari and get Bangla instantly. Copy and paste anywhere.",
 "bangla typing, phonetic bangla typing, avro online, type bangla online, bangla keyboard online",
 "Type English letters the way Bangla sounds and see Bangla appear as you type. It follows the Avro Phonetic rules, so your Avro habits work here. A cheat sheet is below the box.",
 "Type in the box, for example ami tomake bhalobashi. Copy the Bangla text when done.",
 [("Is this the same as Avro?","It follows the public Avro Phonetic rule set, including capital letters such as T, D and O and context rules for vowels. Avro itself has no live suggestion list here."),
  ("How do I type a conjunct like ক্ষ?","Type the letters together, for example kkh gives ক্ষ and nd gives ন্দ. Reph is rr, so korrmo gives কর্ম.")])

t("banglish-to-bangla","bangla-language","Banglish ⇄ Bangla Converter","Turn Banglish into Bangla script, or Bangla into Banglish.",
 "Banglish to Bangla Converter (Romanized Bangla ⇄ Bangla)",
 "Convert Banglish (Bangla written in English letters) into Bangla script, or convert Bangla text to Banglish. Free and instant.",
 "banglish to bangla, bangla to banglish, transliteration bangla, romanized bangla converter",
 "Paste Banglish such as ami banglay gan gai to get Bangla using Avro Phonetic rules, or switch direction to romanize Bangla text.",
 "Pick the direction, paste your text and copy the result.",
 [("Why is my Banglish not exact?","Banglish has no single spelling rule, so one sound can be written many ways. Try a more phonetic spelling if a word looks wrong."),
  ("Does it work offline?","Yes, once the page has loaded, the conversion runs in your browser.")])

t("bangla-stylish-text","bangla-language","Bangla Stylish Text Generator","Decorative text for Facebook bio, name and captions.",
 "Bangla Stylish Text Generator for Facebook Bio and Name",
 "Make stylish Bangla text for Facebook bio, Instagram and captions. Add symbols, frames and fancy styles to Bangla and English text, then copy.",
 "bangla stylish text, facebook bio bangla, stylish name bangla, bangla text decoration, fancy bangla text",
 "Type your text and pick a style. Frames and symbols work with Bangla. Fancy letter styles change only English letters.",
 "Type your name or caption. Tap Copy next to the style you like.",
 [("Will these show on every phone?","Most symbols do. A few rare ones may show as boxes on older phones."),
  ("Why do fancy letters not change Bangla?","Unicode has fancy alphabets only for English letters, so Bangla letters stay normal inside those styles.")])

t("bangla-typing-test","bangla-language","Bangla Typing Speed Test","Measure words per minute and accuracy in Bangla or English.",
 "Bangla Typing Speed Test (WPM and Accuracy)",
 "Test your Bangla and English typing speed. Get words per minute, accuracy and mistakes in a 60-second typing test.",
 "bangla typing test, bangla typing speed test, typing speed bangla, wpm test bangla",
 "Pick a language and start typing the sentence shown. The timer starts with your first key and stops after one minute.",
 "Type the text exactly as shown. Your speed is counted from correct characters, five characters per word.",
 [("How is speed measured?","Words per minute is correct characters divided by five, scaled to one minute."),
  ("Do I need a Bangla keyboard?","Yes, for the Bangla test use a Bangla keyboard layout such as Bijoy or Avro on your device.")])

t("faraid-calculator","taka-finance","Faraid (Islamic Inheritance) Calculator","Estimate shares for spouse, children, parents and siblings.",
 "Faraid Calculator Bangladesh - Islamic Inheritance Shares",
 "Calculate Islamic inheritance (faraid) shares for husband or wife, sons, daughters, father, mother and siblings after debts and wasiyyah.",
 "faraid calculator, islamic inheritance calculator, sompotti bonton, inheritance shares islam",
 "Enter the estate and the surviving relatives. The tool applies standard fixed shares, residue, awl and radd for the cases it supports.",
 "Enter the estate value, debts, funeral cost and wasiyyah, then the number of each heir. Results show fractions and amounts.",
 [("Which cases are covered?","Spouse, sons, daughters, father, mother and full brothers and sisters. Grandparents, grandchildren and other relatives are not covered."),
  ("Is this a fatwa?","No. It is a calculation aid based on a standard method. Ask a qualified scholar before you divide property.")])

t("gold-vori-converter","taka-finance","Gold Vori, Ana, Roti Converter","Convert vori, ana, roti, point, gram and tola, with price.",
 "Gold Vori to Gram Converter (Vori, Ana, Roti, Point)",
 "Convert gold weight between vori (bhori), ana, roti, point, gram, tola and ounce. Add a price per vori to get the total with making charge.",
 "vori to gram, bhori to gram, gold converter bangladesh, ana roti point, gold price calculator",
 "One vori is 11.664 grams, 16 ana, 96 roti or 960 point. Enter any unit and see all the others, then add your price.",
 "Enter a weight and unit. To see a price, type today's price per vori and the making charge percent.",
 [("How many grams is one vori?","One vori is 11.664 grams in Bangladesh."),
  ("How many ana and roti in a vori?","One vori has 16 ana. One ana has 6 roti. One roti has 10 point.")])

t("rent-share-calculator","land-property","Rent & Bill Share Calculator","Split rent and bills between flatmates fairly.",
 "House Rent and Bill Share Calculator for Flatmates",
 "Split house rent, electricity, gas and other bills between flatmates equally or by room share. Free rent share calculator for Bangladesh.",
 "rent share calculator, flat rent split, bill split calculator, mess bill calculator",
 "Enter total rent and bills, add each person and a share weight. Use equal weights to split evenly.",
 "Add people and give a weight, for example 2 for a big room and 1 for a small room.",
 [("How does the weight work?","Each person pays total divided by all weights, times their own weight."),
  ("Can I split only some bills equally?","Enter shared bills in the equal-split box and rent in the weighted box.")])

t("admission-marks-calculator","education","Admission Marks Calculator","Weighted admission score and MCQ negative marking.",
 "Admission Test Marks Calculator (Weighted Score and MCQ Negative Marking)",
 "Calculate admission score from SSC GPA, HSC GPA and test marks with your own weights, and work out MCQ marks with negative marking.",
 "admission marks calculator, university admission score, mcq negative marking calculator, merit score",
 "Each university sets its own formula, so set the weights from your circular. A second tool handles MCQ negative marking.",
 "Enter your marks and the weight of each part. For MCQ, enter correct, wrong answers and the penalty.",
 [("Where do I find the weights?","In the university's admission circular. Weights differ by university and unit."),
  ("What is the usual MCQ penalty?","Many tests deduct 0.25 mark for each wrong answer, but check your circular.")])

t("class-routine-maker","education","Class Routine Maker","Build a weekly class routine and print it.",
 "Class Routine Maker - Create and Print a Weekly Routine",
 "Make a weekly class routine online. Choose days and periods, type your subjects, then print or save as PDF. Free for school, college and university.",
 "class routine maker, routine maker online, weekly timetable maker, study routine printable",
 "Set the days and number of periods, fill in subjects and times, then print or save as PDF from your browser.",
 "Click a cell and type. Your routine is saved in this browser. Use Print to get a PDF.",
 [("Is my routine saved?","Yes, in this browser on this device. It is not uploaded anywhere."),
  ("How do I save as PDF?","Press Print and choose Save as PDF as the printer.")])

t("bangla-alphabet-chart","education","Bangla & English Alphabet Chart","Printable ottoborno sheet with vowels, consonants and digits.",
 "Bangla Alphabet Chart (Ottoborno Sheet) - Printable Bangla and English",
 "Printable Bangla alphabet chart with vowels, consonants, vowel signs and digits, plus an English alphabet sheet. Free ottoborno sheet for children.",
 "bangla alphabet chart, ottoborno sheet, bangla borno mala, printable bangla alphabet",
 "A clean chart of Bangla vowels, consonants, kar signs and digits, with the English alphabet on the second tab.",
 "Choose a tab and press Print to get a sheet for your child.",
 [("How many letters are in the Bangla alphabet?","Bangla is taught with 11 vowels and 39 consonants, plus signs and digits."),
  ("Can I print it?","Yes. Press Print and choose A4.")])

t("formula-sheet","education","Math & Physics Formula Sheet","Key SSC and HSC formulas in one printable page.",
 "Math and Physics Formula Sheet for SSC and HSC (Printable)",
 "Quick formula sheet for algebra, geometry, trigonometry, mensuration and basic physics for SSC and HSC. Search, copy and print.",
 "formula sheet, math formula bangla, ssc math formula, hsc physics formula, formula list",
 "Core formulas grouped by topic. Use the filter to find one fast, or print the whole sheet.",
 "Pick a topic or type in the filter box.",
 [("Is this the complete syllabus?","No. It covers the most used formulas. Follow your textbook for the full syllabus."),
  ("Can I print it?","Yes. Press Print to get a clean copy.")])

t("bangla-calendar","date-religion","Bangla Calendar (Bongabdo)","Month view with Bangla and English dates.",
 "Bangla Calendar (Bongabdo) - Month View with English Dates",
 "Bangla calendar month view for any Bangla year with English dates, weekdays and today highlighted. Revised Bangladesh calendar (Bongabdo).",
 "bangla calendar, bongabdo calendar, bangla date today, bangla month calendar",
 "Pick a Bangla year and month to see every day with its English date. Today is highlighted.",
 "Choose a year and month, or use the arrows to move through months.",
 [("Which calendar does it follow?","The revised Bangladesh calendar, where the year starts on 14 April."),
  ("Does it show holidays?","Not yet. Check the government gazette for official holidays.")])

t("application-generator","govt-daily","Application Writer (Bangla & English)","Leave and job application drafts you can edit and print.",
 "Application Writer: Leave Application and Job Application (Bangla and English)",
 "Write a leave application for school or office, or a job application, in Bangla or English. Fill the form, copy the draft or print it.",
 "chhutir darkhasto, leave application bangla, job application bangla, application writing, darkhasto lekha",
 "Pick an application type and language, fill in your details and get a ready draft to copy or print.",
 "Choose a template, fill the fields and copy the text. Edit it before sending.",
 [("Can I edit the draft?","Yes. The text box is editable before you copy or print."),
  ("Which applications are included?","School leave, office leave and job application, each in Bangla and English.")])

t("cv-generator","govt-daily","CV Maker (Bangla & English)","Fill a form and print a clean one-page CV.",
 "Free CV Maker Online - Bangla and English, Print as PDF",
 "Make a clean one-page CV online. Add education, experience and skills in Bangla or English, preview it live and print as PDF. No sign-up.",
 "cv maker bangladesh, cv generator, bio data maker, resume maker bangla, cv bangla",
 "Fill in the form and watch the CV update. Print or save it as PDF from your browser.",
 "Fill the fields. Put one item per line in education, experience and skills. Press Print for PDF.",
 [("Is my information uploaded?","No. Everything stays in your browser."),
  ("Can I write in Bangla?","Yes. Type Bangla or English in any field.")])
