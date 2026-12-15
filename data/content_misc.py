C = {}

# ---------------------------------------------------------------- Mobile operator detector
C["mobile-operator-detector"] = dict(
  h1="Mobile Operator Detector Bangladesh: Check a Number Prefix",
  tldr="A Bangladeshi mobile number has 11 digits starting with 01, and the third digit shows the operator prefix: 013 and 017 Grameenphone, 014 and 019 Banglalink, 015 Teletalk, 016 and 018 Robi. The prefix shows the original operator only. If the number was ported, it may now be on another network.",
  bn_name="মোবাইল অপারেটর ডিটেক্টর",
  bn_kw=["মোবাইল অপারেটর চেক", "নম্বর দেখে অপারেটর চেনার উপায়", "০১৭ কোন অপারেটর", "০১৯ কোন অপারেটর", "০১৩ কোন অপারেটর", "০১৫ কোন অপারেটর", "০১৬ কোন অপারেটর", "০১৮ কোন অপারেটর", "০১৪ কোন অপারেটর", "গ্রামীণফোন নম্বর চেনার উপায়", "রবি নম্বর চেনার উপায়", "বাংলালিংক নম্বর চেনার উপায়", "টেলিটক নম্বর চেনার উপায়", "সিম অপারেটর চেক", "মোবাইল নম্বরের অপারেটর কিভাবে বুঝব", "অপারেটর কোড তালিকা", "বাংলাদেশের মোবাইল নম্বরের প্রিফিক্স", "নম্বর পোর্টেবিলিটি অপারেটর", "মোবাইল নম্বর ফরম্যাট বাংলাদেশ"],
  kw_extra=["mobile operator checker bangladesh", "which operator is 017", "which operator is 019", "which operator is 013", "which operator is 014", "which operator is 015", "which operator is 016", "which operator is 018", "bangladesh mobile prefix list", "bd sim operator detector", "grameenphone prefix", "robi prefix", "banglalink prefix", "teletalk prefix", "operator code bangladesh", "check sim operator by number", "phone number format bangladesh", "+880 number format", "880 1 prefix operator", "bangladesh mobile number length", "11 digit mobile number bd", "mobile number portability bangladesh", "mnp bangladesh operator", "ported number operator", "how to know operator of a number", "sim operator name checker", "bangladesh country code 880", "valid bangladeshi mobile number", "operator checker online free", "bd phone number validator", "operator prefix 01"],
  what=[
    "Mobile numbers in Bangladesh follow a fixed national pattern. A local number has 11 digits and begins with 01. The next digit, from 3 to 9, is the operator prefix, and the remaining eight digits identify the subscriber. In international form the leading zero is replaced by the country code, so 017 followed by eight digits becomes +880 17 followed by the same eight digits.",
    "The Mobile Operator Detector reads that prefix and tells you which operator the number was first issued under. In this tool the prefixes are 013 and 017 for Grameenphone, 014 and 019 for Banglalink, 015 for Teletalk, and 016 and 018 for Robi. You can type the number with or without +880, with or without the leading zero, and the tool checks the format before it looks at the prefix.",
    "One important limit applies. Bangladesh allows mobile number portability, which means a subscriber can move to another operator and keep the same number. The prefix is therefore a hint about the original operator, not a guarantee of the current one. For a number that matters, such as a payment recipient, confirm with the person or with the operator. The check runs in your browser and the number you type is not stored or sent anywhere by this page."
  ],
  steps=[
    ("Type the number", "Enter the mobile number in any common style, for example 01712345678, 1712345678 or +8801712345678."),
    ("Let the format check run", "The tool first confirms the number has the right length and begins with 01 once the country code is removed. Spaces and dashes are ignored."),
    ("Read the prefix", "The three digits after the optional +880 are matched to an operator, for example 017 to Grameenphone."),
    ("Note the porting caveat", "Treat the result as the original operator. If the person may have switched networks, confirm before you rely on it."),
    ("Try other numbers", "Clear the field and test another number. Nothing from earlier checks is kept.")
  ],
  formula=dict(
    title="Prefix to operator table",
    body=[
      "Local format: 01 + prefix digit + 8 more digits, 11 digits in total. International format: +880 + 1 + prefix digit + 8 more digits. The prefix is the first three digits of the local form.",
      "The table lists the prefixes used by this tool. Because of number portability the operator shown is the original one."
    ],
    table=[["Prefix", "Original operator", "Example pattern"], ["013", "Grameenphone", "013 + 8 digits"], ["017", "Grameenphone", "017 + 8 digits"], ["014", "Banglalink", "014 + 8 digits"], ["019", "Banglalink", "019 + 8 digits"], ["015", "Teletalk", "015 + 8 digits"], ["016", "Robi", "016 + 8 digits"], ["018", "Robi", "018 + 8 digits"]]
  ),
  example=dict(
    title="A sample check (invented number)",
    body="The number below is made up to show how the tool reads it.",
    rows=[["Typed", "+880 1712 345678"], ["Normalised local form", "01712345678"], ["Length check", "11 digits, starts with 01, valid format"], ["Prefix", "017"], ["Original operator", "Grameenphone"], ["Caveat", "If the number was ported, the current network may differ"]]
  ),
  tips=[
    "Always check the length first. A number with 10 or 12 digits after the leading zero is almost always a typing mistake.",
    "Remember that +880 replaces the leading zero. Writing +8800171... with an extra zero is a common error that makes a valid number look invalid.",
    "Use the result as a hint only. Number portability means a 019 number can now be on a different network.",
    "Before sending money to a mobile number, confirm it with the recipient by voice or message, not just by prefix.",
    "Do not assume the prefix tells you the owner, the location or the type of plan. It says nothing about those.",
    "If you are filling a form that asks for operator, ask the person or look at their SIM instead of guessing from the prefix.",
    "Check numbers from unknown senders carefully. A real prefix does not make a message or call trustworthy.",
    "Avoid pasting lists of other people's numbers into any online tool unless you need to. Check one number at a time."
  ],
  usecases=[
    "Someone who has a number on a visiting card and wants to know which network it started on before calling or recharging.",
    "A shop or office staff member cleaning a contact list and checking that each number has a valid format.",
    "Students and developers who need to learn or test the Bangladeshi mobile number structure.",
    "People who received a missed call and want to know if the number looks like a normal local mobile number.",
    "Anyone filling an online form that asks for the number in +880 format and wants to convert it correctly."
  ],
  faqs=[
    ("What does the 01 at the start mean?", "In Bangladesh every mobile number starts with 01 in local form. The digit after it is the operator prefix. In +880 form the 0 is dropped, so the number begins +8801 and then the prefix digit."),
    ("Can I type the number with +880?", "Yes. You can type +8801712345678, 8801712345678, 01712345678 or 1712345678. The tool removes spaces and dashes, converts to the local form and then checks the length and the prefix."),
    ("Why does the tool say the format is invalid?", "Usually the length is wrong, or the number does not start with 01 after the country code is removed. Check for a missing digit, an extra zero after +880 or letters typed by mistake."),
    ("Is 013 a valid prefix?", "Yes. This tool lists 013 under Grameenphone alongside 017. If your number begins with 013 and the format is correct, the tool shows Grameenphone as the original operator."),
    ("Does the tool know my balance or package?", "No. It only reads the prefix. It cannot see balance, package, owner, location or whether the SIM is active. For those, use the operator's own app or service."),
    ("Can I find the owner's name from the number?", "No. This page does not identify people and it does not look up any database. It only splits the number into its parts and reads the prefix."),
    ("What is the difference between 016 and 018?", "In this tool both prefixes belong to Robi. Having two prefixes for one operator is normal, and the extra prefix does not mean a different plan or a different type of service."),
    ("Is the number I type saved anywhere?", "No. The check runs in your browser, nothing is sent to a server by this page, and clearing the field removes it from the screen."),
    ("Will new prefixes be added?", "The tool follows the prefix list shown on this page. If the national numbering plan changes, the list here will be updated, so check the regulator's notices for the latest information.")
  ],
  sources=[("Bangladesh Telecommunication Regulatory Commission", "https://www.btrc.gov.bd")],
  related=["nid-number-checker", "bangla-number-converter", "application-generator", "cv-generator"]
)

