import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ScraperEngine:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
        
        self.driver = webdriver.Chrome(options=chrome_options)

    def scrape_url(self, url):
        print(f"📄 Scraping content from: {url}")
        try:
            self.driver.get(url)
            # Wait for body to be present
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            time.sleep(2) # Extra buffer for JS

            # Extract Title
            title = self.driver.title
            
            # Extract Main Content
            # We try to find common content containers
            content_selectors = [
                "article", "main", ".content", "#content", ".post-content", ".article-body", ".entry-content"
            ]
            
            main_text = ""
            for selector in content_selectors:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element and element.text.strip():
                        main_text = element.text.strip()
                        break
                except:
                    continue
            
            # Fallback if no selector worked
            if not main_text:
                main_text = self.driver.find_element(By.TAG_NAME, "body").text.strip()

            # Basic cleaning: limit text length for social media context if needed, 
            # but we'll do that in the formatter.
            return {
                "url": url,
                "title": title,
                "content": main_text
            }

        except Exception as e:
            print(f"❌ Error scraping {url}: {e}")
            return None

    def close(self):
        self.driver.quit()

if __name__ == "__main__":
    engine = ScraperEngine()
    data = engine.scrape_url("https://example.com")
    print(data)
    engine.close()
