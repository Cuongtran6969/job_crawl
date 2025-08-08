import http.client
import json
import csv
import time

conn = http.client.HTTPSConnection("www.topcv.vn")
payload = ''
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
  'Content-Type': 'application/json',
  'x-xsrf-token': 'eyJpdiI6Ik5GOXBHRXBWQUJnZExrNVp3K29QWkE9PSIsInZhbHVlIjoiT2xyQjVMTFVoazdmYmZNSXk1VUFwT1VrVVhkb3Z0cGdLem9mTnpERVpQbGpRSU5wNzVnZG03QlJmUS9HZVZqdDhFMGpoRU1aV2l5Z0xxcEhGUlVFOTlHNTViclVjSTM1UnlKVWI1K0ZCVVFUMzJUbEN2blIydkZLVU5qbnJqdVkiLCJtYWMiOiJmMDJkZTZjZmRkM2QxMTA0NmUxYzNjNjA2OTE3ZWI0NjE0ZTUzZjYyMGJhZWUxYTMzYzBlMDk4OTkyOTFhMmJhIiwidGFnIjoiIn0=',
  'X-Requested-With': 'XMLHttpRequest',
  'Cookie': '_fbp=fb.1.1738924304835.828222331553452655; remember_web_59ba36addc2b2f9401580f014c7f58ea4e30989d=eyJpdiI6InpWQzBJOVpEcWUwTjFrakduMHlvQ0E9PSIsInZhbHVlIjoiTTBOaHFMQis2N1psT2R5UWlKQzVCSTR0K1NMbWtWZE5Lb0dNWlFFN1o2VUJ3UmZTcjhLd1paWDNyLzBVYy80Wng5dHliVXB6TjhBQVM1OUZBNUhIMXJGTGpaUDVoME9WK3FZMFZCaWY4TzZUQWVZNlVSb01nSWtxZWNDWkNKTDJQSUYySnF5R1oyN2IyQmVhSm0vWW5LQXNkbE1BekhjRXVWYWk1bWlzM1hCVlNBMWJZeFZncDEyWitGYVNrOHh3MDFic0xUSHNCSHlDVjcraWRRNDRDUnNJbkZ6bnQvd1Q1Vnk5NVBJa1ZVTT0iLCJtYWMiOiJmODljZjlhMmI0Nzk5MzkxMDc3NTAyMjhkYjgxMDE1NDIzMjdlMTc1OGUzODViZGZlZDYzNTU5YzVkOTk3MDBiIiwidGFnIjoiIn0%3D; user.popup-option.choose-template-page=hide; _fbc=fb.1.1747126322697.IwY2xjawKP56lleHRuA2FlbQIxMABicmlkETFNdTQyTDdQc1pQdmF6NVZCAR5zGS33E8K9YvBTTrpJZ9MtLppb6tGU0csNJhEve_d2TtLkApluX2C-e-B9lA_aem_N25tlwkh19PyXt8tELsZwA; _tt_enable_cookie=1; _ttp=01JV4DG1SHS92YPSX8B7G94F06_.tt.1; _taid=ko1bvLIWDH.1750655745435; _gid=GA1.2.874825466.1750655746; _clck=fka01s%7C2%7Cfx1%7C0%7C1864; popup-ebook-cv=1; _tafp=a4a08aaff253470b6a4bc7bc5120cc7e; cf_clearance=fjmLMK1Wkt9yNUEir0_e1fcgFFC4pGioHeLfXtfdKv0-1750803462-1.2.1.1-Fsxvdnfk2ajWzlS9yjBIEn_fBJanonKdqEVFFF8FWyDnuUH9cU5mn9PvpHeFyswYK8bWx26c9I4JCEvRdXnpdiRYfATpvYaidM9Ep9lq0.gge_rck7cQcN6vMtrvDWOGSNrGsvaCPiLqfCmjiJjM5TrKtFy5AyK_a8ct84DpYGAlH9tZ1JHXHhrRBKWuO5N7jAyLQ0MOSZvA0I2VZHyikddA4yVDFXYgWIEZI2FYLH4X42c2CwtUVk2s8Bsa.2U5L6BcG1b9p.BD9Rp.qPEJyAw19UFReES0HbUfpS5yge.pBB1sYg4Kb0JEygyfb.gZIHWX3AgZ59pTgEFvfUaBibdexZUZBOZlGiBhIBooXfo; _gat_UA-55579411-1=1; _gcl_au=1.1.1011784927.1746710416.1420951681.1750803391.1750803391; _ga=GA1.2.683187868.1738924304; ttcsid=1750803382990::CF1gW19MUk1Y6xbqgzwT.16.1750803400853; ttcsid_D0FPAFRC77UA600KP0E0=1750803382989::X8Cq7O2RQma6aSLsAD_6.16.1750803401287; _clsk=rhuh68%7C1750803401979%7C3%7C1%7Cz.clarity.ms%2Fcollect; XSRF-TOKEN=eyJpdiI6Ik5GOXBHRXBWQUJnZExrNVp3K29QWkE9PSIsInZhbHVlIjoiT2xyQjVMTFVoazdmYmZNSXk1VUFwT1VrVVhkb3Z0cGdLem9mTnpERVpQbGpRSU5wNzVnZG03QlJmUS9HZVZqdDhFMGpoRU1aV2l5Z0xxcEhGUlVFOTlHNTViclVjSTM1UnlKVWI1K0ZCVVFUMzJUbEN2blIydkZLVU5qbnJqdVkiLCJtYWMiOiJmMDJkZTZjZmRkM2QxMTA0NmUxYzNjNjA2OTE3ZWI0NjE0ZTUzZjYyMGJhZWUxYTMzYzBlMDk4OTkyOTFhMmJhIiwidGFnIjoiIn0%3D; topcv_session=eyJpdiI6IlovVWFqVFlUUkhTb0VsdzQ5M2xPUHc9PSIsInZhbHVlIjoiNnc2R0NocXhiditQMGZqL3loVFNIc1hGbnJCOWJLZ25wY3pIM1lualJza0JkUUFESkVMSFYxaFNDMzRjQXNuN2dYVVVQMDA4d0p3dmNGL3VvZXJtQ1IwSEtJWGJrUWM2T1RReUplRlBobDAyaHR0MU1nUERHSmVpVzd2SUE3eXgiLCJtYWMiOiJkMGRmNmI0ZjA0MGZmN2JlMjIxNDBlZjM2MTc3YjlmYTVhYzAwZDc3MjM0YmYyNGM2OWEwN2ZlYjc1NDgwNzk5IiwidGFnIjoiIn0%3D; _ga_F385SHE0Y3=GS2.1.s1750803381$o31$g1$t1750803403$j38$l0$h0; XSRF-TOKEN=eyJpdiI6IktVck5NT1V6Q0Q1NlJ1OVVxMXFRK0E9PSIsInZhbHVlIjoiMXNNSDRMNnlJa1lnM1EyeXB2S09rQ2pVMHpXc3ZaMWM0TDRHN0VkQ005b0IyQ2ZoM2lqQzdBQXE4NHpxL0tmeWM0NVl6dFBGSFdsQ283eEpGU0ltSVNlRzh1SlBMS1ZENmxjbU9EUVpFMktNakFxMUNhR3IxbTBPSzNxQ09uMmIiLCJtYWMiOiJjYTk5MjE5MmQyNmQxY2JlZTA2YjFkMDQ2ZTY3YzZkNTk3ZDU4NzUwZTcxNzk4ZTlkZjI2OWNiZGFkMDI4NzE0IiwidGFnIjoiIn0%3D; topcv_session=eyJpdiI6IlhmUGlDYy9TY1A0WjJFWXJWclBqa1E9PSIsInZhbHVlIjoiTW9BdFFNaWNQNEkxRFNnZ05tSkdJYW5XNUpBTmZkZnUwUHI4U0hXdVY2dGJtQjhHQnkrQUJucytvWWJ4VzJXUlNvUnRqV3FwNjNJajB3R1cxRmhPdUREcnk3dDdZS05LS3Qwall3QTRMMXhHMTRlNmJmODE2SklSMFI2b0lPcmgiLCJtYWMiOiI4ZmM2YmMzMGE3NDNmZDFmZjU5ZWY0MGVjMGI0OTlmYzY2NjAxODRhYzI0NTA5Yzk2ZTNlNGFlZWIzZDFiMzc1IiwidGFnIjoiIn0%3D'
}
# Payload mẫu, thay thế nếu có yêu cầu khác
payload = json.dumps({})