# ---------------------------------------------------------------- NID number checker
C["nid-number-checker"] = dict(
  h1="NID Number Format Checker: 10, 13 and 17 Digit Pattern",
  tldr="This tool checks only the format of a Bangladesh NID number: 10 digits for the smart card number, 13 digits, or 17 digits for the older long number. It does not verify identity, contact the Election Commission or tell you who the number belongs to. Never share your NID publicly.",
  bn_name="এনআইডি নম্বর ফরম্যাট চেকার",
  bn_kw=["এনআইডি নম্বর চেক", "জাতীয় পরিচয়পত্র নম্বর ফরম্যাট", "এনআইডি ১০ ডিজিট", "এনআইডি ১৩ ডিজিট", "এনআইডি ১৭ ডিজিট", "এনআইডি কার্ড নম্বর কত ডিজিট", "স্মার্ট কার্ড এনআইডি নম্বর", "পুরাতন এনআইডি নম্বর", "এনআইডি নম্বর সঠিক কিনা", "এনআইডি নম্বর ভ্যালিডেশন", "১৭ ডিজিটের এনআইডি ১০ ডিজিট করার নিয়ম", "জন্ম সাল দিয়ে এনআইডি", "এনআইডি নম্বর কিভাবে লিখব", "জাতীয় পরিচয়পত্র যাচাই", "এনআইডি নম্বর নিরাপত্তা", "এনআইডি ফর্ম পূরণ", "নির্বাচন কমিশন এনআইডি", "এনআইডি নম্বর দেখার নিয়ম", "এনআইডি ভুল নম্বর"],
  kw_extra=["nid number checker", "nid number format bangladesh", "nid 10 digit", "nid 13 digit", "nid 17 digit", "how many digits nid bangladesh", "smart card nid number length", "old nid number 13 digit", "nid 17 digit to 10 digit", "nid number validator", "bangladesh national id format", "nid number check online", "nid number valid or not", "nid format checker", "is my nid number correct", "nid number pattern", "nid with birth year 17 digit", "convert 13 digit nid to 17 digit", "nid verification vs format check", "election commission nid", "nid server copy warning", "nid number privacy", "do not share nid number", "nid number wrong length", "bangladesh nid digits explained", "nid form fill number", "national id card bd number", "nid card number kivabe dekhbo", "nid number lekha", "nid number length checker"],
  what=[
    "The National Identity card in Bangladesh carries an identity number that appears in a few formats. The smart card number is 10 digits. Older cards used a 13-digit number, and some documents and forms refer to a 17-digit number that begins with the year of birth. Different forms and offices ask for different lengths, so it is common to be unsure whether the number you typed has the right shape.",
    "This tool answers one narrow question: does the number you typed look like a 10, 13 or 17 digit NID number? It removes spaces, checks that only digits remain and compares the length. It does not know whether the number exists, whether it was issued to you or to anyone, or whether the card is valid. Those questions can only be answered by the Election Commission, which issues and manages the National ID.",
    "Because an NID number is sensitive personal information, the check runs in your browser and nothing is stored or sent from this page. Even so, treat the number carefully. Do not post it publicly, do not photograph the card for strangers and be cautious about any site or caller who asks for it. If you only need to test the format, you can type a sample number instead of your own."
  ],
  steps=[
    ("Type the number", "Enter the NID number without letters. Spaces and dashes are ignored, so you can paste it as printed."),
    ("Let the digits be counted", "The tool removes spaces, confirms that only digits remain and counts them."),
    ("Read the format result", "A count of 10, 13 or 17 digits is reported as a matching format. Any other length is reported as not matching a known format."),
    ("Do not treat it as verification", "A matching format only means the shape looks right. It does not mean the number is real or that it belongs to the person using it."),
    ("Verify through the official service if needed", "If a form or service needs the number verified, use the Election Commission's official service and follow its instructions.")
  ],
  formula=dict(
    title="NID formats this tool recognises",
    body=[
      "The tool recognises three lengths only. It checks the number of digits and that every character is a digit. It does not apply any hidden calculation to confirm identity.",
      "A format match is not proof of validity. Always rely on the official service for verification."
    ],
    table=[["Format", "Digits", "Typical context"], ["Smart card number", "10", "Current smart National ID card"], ["Older number", "13", "Older NID number format on some documents"], ["Long number", "17", "Older long number, often starting with the year of birth"]]
  ),
  example=dict(
    title="Sample checks (invented numbers)",
    body="These numbers are made up only to show how the tool reports length. Do not use real numbers in screenshots.",
    rows=[["1234567890", "10 digits, matches the 10-digit format"], ["1234567890123", "13 digits, matches the 13-digit format"], ["12345678901234567", "17 digits, matches the 17-digit format"], ["123456789", "9 digits, does not match a known format"], ["12345 67890 1", "Spaces ignored, 11 digits, does not match"]]
  ),
  tips=[
    "Never post your NID number or a photo of your card on social media, in public groups or in comments.",
    "Share the number only with institutions that have a genuine reason to ask, such as a bank, a government office or your employer.",
    "Be careful with messages or calls asking you to confirm your NID urgently. They are a common way to steal personal data.",
    "When you must send a photocopy, write the purpose and date across it so it cannot be reused for something else.",
    "Use a sample number if you only want to see how the format check behaves.",
    "Check your digits twice before submitting a form. A single missing or extra digit usually causes rejection.",
    "If your 17-digit and 10-digit numbers differ, use whichever one the form asks for and confirm with the issuing office when unsure.",
    "Remember that this page cannot tell you if a card is fake or genuine. It cannot detect forged numbers."
  ],
  usecases=[
    "Someone filling an online form who wants to confirm the number has the expected length before submitting.",
    "Office staff entering data who want a quick check for typing slips such as a missing digit.",
    "Students and developers learning about the NID number formats for a project or a form validator.",
    "People comparing the number on an old card and a smart card to understand why the lengths differ.",
    "Anyone who received a form number and wants to see if it is plausible without sending it to anyone."
  ],
  faqs=[
    ("Can this tool tell me if an NID is real?", "No. It only counts digits. A number can have the right length and still not exist or belong to someone else. Real verification can only be done through the Election Commission's official services."),
    ("Why are there 10, 13 and 17 digit numbers?", "Different generations of the National ID used different formats. The smart card uses 10 digits, while older documents used 13 or 17 digits. Which one a form needs depends on the form."),
    ("Is the 17-digit number the same as the 10-digit number?", "They are related to the same person's record, but they are not the same string of digits. Use the length that the form asks for and do not try to guess a conversion."),
    ("Does the tool store the number I type?", "No. The check runs in your browser, nothing is sent to a server by this page and the number disappears when you clear the field or close the tab."),
    ("What if my number is rejected as the wrong length?", "Count the digits again and look for a missing, extra or swapped digit. Remove letters and punctuation. If the card itself shows another length, check the card or ask the issuing office."),
    ("Is it safe to type my real NID here?", "The page does not send it anywhere, but it is still safer to avoid typing sensitive numbers on shared computers. You can test with a sample number instead of your real one."),
    ("Can I find someone's details from their NID?", "No. This page does not look up any person or database and it must not be used to try to identify anyone. Looking up another person's data without a lawful reason is not appropriate."),
    ("Does a valid format mean I can open an account?", "No. Banks and services do their own checks with official systems. A correct format is only the first step and does not replace their verification."),
    ("Where do I verify or correct my NID?", "Use the Election Commission's official channels and offices. The Election Commission issues and manages the National ID, so follow the instructions published on its official website.")
  ],
  sources=[("Bangladesh Election Commission", "https://www.ec.gov.bd")],
  related=["mobile-operator-detector", "age-calculator", "application-generator", "cv-generator"]
)

