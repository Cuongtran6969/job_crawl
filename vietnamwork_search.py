import http.client
import json
import csv

output_file = 'vietnamwork_job_search_2.csv'
fieldnames = [
    'id',
    'title',
    'company_name',
    'salary',
    'experience',
    'cities',
    'job_description',
    'job_requirement',
    'job_benefit',
    'type',
    'address',
    'url',
    'logo'
]

conn = http.client.HTTPSConnection("ms.vietnamworks.com")
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Content-Type": "application/json"
}
total_jobs = 0

with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for page in range(789, 1027):  # thử 50 trang trước
        try:
            print(f"🔍 Đang xử lý trang {page}")

            # Phân trang qua JSON payload
            payload = json.dumps({
                "page": page
            })

            conn.request("POST", "/job-search/v1.0/search", payload, headers)
            res = conn.getresponse()
            data = res.read()
            raw_text = data.decode("utf-8")
            json_data = json.loads(raw_text)
            jobs = json_data.get('data', [])

            if not jobs:
                print(f"⚠️ Trang {page} không có dữ liệu, dừng lại.")
                break

            for job in jobs:
                writer.writerow({
                    'id': job.get('jobId'),
                    'title': job.get('jobTitle'),
                    'company_name': job.get('companyName'),
                    'salary': job.get('prettySalary'),
                    'experience': job.get('jobLevelVI'),
                    'cities': ', '.join([
                        loc.get('cityNameVI') for loc in job.get('workingLocations', []) if loc.get('cityNameVI')
                    ]),
                    'job_description': job.get('jobDescription'),
                    'job_requirement': job.get('jobRequirement'),
                    'job_benefit': ', '.join([
                        b.get('benefitNameVI') for b in job.get('benefits', []) if b.get('benefitNameVI')
                    ]),
                    'type': 'Toàn thời gian',
                    'address': job.get('address'),
                    'url': job.get('jobUrl'),
                    'logo': job.get('companyLogo')
                })
                print(f"✅ Đã lưu job ID {job.get('jobId')} - {job.get('jobTitle')}")
                total_jobs += 1

        except Exception as e:
            print(f"❌ Lỗi trang {page}: {e}")
            continue

print("✅ Đã hoàn tất lưu dữ liệu vào jobs_data.csv")
print(f"✅ Tổng số công việc đã lưu: {total_jobs}")
