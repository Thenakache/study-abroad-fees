import json, sys
C = "2026-12-25"   # date the new rows were read
O = "2026-12-24"   # date the first China rows were read
rows = []
def add(**k):
    k.setdefault("tuitionMax", None); k.setdefault("applicationFee", None)
    k.setdefault("notes", ""); k.setdefault("checked", C); k.setdefault("years", None)
    k.setdefault("period", "year"); k.setdefault("level", "Bachelor's")
    rows.append(k)

# ---------- China ----------
CN = dict(country="China", currency="CNY")
NAT = "National (Ministry of Education)"
add(**CN, name="Fudan University", type="Public", govCategory=NAT, state="Shanghai", city="Shanghai",
    program="MBBS (English-taught)", field="Medicine", years=6, intake="2026", tuition=75000, applicationFee=800,
    notes="University says the exact tuition is announced on enrolment.",
    source="https://iso.fudan.edu.cn/_upload/article/files/5f/66/4aee2d0c4b389ec2d922de9dc6d3/f3254ec3-a06d-43bb-8c5c-8b05daf9124b.pdf",
    sourceName="Fudan 2026 MBBS admission notice (PDF)", checked=O, status="confirmed")
add(**CN, name="Shanghai Jiao Tong University School of Medicine", type="Public", govCategory=NAT, state="Shanghai", city="Shanghai",
    program="Clinical Medicine / MBBS (English-taught)", field="Medicine", years=6, intake="2026", tuition=75000, applicationFee=800,
    notes="Hostel RMB 40 per bed per day in a double room; on-campus rooms are limited.",
    source="https://www.shsmu.edu.cn/iso/info/1143/1506.htm", sourceName="SJTU School of Medicine 2026 MBBS admission page", checked=O, status="confirmed")
add(**CN, name="Tongji University", type="Public", govCategory=NAT, state="Shanghai", city="Shanghai",
    program="MBBS (English-taught)", field="Medicine", years=6, intake="2024", tuition=45000, applicationFee=600,
    notes="Insurance about RMB 800 a year. Figures are from the 2024 plan.",
    source="https://med.tongji.edu.cn/info/1268/1209.htm", sourceName="Tongji 2024 MBBS recruitment plan", checked=O, status="check")
add(**CN, name="Capital Medical University", type="Public", govCategory="Provincial / municipal", state="Beijing", city="Beijing",
    program="Clinical Medicine (English-taught)", field="Medicine", years=6, intake="2026", tuition=50000,
    notes="Hostel 7,500 (triple) or 15,000 (double) per bed per year. Application fee not stated.",
    source="https://admissions.ccmu.edu.cn/uploads/attached/file/20260703/E703561977069793.pdf", sourceName="CCMU 2026 Clinical Medicine admission information (PDF)", checked=O, status="confirmed")
for prog, fld, fee, yrs in [("Clinical Medicine (MBBS)", "Medicine", 45000, 6),
                            ("Science and engineering", "Engineering & Science", 22000, None),
                            ("Humanities, economics and management", "Business & Humanities", 17500, None)]:
    add(**CN, name="Sichuan University", type="Public", govCategory=NAT, state="Sichuan", city="Chengdu",
        program=prog, field=fld, years=yrs, intake="Not stated", tuition=fee,
        notes="Page gives no year." + ("" if yrs else " Program length not stated."),
        source="https://global.scu.edu.cn/oso/article/index/1095", sourceName="Sichuan University undergraduate tuition page", checked=O, status="check")
add(**CN, name="Xi'an Jiaotong University", type="Public", govCategory=NAT, state="Shaanxi", city="Xi'an",
    program="MBBS (English-taught)", field="Medicine", years=6, intake="2026", tuition=40000, applicationFee=500,
    notes="Hostel 8,000 to 19,000 a year depending on campus and room.",
    source="https://sie.xjtu.edu.cn/en/YXBK.pdf", sourceName="XJTU 2026 Medical Education brochure (PDF)", checked=O, status="confirmed")
add(**CN, name="Xiamen University", type="Public", govCategory=NAT, state="Fujian", city="Xiamen",
    program="MBBS (English-taught)", field="Medicine", years=6, intake="2026", tuition=38000,
    notes="Hostel 1,600 a year at Xiang'an campus. Application fee paid online; amount not stated.",
    source="https://mbbs.xmu.edu.cn/STUDY_WITH_US/ADMISSIONS.htm", sourceName="Xiamen University MBBS Prospectus 2026", checked=O, status="confirmed")
