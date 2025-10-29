import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# ---- Cấu hình ----
level = 13
total_pages = 235
links = [
    f"https://hanzii.net/notebook/detail/hsk-{level}?page={i}&hl=vi"
    for i in range(1, total_pages + 1)
]

# ---- Chrome tự động ----
options = Options()
options.add_argument("--headless=new")  # bật nếu muốn ẩn trình duyệt
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 20)

output = []

# ---- Crawl từng trang ----
for url in links:
    print(f"🌐 Đang tải: {url}")
    driver.get(url)

    try:
        # Đợi các thẻ content-item xuất hiện (Angular/Next/React render xong)
        wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class, 'content-item')]")
            )
        )
        time.sleep(1.5)  # đợi thêm 1.5s cho dữ liệu hoàn toàn ổn định
    except Exception as e:
        print(f"⚠️ Không load được dữ liệu tại {url}: {e}")
        continue

    # Lấy danh sách từ vựng
    items = driver.find_elements(By.XPATH, "//div[contains(@class, 'content-item')]")
    print(f"🔍 Tìm thấy {len(items)} phần tử trên trang")

    for item in items:
        try:
            # ==== LẤY TOÀN BỘ CHỮ HÁN (bao gồm phồn thể) ====
            try:
                simple_elem = item.find_element(By.XPATH, ".//simple-tradition")
                # lấy innerText để giữ nguyên hiển thị (ví dụ: "个【個】")
                char_raw = simple_elem.get_attribute("innerText") or simple_elem.text
                character = " ".join(char_raw.split())  # normalize whitespace
            except Exception:
                # fallback: nếu không có simple-tradition thì lấy span.matched đầu tiên
                try:
                    char_elem = item.find_element(By.XPATH, ".//span[@class='matched']")
                    character = char_elem.text.strip()
                except Exception:
                    character = ""

            # pinyin
            try:
                pinyin_elem = item.find_element(By.XPATH, ".//div[contains(@class,'txt-pinyin')]//span")
                pinyin = pinyin_elem.text.strip()
            except:
                pinyin = ""

            # nghĩa (ưu tiên attribute title)
            try:
                mean_elem = item.find_element(By.XPATH, ".//div[contains(@class,'mean')]//span")
                meaning = (mean_elem.get_attribute("title") or mean_elem.text).strip()
            except:
                meaning = ""

            if character:
                word_data = {
                    "level": level,
                    "character": character,
                    "pinyin": pinyin,
                    "meaning": meaning
                }
                output.append(word_data)
                print(f"✅ {character} ({pinyin}) - {meaning}")
        except Exception as e:
            print(f"⚠️ Bỏ qua 1 phần tử do lỗi: {e}")
            continue

# ---- Lưu JSON ----
output_file = f"hsk{level}_hanzii.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=4)

driver.quit()
print(f"\n🎉 Đã lưu {len(output)} từ vào '{output_file}'")
