import json
import time
import requests
from bs4 import BeautifulSoup

# ---- Cấu hình ----
links = [
    f"https://hanzii.net/notebook/detail/hsk-7?page={i}&hl=vi"
    for i in range(1, 22)
]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

output = []  # danh sách kết quả

# ---- Crawl từng link ----
for url in links:
    print(f"Đang crawl: {url}")
    try:
        res = requests.get(url, headers=headers, timeout=10)
        if res.status_code != 200:
            print(f"❌ Lỗi {res.status_code} khi tải {url}")
            continue

        soup = BeautifulSoup(res.text, "html.parser")

        # lấy chữ Hán
        char = soup.select_one("span.matched")
        # lấy nghĩa (nằm trong thuộc tính title)
        mean = soup.select_one("div.mean span[title]")

        if char and mean:
            word_data = {
                "level": 1,
                "character": char.get_text(strip=True),
                "meaning": mean.get("title")
            }
            output.append(word_data)
            print(f"✅ Lấy được: {word_data['character']} - {word_data['meaning']}")
        else:
            print(f"⚠️ Không tìm thấy dữ liệu ở {url}")

        # delay nhẹ để tránh bị chặn
        time.sleep(1)

    except Exception as e:
        print(f"⚠️ Lỗi khi crawl {url}: {e}")

# ---- Ghi ra file JSON ----
output_file = "hsk1_word.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=4)

print(f"\n🎉 Đã lưu {len(output)} mục vào '{output_file}'")