add(**CN, name="Nanjing Medical University", type="Public", govCategory="Provincial / municipal", state="Jiangsu", city="Nanjing",
    program="MBBS (English-taught)", field="Medicine", years=6, intake="2026", tuition=34000, applicationFee=500,
    notes="The 500 is a registration fee. Non-refundable deposit of 13,000 after the interview. Hostel 6,000 to 8,000 a year. Insurance 600 a year.",
    source="https://sie.njmu.edu.cn/2026/0115/c17746a296923/page.htm", sourceName="NJMU 2026 Admission Information for MBBS", checked=O, status="confirmed")
TS = dict(source="https://international.join-tsinghua.edu.cn/Admission1/Fees.htm", sourceName="Tsinghua international undergraduate fees page", status="check", intake="Not stated", applicationFee=800)
add(**CN, **TS, name="Tsinghua University", type="Public", govCategory=NAT, state="Beijing", city="Beijing",
    program="Engineering, computer science, sciences (Chinese-English taught)", field="Engineering & Science", tuition=30000,
    notes="Page gives no year. English-taught Zijing College programs are 100,000 a year.")
add(**CN, **TS, name="Tsinghua University", type="Public", govCategory=NAT, state="Beijing", city="Beijing",
    program="Economics, finance and management; law", field="Business & Humanities", tuition=26000, notes="Page gives no year.")
add(**CN, **TS, name="Tsinghua University", type="Public", govCategory=NAT, state="Beijing", city="Beijing",
    program="Clinical Medicine (8 years in three stages)", field="Medicine", years=8, tuition=40000, tuitionMax=70000,
    notes="40,000 a year in the 3-year foundation stage, 60,000 in the 2-year research stage, 70,000 in the 3-year clinical stage. Page gives no year.")
add(**CN, name="Peking University", type="Public", govCategory=NAT, state="Beijing", city="Beijing",
    program="Master of Finance (School of Economics)", field="Business & Humanities", level="Master's", years=2, period="course",
    intake="2026", tuition=99000, notes="Fee is for the whole 2-year program.",
    source="https://isd.pku.edu.cn/userfiles/editor/202511100936379905.pdf", sourceName="PKU Tuition Fees of Graduate Programs for International Students 2026 (PDF)", status="confirmed")
add(**CN, name="Xi'an Jiaotong-Liverpool University", type="Private", govCategory="", privCategory="Sino-foreign joint university",
    state="Jiangsu", city="Suzhou", program="Undergraduate programs (English-taught)", field="All fields", intake="Not stated", tuition=99000,
    notes="Page gives no year; its scholarship deadlines run into 2027.",
    source="https://www.xjtlu.edu.cn/en/admissions/global/fees-and-scholarship", sourceName="XJTLU global fees and scholarships page", status="check")
add(**CN, name="University of Nottingham Ningbo China", type="Private", govCategory="", privCategory="Sino-foreign joint university",
    state="Zhejiang", city="Ningbo", program="Undergraduate programs (English-taught)", field="All fields", intake="Not stated", tuition=120000,
    notes="Page gives no year.",
    source="https://www.nottingham.edu.cn/en/study-with-us/undergraduate/tuition-fees-and-finance.aspx", sourceName="UNNC undergraduate tuition fees page", status="check")

# ---------- Japan ----------
JP = dict(country="Japan", currency="JPY")
add(**JP, name="University of Tokyo", type="Public", govCategory="National university", state="Tokyo", city="Tokyo",
    program="Undergraduate (all faculties)", field="All fields", intake="2025 onward", tuition=642960, applicationFee=282000,
    notes="The 282,000 is the one-time admission fee. Students who enrolled in or before 2024 pay 535,800.",
    source="https://www.u-tokyo.ac.jp/en/prospective-students/tuition_fees.html", sourceName="UTokyo tuition fees page", status="confirmed")
add(**JP, name="University of Tokyo", type="Public", govCategory="National university", state="Tokyo", city="Tokyo",
    program="Master's / professional degree", field="All fields", level="Master's", intake="Not stated", tuition=535800, applicationFee=282000,
    notes="The 282,000 is the one-time admission fee.",
    source="https://www.u-tokyo.ac.jp/en/prospective-students/tuition_fees.html", sourceName="UTokyo tuition fees page", status="check")
add(**JP, name="Kyoto University", type="Public", govCategory="National university", state="Kyoto", city="Kyoto",
    program="Undergraduate and graduate (all faculties)", field="All fields", intake="Not stated", tuition=535800, applicationFee=17000,
    notes="Admission fee 282,000 once. Graduate application fee 30,000. Law School 804,000 a year. Page gives no year.",
    source="https://www.kyoto-u.ac.jp/en/education-campus/faq/2-2", sourceName="Kyoto University fees FAQ", status="check")
