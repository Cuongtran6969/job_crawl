import requests
import pandas as pd
from io import StringIO

url = "http://192.168.0.106:9870/webhdfs/v1/user/cuongtran/datawarehouse/raw/jobs_data.csv?op=OPEN"

# Gửi request tới WebHDFS
res = requests.get(url, allow_redirects=True)

# Đọc CSV vào Pandas
df = pd.read_csv(StringIO(res.text))

print(df.head())
