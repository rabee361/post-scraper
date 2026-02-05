import re

class PostFormatter:
    def __init__(self):
        pass

    def clean_text(self, text):
        # Remove multiple newlines and extra spaces
        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r' +', ' ', text)
        return text.strip()

    def format_post(self, title, content):
        clean_content = self.clean_text(content)
        
        # 1. Title
        raw_title = title.split('|')[0].split('-')[0].strip() # Clean common site suffixes
        post_title = f"🌟 {raw_title.upper()} 🌟"
        
        # 2. Body (Simple summarization: take first few paragraphs or sentences)
        paragraphs = [p for p in clean_content.split('\n') if len(p) > 50]
        if paragraphs:
            # Take the first 2-3 significant paragraphs
            body_text = "\n\n".join(paragraphs[:3])
            # Truncate if too long (e.g., 500 chars)
            if len(body_text) > 800:
                body_text = body_text[:797] + "..."
        else:
            body_text = clean_content[:500] + "..." if len(clean_content) > 500 else clean_content

        # 3. Fin (Closing)
        fin = "🔗 Read more: [Link]\n\n#Scraping #Inspiration #TechUpdate 🚀"

        formatted = f"{post_title}\n\n{body_text}\n\n{fin}"
        return formatted

if __name__ == "__main__":
    formatter = PostFormatter()
    output = formatter.format_post("Breaking News - Tech Blog", "This is a long content about scraping. \n\n It covers many details. \n\n Another paragraph with more info. \n\n Fin.")
    print(output)