add(**JP, name="Osaka Metropolitan University", type="Public", govCategory="Public (prefectural / city)", state="Osaka", city="Osaka",
    program="Undergraduate (all schools)", field="All fields", intake="2026", tuition=535800, applicationFee=30000,
    notes="Enrolment and registration fee 382,000 once for students from outside Osaka Prefecture. Veterinary Science adds 92,500.",
    source="https://www.omu.ac.jp/en/admissions/tuitionfees/", sourceName="OMU tuition fees page", status="confirmed")
add(**JP, name="Ritsumeikan Asia Pacific University (APU)", type="Private", govCategory="", privCategory="Private university",
    state="Oita", city="Beppu", program="Undergraduate (first year)", field="All fields", intake="Not stated", tuition=1300000, tuitionMax=1500000,
    notes="Admission fee 200,000 once. 1,300,000 in year 1, then 1,500,000 a year in years 2 to 4. Document doesn't clearly name the intake year.",
    source="https://en.apu.ac.jp/home/life/content9/Tuition_Fees_Enrolled_SinceAY2020-2026_E.pdf", sourceName="APU tuition fees, enrolled AY2020 to 2026 (PDF)", status="check")

# ---------- Vietnam ----------
VN = dict(country="Vietnam", currency="VND")
add(**VN, name="Ton Duc Thang University", type="Public", govCategory="Public university", state="Ho Chi Minh City", city="Ho Chi Minh City",
    program="English-taught undergraduate programs (average)", field="All fields", intake="2026", tuition=80000000,
    notes="University calls this an estimated average; some subjects cost more.",
    source="https://admission.tdtu.edu.vn/en/undergraduate/Fee-costs", sourceName="TDTU undergraduate fee costs page", status="confirmed")
add(country="Vietnam", currency="USD", name="Vietnam National University, Hanoi (International School)", type="Public", govCategory="National university",
    state="Hanoi", city="Hanoi", program="International Business (VNU degree)", field="Business & Humanities", period="course", years=4,
    intake="2025", tuition=8433, notes="Fee is for the whole course of 3.5 to 4 years.",
    source="https://en.vnu.edu.vn/-post36530.html", sourceName="VNU-IS international admission notice 2025", status="check")
add(**VN, name="RMIT University Vietnam", type="Private", govCategory="", privCategory="Foreign branch campus",
    state="Ho Chi Minh City", city="Ho Chi Minh City", program="Most bachelor's programs (indicative yearly fee)", field="All fields",
    intake="2027 (estimate)", tuition=394656000, notes="Indicative yearly fee for an average load of 8 courses. Whole bachelor's program about 1,183,968,000.",
    source="https://www.rmit.edu.vn/study-at-rmit/tuition-fees", sourceName="RMIT Vietnam tuition fees page", status="confirmed")
add(**VN, name="RMIT University Vietnam", type="Private", govCategory="", privCategory="Foreign branch campus",
    state="Ho Chi Minh City", city="Ho Chi Minh City", program="MBA (16 courses)", field="Business & Humanities", level="Master's", period="course",
    intake="2027 (estimate)", tuition=940608000, notes="Whole program. 705,456,000 for the 12-course route with a recent business degree.",
    source="https://www.rmit.edu.vn/study-at-rmit/tuition-fees", sourceName="RMIT Vietnam tuition fees page", status="confirmed")
VU = dict(source="https://admissions.vinuni.edu.vn/tuition-fee/undergraduate/", sourceName="VinUni undergraduate tuition page", status="confirmed", intake="2026-27")
for prog, fld, fee, yrs in [("Doctor of Medicine", "Medicine", 815850000, 6), ("Business, computer science, engineering and other bachelor's", "All fields", 815850000, 4), ("Bachelor of Nursing", "Medicine", 349650000, 4)]:
    add(**VN, **VU, name="VinUniversity", type="Private", govCategory="", privCategory="Private university", state="Hanoi", city="Hanoi",
        program=prog, field=fld, years=yrs, tuition=fee, notes="Listed fee before the 35% subsidy from the founder.")

# ---------- Finland ----------
FI = dict(country="Finland", currency="EUR")
HEL = dict(source="https://www.helsinki.fi/en/admissions-and-education/apply-bachelors-and-masters-programmes/tuition-fees-and-scholarship-programme", sourceName="University of Helsinki tuition fees page", status="check", intake="Not stated (2027 round)")
add(**FI, **HEL, name="University of Helsinki", type="Public", govCategory="Public university", state="Uusimaa", city="Helsinki",
    program="English-taught bachelor's programmes", field="All fields", years=3, tuition=13000, notes="For non-EU/EEA students.")
