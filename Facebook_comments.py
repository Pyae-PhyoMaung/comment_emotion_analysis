from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# --- CONFIGURATION ---
POST_URL = "https://www.facebook.com/ElevenMediaGroup/posts/pfbid037Rhxd4FefxwnbLLdt22Q7s5fBdDby9jw4ooQqmZfWpbxhTxgVRsuiaVDoXwsrWYRl?__cft__[0]=AZaMiDYO76Uwf9xonkeDEpg2qUi6q_WMjCalKsTDG2q70uxgTEjubHn6wx8Dxhu7IUQU6vgSCfQJDhu7Hbo-MJugoWzDb0ZQC8mpOG1BQbil3jr6cD4AMAcBQ_yU_T8uPrGISTYHtrk-t8fYbAzb02WuVBwqGv4ycUh4BPYkhBrtneYEFu6og3IMjUnUVz_0UJU&__tn__=%2CO%2CP-R" 
CHROME_USER_DATA = r"C:\Users\User\AppData\Local\Google\Chrome\User Data\Profile 2" 
SCROLL_COUNT = 20  # ၂၀ လောက်ပဲ အရင်စမ်းပါ (ဖြည်းဖြည်းချင်းဆွဲမယ်)

def smart_fb_scraper():
    chrome_options = Options()
    chrome_options.add_argument(f"--user-data-dir={CHROME_USER_DATA}")
    chrome_options.add_argument("--profile-directory=Default")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    all_comments_list = set() # Memory ထဲမှာ သိမ်းထားမယ့်နေရာ

    try:
        driver.get(POST_URL)
        print("Page ပွင့်လာပါပြီ။ 'All Comments' ကို Manual ပြောင်းပေးပါ။ (၁၅ စက္ကန့် စောင့်ပါမည်)")
        time.sleep(30)

        for i in range(SCROLL_COUNT):
            # ၁။ အခု မြင်နေရတဲ့ Comment တွေကို အရင်သိမ်းမယ်
            # ကွန်မန့်အစစ်တွေပဲရှိတဲ့ CSS Selector (dir=auto ပါတဲ့ span တွေကိုပဲ ယူမယ်)
            elements = driver.find_elements(By.CSS_SELECTOR, 'div[role="article"] span[dir="auto"]')
            
            for el in elements:
                txt = el.text.strip()
                # Eleven ရဲ့ မသက်ဆိုင်တဲ့ စာသားတွေ မပါအောင် စစ်ထုတ်ခြင်း
                if len(txt) > 5 and not any(x in txt for x in ['■', '>>>', 'Website', 'Broadcasting', 'See more']):
                    all_comments_list.add(txt)
            
            print(f"Current Memory Count: {len(all_comments_list)} comments...")

            # ၂။ "View more comments" ရှိရင် နှိပ်မယ်
            try:
                btn = driver.find_element(By.XPATH, "//span[contains(text(), 'View more comments') or contains(text(), 'နောက်ထပ် ကွန်မန့်')]")
                driver.execute_script("arguments[0].click();", btn)
                time.sleep(3)
            except:
                # ခလုတ်မရှိရင် အောက်ကို နည်းနည်းပဲ Scroll ဆွဲမယ်
                driver.execute_script("window.scrollBy(0, 800);")
                time.sleep(2)

        # ၃။ သိမ်းဆည်းခြင်း
        df = pd.DataFrame(list(all_comments_list), columns=['comment_text'])
        df.to_csv("smart_fb_dataset.csv", index=False, encoding='utf-8-sig')
        print(f"အောင်မြင်ပါသည်။ စုစုပေါင်း {len(df)} ကြောင်း ရရှိပါသည်။")

    finally:
        driver.quit()

if __name__ == "__main__":
    smart_fb_scraper()