from playwright.sync_api import sync_playwright

def scrape_blocket(url):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url)
        page.wait_for_selector("article")

        listings = page.query_selector_all("article")

        for item in listings[:10]:
            try:
                text = item.inner_text()
                lines = text.split("\n")

                title = ""
                price = ""
                mil = ""
                year = ""

                # Titel = första 1–2 rader
                if len(lines) >= 2:
                    title = lines[0] + " " + lines[1]
                elif len(lines) >= 1:
                    title = lines[0]

                for line in lines:

                    # Pris
                    if "kr" in line:
                        price = line

                    # År + mil
                    if "·" in line and "mil" in line:
                        parts = line.split("·")

                        if len(parts) >= 2:
                            year = parts[0].strip()
                            mil = parts[1].strip()

                results.append({
                    "title": title,
                    "price": price,
                    "mil": mil,
                    "year": year
                })

            except:
                continue

        browser.close()

    return results


if __name__ == "__main__":
    url = "https://www.blocket.se/bilar/sok?q=mercedes+c+klass+diesel&cg=1020"
    
    data = scrape_blocket(url)

    cleaned = []

    for car in data:
        if car["price"] and car["mil"] and car["year"]:
            cleaned.append(car)

    for i, car in enumerate(cleaned, 1):
        print(f"{i}. {car}\n")