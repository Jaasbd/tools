# Result link hub. One page per result at /tools/<slug>/. Edit URLs here or override them in Admin > Results hub.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tools import T, t

ROLL = dict(id="roll", label="Roll number", ph="Enter your roll number", req=True)
def nu_fields(roll_label="Exam roll number"):
    return [dict(id="roll", label=roll_label, ph="e.g. 1234567", req=True),
            dict(id="reg", label="Registration number", ph="e.g. 20212345678", req=True),
            dict(id="year", label="Exam year", type="year", req=True)]

def r(slug, name, short, title, desc, kw, intro, how, faqs, url, group, fields=None, rf=("roll",), fetchable=False, captcha=False, verify=False, note=""):
    t(slug, "results", name, short, title, desc, kw, intro, how, faqs)
    T[-1].update(kind="result", url=url, group=group, fields=fields or [ROLL], rf=list(rf), fetchable=fetchable, captcha=captcha, verify=verify, note=note)

NU_NOTE = "You need your exam roll, registration number and exam year."
for n, ordn in ((1, "1st"), (2, "2nd"), (3, "3rd"), (4, "4th")):
    r(f"nu-honours-{ordn}-year-result", f"NU Honours {ordn} Year Result", f"Open the National University Honours {ordn} year result with your roll and registration.",
      f"NU Honours {ordn} Year Result: Official Link and Roll Check",
      f"Check NU Honours {ordn} Year result. Enter exam roll, registration number and exam year, then open the official National University result portal for GPA and marksheet.",
      f"nu honours {ordn} year result, nu result, results.nu.ac.bd, honours {ordn} year result marksheet",
      f"Enter your details and go straight to the official National University result portal for the Honours {ordn} year examination.",
      f"Type your exam roll, registration number and exam year. Press View result. A short countdown runs, then you are taken to the official NU result site, where you choose Honours and {ordn} Year and enter the same details.",
      [("Where is the official NU result?", "On the National University result portal at results.nu.ac.bd. Notices are on nu.ac.bd."),
       ("Why do I have to enter the details again on the official site?", "This page is a quick link. We show your details in the popup so you can copy them. When live lookup is switched on, the result can also appear here."),
       ("Do I need a captcha?", "The official NU result page does not ask for one at the moment. If that changes, use the official site directly.")],
      "https://result.nu.ac.bd/", "NU", fields=nu_fields(), rf=("roll", "reg", "year"), fetchable=True, note=NU_NOTE)

r("nu-honours-admission-result", "NU Honours Admission Result", "Open the NU Honours 1st year admission result with your admission roll.",
  "NU Honours Admission Result: Official Link and Roll Check",
  "Quick link to the National University Honours 1st year admission result. Enter your admission roll and open the official applicant login.",
  "nu admission result, honours admission result, nu merit list, nu applicant login",
  "Enter your admission roll and go to the official NU admission site to see your merit list and release slip result.",
  "Type your admission roll and press View result. After the countdown you reach the official NU admission site. Log in as an applicant with your roll and PIN.",
  [("What do I need on the official site?", "Your admission roll number. The form may also ask for other details from your application."),
   ("The link does not open my result directly. Why?", "NU admission pages change each year, so this link may change. Check the NU admission notice if it does not open.")],
  "http://app55.nu.edu.bd/nu-web/admissionTestResultQueryForm", "NU", fetchable=True, verify=True, note="The official form may ask for more details than your roll number. NU changes this address for each admission year.")

r("mbbs-bds-admission-result", "MBBS & BDS Admission Result", "Medical and dental admission test result by roll number.",
  "MBBS & BDS Medical Admission Result by Roll Number",
  "Check MBBS and BDS medical admission test result by roll number. Quick access to the official DGHS result portal with merit status.",
  "mbbs result, medical admission result, bds result, result.dghs.gov.bd, dgme result",
  "Enter your medical admission roll number to open the official DGHS result portal.",
  "Type your admission test roll number and press View result. After a short countdown you go to the official result site.",
  [("Where is the official medical result?", "On the DGHS result portal at result.dghs.gov.bd. Notices are on dgme.gov.bd and dghs.gov.bd."),
   ("Can I apply for re-scrutiny?", "Re-scrutiny rules and dates are published in the official notice. Read it on dgme.gov.bd.")],
  "https://result.dghs.gov.bd/", "Medical", fetchable=True, note="Roll number only on the official site.")