# Tên file CSV
output_file = 'topcv_job.csv'

# Các trường cần lấy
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
total_jobs = 0
# Ghi tiêu đề CSV
with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for page in range(1, 206):
        try:
            print(f"🔍 Đang xử lý trang {page}")
            url = f"/api-featured-jobs?title=software&page={page}"
            conn.request("POST", url, payload, headers)
            res = conn.getresponse()
            data = res.read()
            raw_text = data.decode("utf-8")

            # Nếu chứa "reRanking", loại bỏ thủ công để parse JSON
            if '"reRanking":' in raw_text:
                raw_text = raw_text.split('"reRanking":')[0].rstrip()
                if raw_text.endswith(','):
                    raw_text = raw_text[:-1]
                raw_text += '}'

            json_data = json.loads(raw_text)
            jobs = json_data.get('jobs', [])

            for job in jobs:
                writer.writerow({
                    'id': job.get('id'),
                    'title': job.get('title'),
                    'company_name': job.get('company', {}).get('name'),
                    'salary': job.get('salary'),
                    'experience': job.get('experience'),
                    'cities': job.get('cities'),
                    'job_description': job.get('job_description'),
                    'job_requirement': job.get('job_requirement'),
                    'job_benefit': job.get('job_benefit'),
                    'type': job.get('type'),
                    'address': job.get('address'),
                    'url': job.get('url'),
                    'logo': job.get('company', {}).get('logo_url')
                })
                total_jobs += 1 
                print(f"✅ Đã lưu job ID {job.get('id')} - {job.get('title')}")

        except Exception as e:
            print(f"❌ Lỗi tại trang {page}: {e}")
            continue

print("✅ Đã hoàn tất lưu dữ liệu vào jobs_data.csv")
print(f"✅ Đã hoàn tất lưu dữ liệu với tổng số: {total_jobs} công việc.")

#2 tr jobs
#800.000 user

