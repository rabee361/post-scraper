import sys
from finder import WebFinder
from engine import ScraperEngine
from formatter import PostFormatter

def main():
    print("🕸️  Welcome to the Website-to-Social Scraper 🕸️")
    
    url = input("👉 Enter the website URL to scan (e.g., https://example.com): ").strip()
    if not url.startswith("http"):
        print("❌ Invalid URL. Please include http:// or https://")
        return

    # 1. Page Discovery
    print("\n🔍 Discovering scrapable pages...")
    finder = WebFinder(url)
    finder.find_pages()
    pages = finder.get_results()
    finder.close()

    if not pages:
        print("⚠️ No specific content pages found. Proceeding with the base URL.")
        pages = [url]
    
    print(f"\n✅ Found {len(pages)} potential pages:")
    for i, page in enumerate(pages[:10], 1): # Show first 10
        print(f"  [{i}] {page}")
    
    choice = input("\n👉 Enter the number of the page to scrape (or 'all' to process first 3): ").strip().lower()
    
    to_process = []
    if choice == 'all':
        to_process = pages[:3]
    else:
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(pages):
                to_process = [pages[idx]]
        except ValueError:
            print("❌ Invalid choice. Defaulting to first page.")
            to_process = [pages[0]]

    # 2. Content Extraction & Formatting
    engine = ScraperEngine()
    formatter = PostFormatter()

    print("\n🚀 Processing pages...")
    
    for p_url in to_process:
        print("-" * 30)
        data = engine.scrape_url(p_url)
        if data:
            post = formatter.format_post(data['title'], data['content'])
            # Replace placeholder with real URL
            post = post.replace("[Link]", p_url)
            
            print("\n📸 FORMATTED SOCIAL MEDIA POST:")
            print("=" * 40)
            print(post)
            print("=" * 40)
        else:
            print(f"❌ Could not extract data from {p_url}")

    engine.close()
    print("\n✨ Done! Copy the post above and share it! ✨")

if __name__ == "__main__":
    main()
