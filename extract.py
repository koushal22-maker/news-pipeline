import requests, pathlib, json, yaml
from datetime import date

def extract():
  today = str(date.today())

  try:
    token = yaml.safe_load(open("news_pipeline/config/config.yaml"))["api_key"]
  except Exception:
    token = ""

  headers = {'Authorization': f'Bearer {token}'}
  url = f"https://gnews.io/api/v4/top-headlines?category=general&lang=en&max=50&apikey={token}"

  res = requests.get(url, headers=headers)
  data = res.json()
  pathlib.Path(f"news_pipeline/data/bronze/news/news_data_{today}.json").write_text(json.dumps(data, indent=2))
  return data
print(extract())