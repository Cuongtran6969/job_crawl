import http.client
import json
import csv
import time

total_jobs = 0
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
import http.client
output_file = 'vietnamwork_job.csv'
conn = http.client.HTTPSConnection("ms.vietnamworks.com")
payload = ''
headers = {
     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


# Ghi tiêu đề CSV
with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    try:
            conn.request("GET", "/premium-jobs/v1.0/featured-jobs", payload, headers)
            res = conn.getresponse()
            data = res.read()
            raw_text = data.decode("utf-8")
            json_data = json.loads(raw_text)
            jobs = json_data.get('data', [])

            for job in jobs:
                writer.writerow({
                    'id': job.get('id'),
                    'title': job.get('attributes', {}).get('jobTitle'),
                    'company_name': job.get('attributes', {}).get('companyName'),
                    'salary': job.get('attributes', {}).get('prettySalary'),
                    'experience': job.get('attributes', {}).get('Experienced'),
                    'cities': job.get('attributes', {}).get('cityNames'),
                    'job_description': job.get('attributes', {}).get('jobDescription'),
                    'job_requirement': job.get('attributes', {}).get('jobRequirement'),
                    'job_benefit': '',
                    'type': 'Toàn thời gian',
                    'address': job.get('attributes', {}).get('address'),
                    'url':  job.get('attributes', {}).get('url'),
                    'logo': job.get('attributes', {}).get('companyLogo'),
                })
                print(f"✅ Đã lưu job ID {job.get('id')} - {job.get('title')}")
                total_jobs += 1 

    except Exception as e:
        print(f"❌ Lỗi : {e}")

print("✅ Đã hoàn tất lưu dữ liệu vào jobs_data.csv")
print(f"✅ Đã hoàn tất lưu dữ liệu với tổng số: {total_jobs} công việc.")
