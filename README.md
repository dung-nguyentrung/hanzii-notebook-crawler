# 🐍 Hanzii Notebook Crawler

A Python-based crawler that automatically extracts vocabulary, example sentences, and pronunciation audio from [Hanzii Notebook](https://hanzii.net/).

## 🚀 Features

- Crawl and save vocabulary entries with pinyin and meaning
- Download audio pronunciation files
- Export data to JSON, CSV, or local database
- Customizable crawling range (page, lesson, or HSK level)

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** Selenium, BeautifulSoup4, Requests
- **Output:** JSON / CSV / Audio files

## ⚙️ Setup

```bash
git clone https://github.com/dung-nguyentrung/hanzii-notebook-crawler.git
cd hanzii-notebook-crawler
python -m venv venv
pip install -r requirements.txt
# Set level for type note in hanzii_crawler.py 8 -> 13
python hanzii_crawler.py
```
