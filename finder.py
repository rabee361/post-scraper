import time
from urllib.parse import urlparse, urljoin
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

class WebFinder:
    def __init__(self, base_url, max_depth=1):
        self.base_url = base_url
        self.domain = urlparse(base_url).netloc
        self.max_depth = max_depth
        self.visited = set()
        self.to_scrape = set()

        # Stealthy options
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
        
        self.driver = webdriver.Chrome(options=chrome_options)

    def is_internal(self, url):
        return urlparse(url).netloc == self.domain

    def find_pages(self, url=None, depth=0):
        if url is None:
            url = self.base_url
        
        if depth > self.max_depth or url in self.visited:
            return

        self.visited.add(url)
        print(f"🔍 Checking: {url}")

        try:
            self.driver.get(url)
            time.sleep(2) # Wait for JS to load

            links = self.driver.find_elements(By.TAG_NAME, "a")
            for link in links:
                href = link.get_attribute("href")
                if href:
                    full_url = urljoin(url, href).split('#')[0].rstrip('/')
                    if self.is_internal(full_url) and full_url not in self.visited:
                        # Simple heuristic: longer paths or specific words often indicate content pages
                        if any(word in full_url.lower() for word in ['blog', 'post', 'article', 'news' , 'p=']):
                             self.to_scrape.add(full_url)
                        
                        # Continue finding links
                        if depth < self.max_depth:
                            self.find_pages(full_url, depth + 1)
        except Exception as e:
            print(f"❌ Error scanning {url}: {e}")

    def get_results(self):
        # Fallback: if no scrapable pages found by heuristic, just return internal visted pages
        if not self.to_scrape:
            return [v for v in self.visited if v != self.base_url]
        return list(self.to_scrape)

    def close(self):
        self.driver.quit()

if __name__ == "__main__":
    # Test
    finder = WebFinder("https://example.com")
    finder.find_pages()
    print("Found pages:", finder.get_results())
    finder.close()
