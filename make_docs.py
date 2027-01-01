from pathlib import Path
from fpdf import FPDF

DOCS = {
    "student/student_handbook.pdf": [
        "Students need at least 75 percent attendance to write the semester exam.",
        "Students with medical proof may be considered with 65 percent attendance.",
        "The library is open from 8 AM to 8 PM on working days.",
        "A student can borrow up to 3 books for 14 days.",
        "The fine for a late library book is 2 rupees per day.",
        "Students must wear their ID card inside the campus.",
        "Mobile phones must be switched off during classes and exams.",
        "The anti-ragging helpline desk is in Room 12 of the main block.",
    ],
    "student/hostel_rules.pdf": [
        "Hostel students must return by 9 PM on all days.",
        "Breakfast is served in the hostel mess from 7 AM to 9 AM.",
        "Dinner is served from 7:30 PM to 9 PM.",
        "Weekend leave requests must be submitted by Thursday evening.",
        "Visitors are allowed only on Sundays between 10 AM and 5 PM.",
        "Electric heaters and cooking appliances are not allowed in rooms.",
        "Hostel Wi-Fi is switched off from midnight to 5 AM.",
        "The hostel fee is paid once every semester.",
    ],
    "faculty/faculty_guide.pdf": [
        "Internal marks must be submitted within 7 days after each test.",
        "Faculty get 12 days of casual leave in a year.",
        "Question papers must be sent to the exam cell 10 days before the exam.",
        "Faculty must record student attendance on the same day as the class.",
        "Each faculty member mentors 20 students.",
        "Mentor meetings are held on the first Friday of every month.",
        "Casual leave must be requested 2 days in advance.",
        "Lesson plans are due before the semester begins.",
    ],
    "faculty/research_policy.pdf": [
        "Faculty can claim up to 15,000 rupees a year for conference travel.",
        "Research proposals are reviewed every March and September.",
        "Each published journal paper earns a reward of 5,000 rupees.",
        "Conference leave is limited to 6 days in a year.",
        "All research data must be stored for at least 5 years.",
        "Plagiarism in a submitted paper must be below 10 percent.",
        "Lab use after 6 PM needs the head of department's permission.",
        "Patent filing costs are paid by the college.",
    ],
    "admin/admin_budget.pdf": [
        "The lab equipment budget for this year is 5 lakh rupees.",
        "Purchases above 50,000 rupees need the principal's approval.",
        "The annual software licence renewal is due in June.",
        "The library book budget for this year is 2 lakh rupees.",
        "The sports budget for this year is 1.5 lakh rupees.",
        "Every purchase needs at least 3 vendor quotations.",
        "Unused department funds return to the central account in March.",
        "The yearly financial audit takes place in April.",
    ],
    "admin/it_operations.pdf": [
        "Server backups run every night at 2 AM.",
        "Backup copies are kept for 30 days.",
        "Staff email passwords must be changed every 90 days.",
        "New staff accounts are created within 2 working days.",
        "Accounts of staff who leave are disabled on their last day.",
        "Campus computers are replaced every 5 years.",
        "Software can be installed only by the IT team.",
        "Network problems are reported to the IT desk in Room 204.",
    ],
}

for name, lines in DOCS.items():
    path = Path("data") / name
    path.parent.mkdir(parents=True, exist_ok=True)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    for line in lines:
        pdf.multi_cell(0, 8, line, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(path))
    print("Created", path)