add(**FI, **HEL, name="University of Helsinki", type="Public", govCategory="Public university", state="Uusimaa", city="Helsinki",
    program="English-taught master's programmes", field="All fields", level="Master's", years=2, tuition=13000, tuitionMax=18000,
    notes="13,000, 15,000 or 18,000 depending on the programme. For non-EU/EEA students.")
AA = dict(source="https://www.aalto.fi/en/admission-services/scholarships-and-tuition-fees", sourceName="Aalto scholarships and tuition fees page", status="confirmed", intake="Aug 2025 onward")
for prog, fld, lvl, fee in [("Bachelor's: business or technology", "Engineering & Science", "Bachelor's", 12000),
                            ("Master's: technology", "Engineering & Science", "Master's", 17000),
                            ("Master's: business", "Business & Humanities", "Master's", 15000),
                            ("Master's: art and architecture", "Arts & Design", "Master's", 20000)]:
    add(**FI, **AA, name="Aalto University", type="Public", govCategory="Public university (foundation)", state="Uusimaa", city="Espoo",
        program=prog, field=fld, level=lvl, tuition=fee, notes="For non-EU/EEA students. Bachelor's in art and architecture is 15,000.")

# ---------- Norway ----------
NO = dict(country="Norway", currency="NOK")
UIO = dict(source="https://www.uio.no/english/studies/admission/tuition/table-of-costs/index.html", sourceName="UiO table of tuition costs", status="confirmed", intake="2026/27")
add(**NO, **UIO, name="University of Oslo", type="Public", govCategory="State university", state="Oslo", city="Oslo",
    program="Master's: physics, maths, data science, informatics", field="Engineering & Science", level="Master's", years=2, tuition=295000,
    notes="For non-EU/EEA students. The same band is 218,000 for 2027/28.")
add(**NO, **UIO, name="University of Oslo", type="Public", govCategory="State university", state="Oslo", city="Oslo",
    program="Master's: economics, psychology, philosophy", field="Business & Humanities", level="Master's", years=2, tuition=204000,
    notes="For non-EU/EEA students. The same band is 186,000 for 2027/28.")
UIB = dict(source="https://www.uib.no/en/studies/admission-and-application/tuition-fee-for-international-students", sourceName="UiB tuition fee for international students", status="confirmed", intake="2027/28")
add(**NO, **UIB, name="University of Bergen", type="Public", govCategory="State university", state="Vestland", city="Bergen",
    program="Master's: science and technology", field="Engineering & Science", level="Master's", years=2, tuition=234000, notes="For non-EU/EEA students.")
add(**NO, **UIB, name="University of Bergen", type="Public", govCategory="State university", state="Vestland", city="Bergen",
    program="Master's: humanities, law, social sciences", field="Business & Humanities", level="Master's", years=2, tuition=204000, notes="For non-EU/EEA students.")
NT = dict(source="https://www.ntnu.edu/studies/tuition-fees", sourceName="NTNU tuition fees page", status="confirmed", intake="2027/28")
for prog, fld, fee in [("Humanities, social sciences, business", "Business & Humanities", 182500),
                       ("Natural sciences, technology, health sciences", "Engineering & Science", 212850),
                       ("Medicine, dentistry, veterinary medicine", "Medicine", 547850)]:
    add(**NO, **NT, name="NTNU (Norwegian University of Science and Technology)", type="Public", govCategory="State university",
        state="Trøndelag", city="Trondheim", program=prog, field=fld, level="All levels", tuition=fee, notes="For non-EU/EEA students, per 60 credits.")

# ---------- United States ----------
US = dict(country="United States", currency="USD")
add(**US, name="University of California, Berkeley", type="Public", govCategory="State university", state="California", city="Berkeley",
    program="Undergraduate (nonresident, incl. international)", field="All fields", period="semester", intake="2026-27", tuition=28742,
    notes="Sum of tuition, student services fee, nonresident supplemental tuition, campus fees and instructional fee per semester. Health insurance 2,533 a semester is extra.",
    source="https://registrar.berkeley.edu/Registration/feesched.html", sourceName="UC Berkeley Registrar fee schedule", status="confirmed")