# ---------------------------------------------------------------- Application generator
C["application-generator"] = dict(
  h1="Application Writer: Leave and Job Application in Bangla and English",
  tldr="Choose school leave, office leave or job application, pick Bangla or English, fill in your details and get an editable draft you can copy or print. The text is a template, so read it, adjust it to your situation and check the format your school or employer expects before sending.",
  bn_name="আবেদনপত্র লেখার টুল (ছুটি ও চাকরি)",
  bn_kw=["ছুটির দরখাস্ত", "ছুটির আবেদন লেখার নিয়ম", "স্কুলের ছুটির দরখাস্ত", "অফিসের ছুটির আবেদন", "চাকরির আবেদনপত্র", "চাকরির দরখাস্ত বাংলা", "অসুস্থতার জন্য ছুটির আবেদন", "বাংলায় দরখাস্ত লেখা", "ইংরেজিতে ছুটির দরখাস্ত", "আবেদনপত্র নমুনা", "দরখাস্ত লেখার ফরম্যাট", "প্রধান শিক্ষকের কাছে ছুটির আবেদন", "ব্যবস্থাপকের কাছে ছুটির আবেদন", "অনলাইন দরখাস্ত জেনারেটর", "দরখাস্ত প্রিন্ট করা", "সরকারি চাকরির আবেদন নমুনা", "দরখাস্ত কিভাবে লিখতে হয়", "তিন দিনের ছুটির দরখাস্ত", "বিনামূল্যে দরখাস্ত লেখার টুল"],
  kw_extra=["leave application bangla", "chhutir darkhasto", "darkhasto lekha", "school leave application", "sick leave application for school", "office leave application", "leave application for employee", "job application bangla", "job application letter bangladesh", "application for job format", "bangla application writing", "english application writing", "application generator online", "application writer bangladesh", "leave application sample", "casual leave application", "sick leave application office", "application to headmaster for leave", "application to manager for leave", "application for three days leave", "darkhasto format bangla", "application letter template", "formal application format bd", "application print pdf", "copy paste application", "bangla darkhasto generator", "chakrir darkhasto", "application for leave of absence", "free application maker", "darkhasto kivabe likhte hoy"],
  what=[
    "A written application is still the normal way to ask for leave at school or at work, and to apply for a job in Bangladesh. It follows a familiar shape: a date, the person you are writing to, a subject line, a polite salutation, a short body that states your request and reason, and a closing with your name and signature. Getting the shape right takes time when you are in a hurry, and many people want it in both Bangla and English.",
    "The Application Writer gives you that shape ready-made. You pick one of three templates, which are school leave, office leave and job application, and choose Bangla or English. You then fill in fields such as your name, class or designation, dates, reason and the name of the person or organisation. The tool builds a draft in the text box. You can edit any word in the box before you copy the text or print it.",
    "The draft is only a template. Schools and employers can have their own formats, mandatory forms or online systems, so read the text, change what does not fit and follow any instructions you were given. The page does not send the application anywhere, does not store your details and does not guarantee that leave will be approved or that a job application will succeed."
  ],
  steps=[
    ("Choose the application type", "Select school leave, office leave or job application. Each has its own fields and wording."),
    ("Choose the language", "Pick Bangla or English. You can switch and compare, but you may need to retype names in the other script."),
    ("Fill in the fields", "Enter your name, the recipient, dates, reason and any other details asked. Leave out what does not apply."),
    ("Edit the draft", "The generated text appears in an editable box. Change the wording, shorten it or add a line before you use it."),
    ("Copy or print", "Copy the text to paste into a document or message, or use Print to make a paper copy. Sign it by hand if a signature is expected.")
  ],
  formula=dict(
    title="Parts of a formal application",
    body=[
      "Most applications in Bangladesh follow the same order of parts. The table shows what each part does so you can check any draft against it.",
      "Your institution may ask for a different layout, so treat this as a general guide."
    ],
    table=[["Part", "What it contains", "Tip"], ["Date", "The date of writing", "Put it at the top"], ["Recipient", "Name or title and the institution", "Use the correct title"], ["Subject", "One line stating the purpose", "Keep it short and clear"], ["Salutation", "Respected Sir or Madam", "Match the formality"], ["Body", "Request, reason and period", "Two or three short paragraphs"], ["Closing", "Thanks, yours faithfully or obediently", "Match the language"], ["Name and signature", "Your name, class or designation", "Sign by hand"]]
  ),
  example=dict(
    title="A sample school leave entry (invented details)",
    body="The details below are made up to show how the fields are used.",
    rows=[["Type and language", "School leave, English"], ["Name and class", "Rahim Uddin, Class 8, Roll 12"], ["Addressed to", "The Headmaster"], ["Reason", "Fever and doctor's advice to rest"], ["Period", "Three days, dates as you enter them"], ["Output", "An editable letter with subject, body and closing"]]
  ),
  tips=[
    "State the reason honestly and briefly. A short, clear request is easier to approve than a long explanation.",
    "Always include the exact dates or the number of days. Vague requests cause delays.",
    "Check the spelling of the recipient's name and title. A wrong title looks careless.",
    "For a job application, mention the position and where you saw the advertisement, and attach your CV if required.",
    "Keep the tone polite and formal in both languages. Avoid slang and abbreviations.",
    "Read the final text aloud once. It catches missing words faster than reading silently.",
    "Follow the instructions in the circular or notice. If it asks for a form, an email or a deadline, those override any template.",
    "Keep a copy of what you sent. For leave, a signed or stamped copy can help later if there is a question."
  ],
  usecases=[
    "Students who need a quick school leave letter for illness, a family event or other genuine reason.",
    "Employees writing a formal leave request to a manager or HR when no standard form exists.",
    "Job seekers who want a clean covering application to go with their CV.",
    "Parents helping children learn how a formal letter in Bangla or English is structured.",
    "Anyone who needs a printed draft quickly and prefers to edit instead of starting from a blank page."
  ],
  faqs=[
    ("Are the applications written automatically for me?", "The tool fills a template with the details you enter and shows the result in a text box. It is not a personalised letter, so you should read it and adjust the wording to fit your situation."),
    ("Can I change the text after it is generated?", "Yes. The box is editable. Fix names, change dates, shorten sentences or add a line before you copy or print it. Your edits stay on the page until you leave or reset it."),
    ("Does it work in Bangla?", "Yes. You can choose Bangla for each application type. Type Bangla or English in the fields as needed. Check that names and dates appear the way you want in the final text."),
    ("Is my information saved or uploaded?", "No. The text is built in your browser, nothing is sent to a server by this page and your details disappear when you close or refresh the tab."),
    ("Will my school or office accept this?", "That depends on them. Many accept a simple signed letter, but some require a specific form or an online request. Check their rules and use this only as a starting draft."),
    ("Can I use it for a government job?", "You can use the job application template as a draft, but government circulars usually specify the exact method, documents and format. Follow the circular first and adapt the text to it."),
    ("How do I print the application?", "Use the Print option on the page or copy the text into a document and print from there. Sign by hand after printing when a signature is expected."),
    ("What should I write as the reason for leave?", "Write the true reason in one or two plain lines, such as illness or a family event. Attach supporting papers like a medical certificate if your institution asks for them."),
    ("Can I send it by email or messaging app?", "Yes, if the recipient accepts it. Copy the text into the message or a document and attach any required files. Use a clear subject line and your full name.")
  ],
  sources=[("Bangladesh National Portal", "https://bangladesh.gov.bd")],
  related=["cv-generator", "class-routine-maker", "bangla-word-counter", "banglish-to-bangla"]
)

