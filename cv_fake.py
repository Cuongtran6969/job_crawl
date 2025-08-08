import csv
import random
from faker import Faker

fake = Faker("vi_VN")

# Gán kỹ năng theo title
def get_skills_by_title(title):
    title = title.lower()
    if "backend" in title:
        return [
            "Java", "Spring Boot", "Node.js", "Python", "SQL", "REST API", "GraphQL", "C#",
            "Docker", "Kafka", "MongoDB", "PostgreSQL", "Redis", "FastAPI", "Go",
            "Microservices", "RabbitMQ", "Express.js", "TypeScript", "Unit Testing"
        ]
    elif "frontend" in title:
        return [
            "JavaScript", "TypeScript", "React.js", "Vue.js", "Next.js", "HTML", "CSS",
            "Tailwind CSS", "Figma", "Svelte", "Angular", "Webpack", "Vite", "SASS",
            "Accessibility", "Redux", "GraphQL", "Jest", "Responsive Design", "UI/UX Principles"
        ]
    elif "fullstack" in title:
        return [
            "Java", "JavaScript", "TypeScript", "React.js", "Node.js", "SQL", "Docker",
            "GraphQL", "Next.js", "MongoDB", "PostgreSQL", "REST API", "Python", "AWS",
            "Microservices", "Redux", "FastAPI", "CI/CD", "Git", "Unit Testing"
        ]
    elif "data" in title:
        return [
            "Python", "SQL", "Power BI", "Apache Spark", "Pandas", "TensorFlow", "PyTorch",
            "Databricks", "R", "Hadoop", "Tableau", "NumPy", "Scikit-learn", "Jupyter",
            "BigQuery", "Data Visualization", "ETL Processes", "Machine Learning", "Deep Learning",
            "Statistics"
        ]
    elif "qa" in title or "test" in title:
        return [
            "Selenium", "Cypress", "Playwright", "Manual Testing", "Postman", "TestRail",
            "JIRA", "Appium", "JUnit", "TestNG", "LoadRunner", "API Testing", "Automation Testing",
            "Bug Tracking", "Test Case Design", "Performance Testing", "Regression Testing",
            "Git", "Agile Methodology", "BDD"
        ]
    elif "devops" in title:
        return [
            "Docker", "Kubernetes", "Linux", "CI/CD", "AWS", "Terraform", "Ansible", "GitOps",
            "Azure", "GCP", "Jenkins", "GitLab CI", "Prometheus", "Grafana", "Bash",
            "Infrastructure as Code", "CloudFormation", "Helm", "Network Security", "Monitoring"
        ]
    elif "marketing" in title:
        return [
            "SEO", "Google Ads", "Content Strategy", "Facebook Ads", "Google Analytics",
            "HubSpot", "SEM", "Social Media Marketing", "Email Marketing", "Content Creation",
            "A/B Testing", "CRM", "Canva", "Brand Management", "Market Research",
            "PPC Advertising", "Analytics Dashboards", "Copywriting", "Influencer Marketing",
            "Digital Strategy"
        ]
    elif "designer" in title:
        return [
            "Figma", "Adobe XD", "Photoshop", "Illustrator", "Sketch", "UI/UX Design",
            "Canva", "InVision", "Wireframing", "Prototyping", "Adobe After Effects",
            "Typography", "Color Theory", "Motion Graphics", "User Research", "Interaction Design",
            "Responsive Design", "Branding", "Graphic Design", "Design Systems"
        ]
    elif "analyst" in title:
        return [
            "Excel", "Power BI", "SQL", "Tableau", "Python", "R", "Statistics",
            "Google Analytics", "Data Visualization", "PowerPoint", "SPSS", "Data Modeling",
            "Forecasting", "Business Intelligence", "ETL", "A/B Testing", "VBA",
            "Stakeholder Communication", "Data Cleaning", "Dashboard Creation"
        ]
    else:
        return [
            "Communication", "Problem Solving", "Teamwork", "Time Management", "Adaptability",
            "Critical Thinking", "Leadership", "Creativity", "Collaboration", "Emotional Intelligence",
            "Decision Making", "Conflict Resolution", "Project Management", "Attention to Detail",
            "Presentation Skills", "Negotiation", "Agile Methodology", "Analytical Thinking",
            "Customer Focus", "Work Ethic"
        ]

# Load jobs.csv và tạo job_skills_map
job_skills_map = {}  # job_id → skills
with open('jobs_data.csv', mode='r', encoding='utf-8') as job_file:
    reader = csv.DictReader(job_file)
    for row in reader:
        job_id = int(row['id'])
        title = row['title']
        job_skills_map[job_id] = get_skills_by_title(title)

job_ids = list(job_skills_map.keys())

# Danh sách trường đại học
universities = ['ĐH Bách Khoa', 'ĐH Quốc Gia', 'ĐH Kinh tế Quốc dân', 'ĐH FPT', 'ĐH Công nghệ Thông tin']

# Ghi file cv_data.csv và ratings.csv cùng lúc
with open('cv_data.csv', mode='w', newline='', encoding='utf-8') as cv_file, \
     open('ratings.csv', mode='w', newline='', encoding='utf-8') as rating_file:

    cv_writer = csv.writer(cv_file)
    rating_writer = csv.writer(rating_file)

    cv_writer.writerow(['user_id', 'email', 'full_name', 'birth_year', 'years_experience', 'university', 'skills', 'cv_url'])
    rating_writer.writerow(['user_id', 'job_id', 'rating'])

    num_users = 10000
    for user_id in range(1, num_users + 1):
        name = fake.name()
        email = fake.email()
        birth_year = random.randint(1985, 2001)
        years_experience = max(0, 2025 - birth_year - 22)
        university = random.choice(universities)
        cv_url = f"https://cv.example.com/{name.replace(' ', '').lower()}.pdf"

        # Chọn số lượng job user quan tâm
        num_ratings = random.randint(0, 8)
        user_jobs = random.sample(job_ids, k=min(num_ratings, len(job_ids)))

        all_skills = set()
        for job_id in user_jobs:
            rating = round(random.uniform(0, 1.0), 2)
            rating_writer.writerow([user_id, job_id, rating])
            job_skills = job_skills_map.get(job_id, [])
            all_skills.update(random.sample(job_skills, k=min(3, len(job_skills))))  # chọn 3 kỹ năng/job

        # Nếu user không có job nào → random skill chung
        if not all_skills:
            all_skills.update(random.sample([
                "Communication", "Excel", "English", "Teamwork", "Python", "SQL", "Problem Solving"
            ], k=5))

        cv_writer.writerow([
            user_id, email, name, birth_year, years_experience,
            university, ", ".join(sorted(all_skills)), cv_url
        ])