r("du-admission-result", "DU Admission Result", "Dhaka University admission test result by roll number.",
  "DU Admission Result: Official Link (admission.eis.du.ac.bd)",
  "Quick link to the Dhaka University admission test result. Enter your roll and open the official DU admission portal.",
  "du admission result, dhaka university admission result, admission.eis.du.ac.bd, du merit list",
  "Enter your roll number to open the official Dhaka University admission portal.",
  "Type your admission roll and press View result. After the countdown the official DU admission site opens.",
  [("Where is the official DU result?", "On the DU admission portal at admission.eis.du.ac.bd."),
   ("Can I check by SMS?", "DU sometimes allows SMS results. The exact format is in the official notice for your unit.")],
  "https://admission.eis.du.ac.bd/", "Public University")

r("gst-admission-result", "GST Cluster Admission Result", "GST cluster (A, B, C unit) public university admission result.",
  "GST Admission Result: Official Link (gstadmission.ac.bd)",
  "Quick link to the GST cluster admission result for A, B and C unit. Enter your roll and open the official GST admission site.",
  "gst admission result, gstadmission.ac.bd, guccho result, cluster admission result",
  "Enter your roll number to open the official GST cluster admission site.",
  "Type your roll number and press View result. After the countdown the official GST site opens, where you log in with your application details.",
  [("Where is the official GST result?", "Only on gstadmission.ac.bd. Avoid unofficial sites."),
   ("What do I need to log in?", "Use the application ID and password from your application.")],
  "https://gstadmission.ac.bd/", "Cluster")

r("agri-cluster-admission-result", "Agricultural Cluster Admission Result", "Nine agricultural universities, one admission result.",
  "Agricultural Cluster Admission Result: Official Link",
  "Quick link to the agricultural cluster admission result for the nine public agricultural universities. Enter your roll and open the official site.",
  "agri cluster result, agricultural university admission result, acas result, krishi guccho result",
  "Enter your roll number to open the official agricultural cluster admission site.",
  "Type your roll number and press View result. After the countdown the official cluster site opens, where you sign in with your PIN and password.",
  [("Where is the official result?", "On the agricultural cluster admission site. Check the circular for the current address."),
   ("What do I need to sign in?", "The PIN and password you got when you applied.")],
  "https://acas.edu.bd/", "Cluster", verify=True, note="Sign in on the official site with your PIN and password.")

r("ruet-admission-result", "RUET Admission Result", "RUET first-year admission test result by roll.",
  "RUET Admission Result: Official Link (admission.ruet.ac.bd)",
  "Quick link to the RUET admission result. Enter your roll and open the official RUET admission portal.",
  "ruet admission result, rajshahi engineering admission, admission.ruet.ac.bd, ruet merit list",
  "Enter your roll number to open the official RUET admission portal.",
  "Type your roll number and press View result. After the countdown the official RUET admission portal opens.",
  [("Where is the official RUET result?", "On the RUET admission portal at admission.ruet.ac.bd."),
   ("What happens after the merit list?", "Selected candidates log in to the portal to submit their department choices. Dates are in the official notice.")],
  "https://admission.ruet.ac.bd/", "Engineering")

r("jnu-admission-result", "JnU Admission Result", "Jagannath University admission test result by roll.",
  "JnU Admission Result: Official Link (jnuadmission.com)",
  "Quick link to the Jagannath University (JnU) admission result. Enter your roll and open the official JnU admission site.",
  "jnu admission result, jagannath university admission result, jnuadmission.com, jnu merit list",
  "Enter your roll number to open the official Jagannath University admission site.",
  "Type your roll number and press View result. After the countdown the official JnU admission site opens.",
  [("Where is the official JnU result?", "On the JnU admission site at jnuadmission.com."),
   ("What do I need to see my result?", "Your admission roll number. The site may also ask for details from your application.")],
  "https://jnuadmission.com/", "Public University")