# ---------------------------------------------------------------- CV generator
C["cv-generator"] = dict(
  h1="Free CV Maker Online: Bangla and English, Print as PDF",
  tldr="Fill in your details, education, experience and skills, watch the one-page CV update live, then press Print to save it as PDF from your browser. Write in Bangla or English, with one item per line in the list fields. No sign-up, and your information stays in your browser.",
  bn_name="সিভি মেকার (বাংলা ও ইংরেজি)",
  bn_kw=["সিভি মেকার", "অনলাইন সিভি তৈরি", "বায়োডাটা মেকার", "বাংলা সিভি তৈরির নিয়ম", "ফ্রি সিভি জেনারেটর", "সিভি লেখার নিয়ম", "সিভি পিডিএফ করার উপায়", "চাকরির সিভি নমুনা", "ফ্রেশার সিভি ফরম্যাট", "একপৃষ্ঠার সিভি", "বায়োডাটা তৈরি", "রিজিউম মেকার বাংলাদেশ", "সিভি ডাউনলোড পিডিএফ", "ইংরেজি সিভি তৈরি", "সিভিতে কী কী লিখতে হয়", "শিক্ষাগত যোগ্যতা সিভিতে লেখা", "সিভির দক্ষতা অংশ", "সিভি প্রিন্ট করার নিয়ম", "মোবাইলে সিভি বানানো"],
  kw_extra=["cv maker bangladesh", "cv generator online", "free cv maker", "cv maker bangla", "bio data maker bd", "resume maker bangla", "cv format for job bd", "cv for fresher bangladesh", "one page cv template", "cv print as pdf", "cv download pdf free", "cv maker no sign up", "cv maker without login", "cv writing bangladesh", "how to write cv in bangladesh", "cv sections education experience skills", "simple cv template", "english cv maker", "bangla cv template", "biodata format bangladesh", "cv maker on mobile", "cv with photo or without", "cv for private job bd", "cv for bank job", "student cv sample", "cv skills section examples", "cv objective sample", "cv maker offline", "resume builder free bd", "cv banano", "biodata banano"],
  what=[
    "A CV is a short document that tells an employer who you are, what you have studied, what work you have done and what you can do. In Bangladesh, employers, banks, NGOs and companies usually ask for a CV or bio data with an application, and many candidates need one quickly for a circular with a close date. A clean, readable CV makes it easier for the reader to find what they need.",
    "The CV Maker gives you a form on one side and a live preview on the other. You enter your name, contact details, a short profile or objective, and then lists for education, experience and skills. For the list fields, type one item per line and the tool turns each line into a neat entry. You can type in Bangla, English or a mix, so you can prepare a Bangla CV for one employer and an English one for another.",
    "When the preview looks right, press Print and choose Save as PDF in your browser's print window, or print on paper. Everything is built in your browser. Your details are not uploaded, no account is needed and nothing is kept after you close the tab, so copy your text somewhere safe if you want to reuse it later. The tool lays out the CV, but the facts and the wording are yours, so make sure they are accurate."
  ],
  steps=[
    ("Enter your basic details", "Type your name, phone, email and address. Add the job title you want or a short profile line if you like."),
    ("Add education", "Write one item per line, for example the degree, the institution and the year. Start with the most recent."),
    ("Add experience", "Write one item per line with the role, the organisation and the period. Add a short note about what you did if there is space."),
    ("Add skills", "List skills one per line, such as software, languages or practical abilities that fit the job."),
    ("Check the preview and print", "Read the live preview, fix errors and press Print. In the print window choose Save as PDF or send it to a printer.")
  ],
  formula=dict(
    title="What a one-page CV usually contains",
    body=[
      "A good one-page CV keeps a fixed order so a reader can scan it in under a minute. The table lists the common sections and how to use each.",
      "Adapt the content to the job. Different employers may ask for extra items such as references or a photo."
    ],
    table=[["Section", "What to include", "Tip"], ["Header", "Name, phone, email, address", "Use an email that looks professional"], ["Profile", "Two lines about your goal", "Optional, keep it specific"], ["Education", "Degree, institution, year", "Most recent first"], ["Experience", "Role, organisation, period", "Describe results, not duties only"], ["Skills", "Tools and abilities", "Match the job description"], ["Extra", "Languages, training, activities", "Only what is relevant"]]
  ),
  example=dict(
    title="A sample entry (invented details)",
    body="The details below are made up to show how the list fields work.",
    rows=[["Name", "Sumaiya Akter"], ["Education (one per line)", "BBA, Accounting, 2023\nHSC, Business Studies, 2018"], ["Experience (one per line)", "Intern, a local trading company, six months"], ["Skills (one per line)", "MS Excel\nBangla and English typing\nCustomer communication"], ["Result", "A formatted one-page CV in the preview, ready to print"]]
  ),
  tips=[
    "Keep it to one page. A reader may see dozens of CVs, so put the most important points first.",
    "Write only true information. Employers often verify details and a false claim can cost you the job.",
    "Use the same spelling of your name and dates as on your certificates.",
    "Tailor the skills list to each job. Copy words from the circular where they honestly describe you.",
    "Use a professional email address, not a nickname.",
    "Avoid long paragraphs. Short lines under each heading are easier to read.",
    "Check the preview for typos in both Bangla and English before printing, and ask someone else to read it.",
    "Be careful with personal data. Share only what the employer needs, and avoid putting your NID number on a CV unless it is specifically required."
  ],
  usecases=[
    "Fresh graduates preparing their first CV for a private job or an internship.",
    "Job seekers who need a Bangla CV for one application and an English one for another.",
    "Students applying for scholarships, training or part-time work that asks for a short bio data.",
    "People who need a printed CV quickly at a shop or cyber cafe and want a clean layout.",
    "Professionals who want to refresh an old CV and save it as a PDF."
  ],
  faqs=[
    ("Do I need to sign up to make a CV?", "No. You can open the page, fill the form and print right away. There is no account, no payment and no download of an app, and the tool works in a normal browser on a phone or a computer."),
    ("How do I save the CV as a PDF?", "Press the Print button and in the print window choose Save as PDF as the destination, then save the file. On some phones the option is called Save as PDF or Share in the print preview."),
    ("Is my personal information uploaded?", "No. The CV is built in your browser and nothing is sent to a server by this page. Your text disappears when you close or refresh the tab, so keep your own copy if you want to reuse it."),
    ("Can I write my CV in Bangla?", "Yes. You can type Bangla, English or both in any field. If a Bangla font looks different in the PDF, check the preview before you print and adjust long lines so they do not wrap awkwardly."),
    ("How do I enter several items in education or skills?", "Put each item on its own line. Press Enter after each one. The tool turns every line into a separate entry in the preview, so avoid commas that join unrelated items."),
    ("Should I add a photo?", "Add a photo only if the circular asks for it. Many employers do not require one. If a passport-size photo is required, follow the instructions in the circular."),
    ("How long should my CV be?", "One page is enough for most beginners and early career applicants. Include only what helps for the job. If you have a long career, keep the most relevant roles and shorten older ones."),
    ("Will this CV pass automated screening?", "The layout is simple text, which is easier for many systems to read, but no tool can promise results. Use clear headings and words that match the job description honestly."),
    ("Can I edit the CV later?", "You can edit the fields anytime while the page is open. Because nothing is saved after you leave, copy your text into a document or save the PDF so you can come back to it.")
  ],
  sources=[("Bangladesh National Portal", "https://bangladesh.gov.bd")],
  related=["application-generator", "bangla-word-counter", "phonetic-bangla-typing", "age-calculator"]
)

