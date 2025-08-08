import random
import csv
from faker import Faker

fake = Faker("vi_VN")

education_levels = ["Trung cấp", "Cao đẳng", "Đại học", "Thạc sĩ", "Tiến sĩ"]

# Khởi tạo Faker để sinh dữ liệu ngẫu nhiên
fake = Faker("vi_VN")

# Danh sách job titles (copy rút gọn từ bạn, có thể thêm nhiều)
job_titles = [
    "Senior Planning Manager",
    "Chuyên Viên Kinh Doanh Quốc Tế",
    "Garment Quality Assurance Analyst",
    "Risk Management",
    "UX Copywriter (Life Insurance Project)",
    "Audit - Fresh Graduate",
    "Cloud Engineer - Attractive Salary Package",
    "Kỹ Sư Cơ",
    "Business Analyst Health & Wellness",
    "Nhân Viên Kiểm Soát Chất Lượng Game",
    "Trưởng Phòng Kinh Doanh Miền Bắc",
    "Graphic Designer - Editor",
    "Embedded Software Engineer (FBL)",
    "Thực Tập Sinh Quan Hệ Khách Hàng",
    "Digital Marketing Executive",
    "IT Help Desk Staff",
    "Mechanical Advisor",
    "Senior English Interpreter",
    "Brand Manager - Nutrition",
    "Sales Engineer",
     "Senior Back-end Developer",
    "Backend Developer (Generative AI)",
    "Key Account Manager (Tender)",
    "Rendering Team Leader (Furniture - Good At English)",
    "Senior Back-end Developer (.NET) - Mức lương Up to 60M",
    "Senior Backend Engineer (Java)",
    "Senior NodeJS Back-end Developer",
    "Construction Tendering Manager",
    ".NET Backend Technical Lead",
    ".NET Backend Engineer",
    "Senior Frontend Engineer (React/NextJS)",
    "Backend Software Engineer",
    "Frontend Technical Lead (React/NextJS)",
    "Chuyên viên lập trình Backend - Mã số: PTUD-01",
    ".NET Backend Engineer (Senior)",
    "Senior Backend Developer",
    "UX Engineer – 3D UI Design & WPF (Blender/xaml)",
    "Senior Backend Developer (AWS)",
    "Kỹ Sư Lập Trình Web Frontend",
    "3D Rendering Specialist",
    "Backend Developer & IT Support Specialist",
    "Back-end Developers",
    "(Middle or Senior) Frontend Developer (ReactJS)",
    "Junior Backend Developer",
    "Vendor Quality Specialist",
    "Market Analyst Superintendent",
    "Backend Developer (Java)",
    "Junior Frontend Developer",
    "Back-end Developer (Java)",
    "Vendor Quality Specialist (Case Goods)",
    "Senior Budget & Vendor Management Specialist (CRM)",
    "Backend Developer (AWS)",
    "Java Back-end Developer",
    "Nhân Viên Đấu Thầu - Tender",
    "Vendor Quality Specialist - Outdoor Furniture"
]

# Danh sách kỹ năng và trường học mẫu
skills = [
    # Kỹ năng chuyên môn (Technical Skills)

    # Kỹ năng nghiệp vụ/ngành nghề
    "Kế toán", "Phân tích tài chính", "Quản lý rủi ro", "Kiểm toán nội bộ", "Lập kế hoạch sản xuất",
    "QA/QC", "Bảo trì thiết bị", "Quản lý dự án", "Tư vấn khách hàng", "Hỗ trợ kỹ thuật",
    "Phân tích nghiệp vụ (BA)", "Viết tài liệu kỹ thuật", "Thiết kế UI/UX",
    "Phân tích dữ liệu", "Khai phá dữ liệu", "Thống kê", "Machine Learning",
    "SEO", "Google Ads", "Facebook Ads", "Marketing Automation", "Content Strategy",

    # Kỹ năng mềm (Soft Skills)
    "Kỹ năng giao tiếp", "Làm việc nhóm", "Tư duy phản biện", "Giải quyết vấn đề",
    "Quản lý thời gian", "Tư duy sáng tạo", "Lãnh đạo", "Ra quyết định",
    "Làm việc độc lập", "Thuyết trình", "Quản lý áp lực", "Chăm sóc khách hàng",

    # Ngôn ngữ
    "Tiếng Anh", "Tiếng Nhật", "Tiếng Hàn", "Tiếng Trung", "TOEIC 800+", "IELTS 7.0+"
]

schools = ['ĐH Bách Khoa', 'ĐH Quốc Gia', 'ĐH Kinh tế Quốc dân', 'ĐH Ngoại Thương', 'ĐH FPT', 'ĐH Công Nghệ']

# Tạo file CSV
with open('user_applications.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Header
    writer.writerow(['email', 'full_name', 'birth_year', 'job_title', 'cv_url', 'years_experience', 'university', 'skills'])

    # Tạo 100 người dùng ứng tuyển
    for _ in range(10000):
        name = fake.name()
        email = fake.email()
        birth_year = random.randint(1985, 2003)
        job_title = random.choice(job_titles)
        cv_url = f"https://cv.example.com/{name.replace(' ', '').lower()}.pdf"
        years_experience = max(0, 2025 - birth_year - 22)
        university = random.choice(schools)
        skill_list = random.sample(skills, k=random.randint(2, 5))
        writer.writerow([email, name, birth_year, job_title, cv_url, years_experience, university, ', '.join(skill_list)])
