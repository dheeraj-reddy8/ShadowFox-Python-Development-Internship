import requests
from bs4 import BeautifulSoup
import csv

# ShadowFox website URL
url = "https://www.shadowfox.org.in/"

try:
    # Send request
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract title
    title = soup.title.text if soup.title else "No Title Found"

    # Extract headings
    headings = []
    for tag in soup.find_all(["h1", "h2", "h3"]):
        headings.append(tag.get_text(strip=True))

    # Extract links
    links = []
    for link in soup.find_all("a"):
        href = link.get("href")
        text = link.get_text(strip=True)

        if href:
            links.append([text, href])

    # Display extracted data
    print("\nWebsite Title:")
    print(title)

    print("\nHeadings:")
    for heading in headings:
        print(heading)

    print("\nLinks:")
    for text, href in links:
        print(text, "->", href)

    # Save headings to CSV
    with open("shadowfox_headings.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Headings"])

        for heading in headings:
            writer.writerow([heading])

    # Save links to CSV
    with open("shadowfox_links.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Link Text", "URL"])

        for link in links:
            writer.writerow(link)

    print("\nData successfully saved to CSV files.")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the website.")

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except Exception as e:
    print("Unexpected Error:", e)