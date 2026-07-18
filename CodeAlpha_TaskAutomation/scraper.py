import requests
from bs4 import BeautifulSoup
#---List of websits to scrape---
websites = ["https://www.netflix.com",
            "https://www.python.org",
            "https://www.github.com",
            "https://www.bbc.com",
            "https://www.isro.gov.in"]
print("=" * 50)
print("            Web Title Scraper")
print("=" * 50)
print(f"  Total websites to scrape: {len(websites)}")
print("=" * 50)
print()
# --- Scraping Loop ---
results = []

for url in websites:
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.find("title").text.strip()
        print(f"  🌐 Visiting : {url}")
        print(f"  ✅ Title    : {title}")
        print()
        results.append({"url": url, "title": title})

    except requests.exceptions.ConnectionError:
        print(f"  🌐 Visiting : {url}")
        print(f"  ❌ Error    : Could not connect to website")
        print()
        results.append({"url": url, "title": "Connection Error"})

    except requests.exceptions.Timeout:
        print(f"  🌐 Visiting : {url}")
        print(f"  ❌ Error    : Website took too long to respond")
        print()
        results.append({"url": url, "title": "Timeout Error"})

    except AttributeError:
        print(f"  🌐 Visiting : {url}")
        print(f"  ❌ Error    : No title tag found on this page")
        print()
        results.append({"url": url, "title": "No Title Found"})
 # --- Save Results to File ---
print("=" * 50)
save = input("Do you want to save results? (yes/no): ").lower()

if save == "yes":
    with open("scraped_titles.txt", "w", encoding="utf-8") as file:
        file.write("=" * 50 + "\n")
        file.write("        🌐 Web Title Scraper Results\n")
        file.write("=" * 50 + "\n")
        file.write(f"  Total websites scraped: {len(results)}\n")
        file.write("=" * 50 + "\n\n")

        for item in results:
            file.write(f"  🌐 URL   : {item['url']}\n")
            file.write(f"  📌 Title : {item['title']}\n")
            file.write("-" * 50 + "\n")

        file.write("\n" + "=" * 50 + "\n")
        file.write("  Scraped using Python — CodeAlpha Internship\n")
        file.write("=" * 50 + "\n")

    print("  ✅ Results saved to 'scraped_titles.txt'!")

else:
    print("  Results not saved. Goodbye! 👋")

print()
print("=" * 50)
print("        ✅ Scraping Complete!")
print("=" * 50) 