# ---------------------------------------------------------------- RUET admission result
C["ruet-admission-result"] = dict(
  h1="RUET Admission Result: Official Link and Roll Check",
  tldr="Rajshahi University of Engineering and Technology (RUET) publishes its admission results on its official admission portal, with notices on ruet.ac.bd. You need your admission roll. This page is a quick link only. It is not the publisher and not affiliated with RUET, so confirm everything on the official portal.",
  bn_name="রুয়েট ভর্তি পরীক্ষার ফলাফল",
  bn_kw=["রুয়েট ভর্তি পরীক্ষার ফলাফল", "রুয়েট ভর্তি রেজাল্ট", "রাজশাহী প্রকৌশল ও প্রযুক্তি বিশ্ববিদ্যালয় ভর্তি ফল", "রুয়েট মেধাতালিকা", "রুয়েট ভর্তি রেজাল্ট রোল নম্বর দিয়ে", "রুয়েট ভর্তি পরীক্ষার ফল কবে", "রুয়েট ভর্তি পরবর্তী ধাপ", "রুয়েট বিভাগ পছন্দ", "রুয়েট ভর্তি অপেক্ষমাণ তালিকা", "রুয়েট ভর্তি নোটিশ", "ইঞ্জিনিয়ারিং ভর্তি রেজাল্ট", "রুয়েট ভর্তি পোর্টাল", "রুয়েট ভর্তি পরীক্ষার ফল দেখার নিয়ম", "রুয়েটের অফিসিয়াল ওয়েবসাইট", "প্রকৌশল বিশ্ববিদ্যালয় ভর্তি ফলাফল", "রুয়েট ভর্তি যোগ্যতা", "রুয়েট ভর্তি জাল সাইট", "রুয়েট ফলাফল মোবাইলে দেখা"],
  kw_extra=["ruet admission result", "ruet admission result by roll", "ruet merit list", "ruet admission result kobe dibe", "admission.ruet.ac.bd", "ruet admission portal", "ruet admission notice", "rajshahi engineering university result", "ruet department choice", "ruet waiting list", "ruet admission result not showing", "ruet admission official website", "ruet admission fake site", "ruet admission result check", "ruet admission test result", "ruet first year admission", "ruet admission next steps", "ruet admission re-scrutiny", "ruet admission roll number", "ruet admission result today", "ruet admission result with marks", "ruet admission circular", "ruet admission result mobile", "ruet engineering admission result", "ruet admit card", "ruet portal login", "ruet selected candidates", "ruet admission result link"],
  what=[
    "Rajshahi University of Engineering and Technology, usually called RUET, is a public engineering university in Bangladesh. Applicants for first-year undergraduate places sit an admission test, and the university announces the outcome through its official admission portal and its notice board on ruet.ac.bd. The eligibility rules, the test format and the programs offered are explained in the admission circular for each cycle.",
    "On the official portal you use your admission roll to see the outcome. Depending on the stage, the portal can show whether you were selected and what to do next, such as logging in to submit department choices or complete other steps as announced by the university. Any later lists, waiting lists or other processes, if they exist, are described only in official notices.",
    "This page is a quick link only. You type your roll here, a short countdown runs and you are redirected to the official RUET admission portal in a new tab. This site does not publish the result, does not hold your marks and is not affiliated with RUET. It also does not state dates, cut-offs, seat numbers or fees, because those change each cycle and must be read from the official notice. If anything on this page differs from the official site, trust the official site."
  ],
  steps=[
    ("Find your admission roll", "Locate the roll on your admit card or application receipt for the RUET admission test."),
    ("Type it on this page", "Enter the roll number in the form and press View result."),
    ("Wait for the redirect", "After the countdown the official RUET admission portal opens in a new tab."),
    ("Follow the portal instructions", "Enter your roll and any other detail the official portal asks for, and read what it displays."),
    ("Save and read the notice", "Save a screenshot and read the official notice for the next stage, such as department choice or enrolment, if one is announced.")
  ],
  formula=dict(
    title="RUET admission result at a glance",
    body=[
      "Checking the result is simple, but it helps to know what to prepare and where each piece of information comes from. The table is a general guide only.",
      "Details such as stages and procedures can change, so always confirm with the current official circular."
    ],
    table=[["What you need", "Where it comes from", "Format"], ["Admission roll", "Admit card or application receipt", "As printed"], ["Official portal", "Notice on ruet.ac.bd or the portal link", "Official RUET address only"], ["Login details, if asked", "Your own application", "Keep private"], ["Next-stage details", "Official notice", "Read on the official site"]]
  ),
  example=dict(
    title="A sample entry (fake number)",
    body="The roll below is invented to show the format.",
    rows=[["Admission roll", "1234567"], ["Where to type it", "Roll field here, then the official RUET portal"], ["Result shown", "As displayed by the official portal"]]
  ),
  tips=[
    "Use only the official RUET admission portal or ruet.ac.bd. Other sites that claim to publish results may be fake.",
    "Never pay anyone for a seat, an early result or a better position in a list.",
    "Keep your admit card and application details safe. You may need them at later stages.",
    "Never share a portal password or login details with agents or in public groups.",
    "If the portal is slow, wait and retry later instead of refreshing continuously.",
    "Read the notice carefully for any follow-up step and its deadline. Missing it can affect your place.",
    "Take screenshots of the result and the instructions shown by the official portal.",
    "Keep your original certificates and photographs ready in case the notice asks for verification."
  ],
  usecases=[
    "Applicants who sat the RUET admission test and want the official link quickly.",
    "Parents who want to avoid unofficial sites on result day.",
    "Coaching centres that guide students through the next steps.",
    "Students who also apply to other engineering universities and want to compare processes.",
    "Applicants who lost their admit card and need to recall the roll format."
  ],
  faqs=[
    ("Which website publishes the RUET result?", "The official RUET admission portal and the notice section of ruet.ac.bd. This page links to the portal but does not publish or hold any result itself."),
    ("Is this site affiliated with RUET?", "No. This is an independent helper page and is not affiliated with RUET or any university. It only provides a link, so always confirm your result and instructions on the official RUET site."),
    ("Does this page show the exam date or cut-off?", "No. Dates, cut-offs, seat numbers and fees change by cycle and are not stated here. Read them in the official circular and notices published by the university."),
    ("What happens after I am selected?", "The official notice describes the next stage, which may involve logging in to the portal, giving department choices and completing enrolment steps. Follow the instructions and deadlines written there."),
    ("What if I am not selected?", "Read the official notice about any waiting list or further process. Other universities have their own admission processes, so also keep an eye on their notices and circulars."),
    ("The portal does not show my roll. What should I do?", "Check every digit against your admit card, confirm the result has been published and wait if the portal is busy. If the problem continues, use the contact details in the official notice."),
    ("Is there a re-scrutiny option?", "If the university offers one, the rules and deadlines are in the official notice. Read them carefully before you act, and do not trust anyone who promises to change marks."),
    ("Can I use this page on a phone?", "Yes. The form and the official portal both work in a mobile browser, though a larger screen can make reading notices and filling choices easier."),
    ("Does this site charge for the result?", "No. This page is free and the official result is free to view. Do not pay anyone who claims they can show or change a result for money.")
  ],
  sources=[("Rajshahi University of Engineering and Technology (official)", "https://www.ruet.ac.bd")],
  related=["du-admission-result", "gst-admission-result", "jnu-admission-result", "admission-marks-calculator"]
)