ASU = dict(source="https://catalog.asu.edu/tuitionandfees/fall26international", sourceName="ASU Fall 2026 international undergraduate tuition", status="check", intake="Fall 2026")
add(**US, **ASU, name="Arizona State University", type="Public", govCategory="State university", state="Arizona", city="Tempe",
    program="Undergraduate: engineering, business, nursing", field="Engineering & Science", period="semester", tuition=21305,
    notes="Full-time (12+ credits). Page implies per semester. Health insurance and international student fee extra.")
add(**US, **ASU, name="Arizona State University", type="Public", govCategory="State university", state="Arizona", city="Tempe",
    program="Undergraduate: humanities and social sciences", field="Business & Humanities", period="semester", tuition=20415,
    notes="Full-time (12+ credits). Page implies per semester. Health insurance and international student fee extra.")
add(**US, name="Massachusetts Institute of Technology (MIT)", type="Private", govCategory="", privCategory="Private non-profit",
    state="Massachusetts", city="Cambridge", program="Undergraduate and graduate", field="All fields", intake="2026-27", tuition=66720,
    notes="Plus student life fee 420 a year.", source="https://registrar.mit.edu/sites/default/files/2026-03/tuition_26-27.pdf", sourceName="MIT Registrar tuition 2026-27 (PDF)", status="confirmed")
add(**US, name="Harvard University (Harvard College)", type="Private", govCategory="", privCategory="Private non-profit",
    state="Massachusetts", city="Cambridge", program="Undergraduate", field="All fields", years=4, intake="2026-27", tuition=62226,
    notes="With health services and student services fees: 68,442. Housing 14,250 and food 8,942 extra.",
    source="https://registrar.fas.harvard.edu/tuition-and-fees", sourceName="Harvard FAS Registrar tuition and fees", status="confirmed")
add(**US, name="Stanford University", type="Private", govCategory="", privCategory="Private non-profit",
    state="California", city="Stanford", program="Undergraduate", field="All fields", years=4, intake="2026-27", tuition=67731,
    notes="Room and board 22,944 a year extra.",
    source="https://news.stanford.edu/stories/2026/02/undergraduate-tuition-rates-2026-2027", sourceName="Stanford Report: 2026-27 undergraduate tuition", status="confirmed")

# ---------- Germany ----------
DE = dict(country="Germany", currency="EUR")
TUM = dict(source="https://www.tum.de/en/studies/fees/tuition", sourceName="TUM tuition fees for non-EU students", status="confirmed", intake="WS 2024/25 onward")
add(**DE, **TUM, name="Technical University of Munich", type="Public", govCategory="State university", state="Bavaria", city="Munich",
    program="Bachelor's programs", field="Engineering & Science", period="semester", tuition=2000, tuitionMax=3000,
    notes="For non-EU students. Rises to 2,300 or 3,400 for new students from winter 2027/28. Semester fee extra.")
add(**DE, **TUM, name="Technical University of Munich", type="Public", govCategory="State university", state="Bavaria", city="Munich",
    program="Master's programs", field="Engineering & Science", level="Master's", period="semester", tuition=4000, tuitionMax=6000,
    notes="For non-EU students. Rises to 4,600 or 6,800 for new students from winter 2027/28. Semester fee extra.")
add(**DE, name="Heidelberg University", type="Public", govCategory="State university", state="Baden-Württemberg", city="Heidelberg",
    program="All degree programs", field="All fields", level="All levels", period="semester", intake="Not stated", tuition=1500,
    notes="For non-EU/EEA students. Semester contribution extra.",
    source="https://www.uni-heidelberg.de/en/study/management-of-studies/semester-fees/tuition-fees-for-international-students", sourceName="Heidelberg tuition fees for international students", status="check")
add(**DE, name="Constructor University", type="Private", govCategory="", privCategory="Private university",
    state="Bremen", city="Bremen", program="Bachelor's programs", field="All fields", period="semester", years=3, intake="2027-28", tuition=11925,
    notes="Room from 1,890 and meal plan 2,625 per semester. One-time enrolment fee 940 for non-EU students.",
    source="https://constructor.university/sites/default/files/2026-01/2026-2027%20CU%20Fact%20Sheet_Bachelor_Cost%20of%20Attendance.pdf",
    sourceName="Constructor University bachelor cost of attendance fact sheet", status="confirmed")

for r in rows:
    r.setdefault("privCategory", "")
    assert r["source"].startswith("https://"), r["name"]
    assert r["type"] in ("Public", "Private")
out = sys.argv[1]
with open(out, "w") as f:
    f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
print(len(rows), "programs,", len({r["name"] for r in rows}), "universities,", len({r["country"] for r in rows}), "countries")