# ---------------------------------------------------------------- JnU admission result
C["jnu-admission-result"] = dict(
  h1="JnU Admission Result: Official Link and Roll Check",
  tldr="Jagannath University (JnU) publishes its admission test results through its official admission site, with notices on jnu.ac.bd. You need your admission roll. This page is a quick link only. It is not the publisher and not affiliated with JnU, so confirm everything on the official site.",
  bn_name="জগন্নাথ বিশ্ববিদ্যালয় ভর্তি পরীক্ষার ফলাফল",
  bn_kw=["জগন্নাথ বিশ্ববিদ্যালয় ভর্তি পরীক্ষার ফলাফল", "জবি ভর্তি রেজাল্ট", "জবি ভর্তি ফল", "জবি ভর্তি মেধাতালিকা", "জবি ভর্তি রেজাল্ট রোল নম্বর দিয়ে", "জবি ক ইউনিট রেজাল্ট", "জবি খ ইউনিট রেজাল্ট", "জবি গ ইউনিট রেজাল্ট", "জবি ঘ ইউনিট রেজাল্ট", "জবি ভর্তি পরীক্ষার ফল কবে", "জবি ভর্তি পরবর্তী ধাপ", "জবি ভর্তি নোটিশ", "জবি ভর্তি অপেক্ষমাণ তালিকা", "জগন্নাথ বিশ্ববিদ্যালয়ের অফিসিয়াল ওয়েবসাইট", "জবি ভর্তি পুনর্নিরীক্ষণ", "জবি ভর্তি ফল দেখার নিয়ম", "জবি ভর্তি জাল সাইট", "জবি ভর্তি ফলাফল মোবাইলে"],
  kw_extra=["jnu admission result", "jagannath university admission result", "jnu admission result by roll", "jnu merit list", "jnu admission result kobe dibe", "jnuadmission.com", "jnu admission portal", "jnu admission notice", "jnu a unit result", "jnu b unit result", "jnu c unit result", "jnu d unit result", "jnu admission result not showing", "jnu admission official website", "jnu admission fake site", "jnu admission result check", "jnu admission test result", "jnu admission next steps", "jnu admission waiting list", "jnu admission re-scrutiny", "jnu admission roll number", "jnu admission result today", "jnu admission result with marks", "jnu admission circular", "jnu unit wise result", "jnu admit card", "jnu admission result mobile", "jnu admission result link"],
  what=[
    "Jagannath University, commonly called JnU, is a public university in Dhaka. Applicants for undergraduate places sit an admission test in the unit that matches their academic background, and the university announces the outcome through its official admission site and its notice section on jnu.ac.bd. The eligibility conditions, test format and units are explained in the admission circular for each cycle.",
    "On the official admission site you use your admission roll to see the outcome. Depending on the stage, the site can show whether you qualified and give information about the next steps, such as choosing a subject or completing enrolment as announced by the university. Any later lists, waiting lists or other processes, if they exist, are described only in official notices.",
    "This page is a quick link only. You type your roll here, a short countdown runs and you are redirected to the official JnU admission site in a new tab. This site does not publish the result, does not hold your marks and is not affiliated with JnU. It also does not state dates, cut-offs, seat numbers or fees, because those change each cycle and must be read from the official notice. If anything on this page differs from the official site, trust the official site."
  ],
  steps=[
    ("Find your admission roll", "Locate the roll on your admit card or application receipt for the JnU admission test."),
    ("Type it on this page", "Enter the roll number in the form and press View result."),
    ("Wait for the redirect", "After the countdown the official JnU admission site opens in a new tab."),
    ("Follow the site instructions", "Enter your roll and any other detail the official site asks for, and read what it displays for your unit."),
    ("Save and read the notice", "Save a screenshot and read the official notice for the next stage, such as subject choice or enrolment, if one is announced.")
  ],
  formula=dict(
    title="JnU admission result at a glance",
    body=[
      "Checking the result is simple, but it helps to know what to prepare and where each piece of information comes from. The table is a general guide only.",
      "Details such as unit structure and stages can change, so always confirm with the current official circular."
    ],
    table=[["What you need", "Where it comes from", "Format"], ["Admission roll", "Admit card or application receipt", "As printed"], ["Official site", "Notice on jnu.ac.bd or the site link", "Official JnU address only"], ["Details the site asks for", "Your own application", "Keep private"], ["Next-stage details", "Official notice", "Read on the official site"]]
  ),
  example=dict(
    title="A sample entry (fake number)",
    body="The roll below is invented to show the format.",
    rows=[["Admission roll", "1234567"], ["Where to type it", "Roll field here, then the official JnU site"], ["Result shown", "As displayed by the official site"]]
  ),
  tips=[
    "Use only the official JnU admission site or jnu.ac.bd. Other sites that claim to publish results may be fake.",
    "Never pay anyone for a seat, an early result or a better position in a list.",
    "Keep your admit card and application details safe. You may need them at later stages.",
    "Never share your login details or application information with agents or in public groups.",
    "If the site is slow, wait and retry later instead of refreshing continuously.",
    "Read the notice carefully for any follow-up step and its deadline. Missing it can affect your place.",
    "Take screenshots of the result and the instructions shown by the official site.",
    "Keep your original certificates ready in case the notice asks for verification."
  ],
  usecases=[
    "Applicants who sat the JnU admission test and want the official link quickly.",
    "Parents who want to avoid unofficial sites on result day.",
    "Coaching centres that guide students through the next steps.",
    "Students who also apply to other public universities and want to compare processes.",
    "Applicants who lost their admit card and need to recall the roll format."
  ],
  faqs=[
    ("Which website publishes the JnU result?", "The official JnU admission site and the notice section of jnu.ac.bd. This page links to the official site but does not publish or hold any result itself."),
    ("Is this site affiliated with JnU?", "No. This is an independent helper page and is not affiliated with Jagannath University or any university. It only provides a link, so confirm your result and instructions on the official JnU site."),
    ("Does this page show the exam date or cut-off?", "No. Dates, cut-offs, seat numbers and fees change by cycle and are not stated here. Read them in the official circular and notices published by the university."),
    ("Is the result released unit by unit?", "The notice for each cycle explains how results are published. Do not assume the order. Check the official notice for your unit before you decide what to do."),
    ("What happens after I qualify?", "The official notice describes the next stage, which may include choosing a subject, verifying documents and enrolling. Follow the dates and instructions written there."),
    ("What if I did not qualify?", "Read the official notice about any waiting list or further process. Other universities have their own admission processes, so also keep an eye on their notices and circulars."),
    ("The site does not show my roll. What should I do?", "Check every digit against your admit card, confirm the result for your unit has been published and wait if the site is busy. If the problem continues, use the contact details in the official notice."),
    ("Is there a re-scrutiny option?", "If the university offers one, the rules and deadlines are in the official notice. Read them carefully before you act, and do not trust anyone who promises to change marks."),
    ("Does this site charge for the result?", "No. This page is free and the official result is free to view. Do not pay anyone who claims they can show or change a result for money.")
  ],
  sources=[("Jagannath University (official)", "https://www.jnu.ac.bd")],
  related=["du-admission-result", "gst-admission-result", "ruet-admission-result", "admission-marks-calculator"]
)
