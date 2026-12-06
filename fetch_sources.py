
import requests
import json
import time
import re
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urljoin, urlparse, urldefrag
from bs4 import BeautifulSoup

# --------------------------------------------------
# 1. OFFICIAL SOURCE WEBSITES
# --------------------------------------------------


SOURCE_REGISTER = {
    "state_sources": {
        "Andhra Pradesh": "https://apagriculture.vassarlabs.com/",
        "Telangana": "https://agri.telangana.gov.in/",
        "Tamil Nadu": "https://www.agrimark.tn.gov.in/",
        "Kerala": "https://keralaagriculture.gov.in/",
        "Karnataka": "https://raitamitra.karnataka.gov.in/en"
    }
}


# --------------------------------------------------
# 2. SEARCH KEYWORDS
# --------------------------------------------------

KEYWORDS = [
    "agriculture",
    "agricultural",
    "harvest",
    "crop",
    "paddy",
    "rice",
    "sugarcane",
    "market",
    "price",
    "commodity",
    "arrival",
    "agmarknet",
    "festival",
    "sankranti",
    "sankranthi",
    "pongal",
    "tourism",
    "visitor",
    "pilgrim",
    "retail",
    "textile",
    "handloom",
    "economic review",
    "statistics",
    "district",
    "weather",
    "rainfall",
    "forecast",
    "report"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
}

TIMEOUT = 20
MAX_RELEVANT_LINKS_PER_WEBSITE = 8


# --------------------------------------------------
# 3. CHECK WHETHER A LINK IS RELEVANT
# --------------------------------------------------

def find_keywords(text):
    text = text.lower()

    return [
        keyword
        for keyword in KEYWORDS
        if keyword in text
    ]


# --------------------------------------------------
# 4. DOWNLOAD AND EXTRACT A WEBPAGE
# --------------------------------------------------

def fetch_website(name, url, page_type="homepage"):

    print(f"\nFetching: {name}")
    print("URL:", url)

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type", ""
        ).lower()

        if "html" not in content_type:
            return {
                "source_name": name,
                "requested_url": url,
                "status": "Skipped",
                "reason": "Page is not HTML content."
            }

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove unnecessary page elements
        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript"
        ]):
            tag.decompose()

        title = (
            soup.title.get_text(strip=True)
            if soup.title
            else "Title not available"
        )

        page_text = soup.get_text(
            separator=" ",
            strip=True
        )

        page_text = re.sub(
            r"\s+",
            " ",
            page_text
        )

        matched_keywords = find_keywords(
            title + " " + page_text
        )

        return {
            "source_name": name,
            "page_type": page_type,
            "requested_url": url,
            "final_url": response.url,
            "http_status": response.status_code,
            "title": title,
            "retrieved_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "matched_keywords": matched_keywords,
            "content": page_text[:10000],
            "status": "Retrieved"
        }

    except requests.RequestException as error:

        print("Error:", error)

        return {
            "source_name": name,
            "page_type": page_type,
            "requested_url": url,
            "status": "Failed",
            "reason": str(error)
        }


# --------------------------------------------------
# 5. FIND RELEVANT LINKS ON THE HOMEPAGE
# --------------------------------------------------

def discover_relevant_links(base_url):

    try:
        response = requests.get(
            base_url,
            headers=HEADERS,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        if "html" not in response.headers.get(
            "Content-Type", ""
        ).lower():
            return []

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        base_domain = urlparse(
            response.url
        ).netloc.lower()

        relevant_links = []

        for link in soup.find_all("a", href=True):

            link_text = link.get_text(
                " ",
                strip=True
            )

            href = link["href"].strip()

            full_url = urljoin(
                response.url,
                href
            )

            full_url = urldefrag(full_url)[0]

            parsed_url = urlparse(full_url)

            # Only allow HTTP and HTTPS links
            if parsed_url.scheme not in ["http", "https"]:
                continue

            # Stay on the same website domain
            if parsed_url.netloc.lower() != base_domain:
                continue

            # Ignore document downloads for this HTML collector
            if parsed_url.path.lower().endswith(
                (".pdf", ".jpg", ".jpeg", ".png", ".zip", ".xlsx", ".csv")
            ):
                continue

            combined_text = (
                link_text + " " + full_url
            ).lower()

            matches = find_keywords(combined_text)

            if matches and full_url != response.url:
                relevant_links.append({
                    "url": full_url,
                    "link_text": link_text,
                    "matched_keywords": matches
                })

        # Remove duplicate URLs
        unique_links = {}

        for item in relevant_links:
            unique_links[item["url"]] = item

        return list(unique_links.values())[
            :MAX_RELEVANT_LINKS_PER_WEBSITE
        ]

    except requests.RequestException as error:

        print(
            "Could not discover links:",
            error
        )

        return []


# --------------------------------------------------
# 6. COLLECT ALL SOURCES
# --------------------------------------------------

def main():

    results = []
    visited_urls = set()

    # Use exactly one official source for each state
    websites = list(
        SOURCE_REGISTER["state_sources"].items()
    )

    print("\nTotal state sources:", len(websites))

    for state, url in websites:
        print(state, ":", url)

    for name, url in websites:

        homepage = fetch_website(
            name,
            url,
            "homepage"
        )

        results.append(homepage)

        if homepage["status"] != "Retrieved":
            continue

        visited_urls.add(homepage["final_url"])

        links = discover_relevant_links(url)

        print("Relevant links discovered:", len(links))

        for link in links:

            link_url = link["url"]

            if link_url in visited_urls:
                continue

            visited_urls.add(link_url)

            page = fetch_website(
                name,
                link_url,
                "relevant_link"
            )

            page["discovered_link_text"] = link["link_text"]
            page["discovered_keywords"] = link["matched_keywords"]

            results.append(page)

            time.sleep(0.5)

        time.sleep(0.5)

    # Save results
    output_file = (
        Path(__file__).resolve().parent
        / "retrieved_sources.json"
    )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    successful = sum(
        1 for item in results
        if item["status"] == "Retrieved"
    )

    failed = sum(
        1 for item in results
        if item["status"] == "Failed"
    )

    skipped = sum(
        1 for item in results
        if item["status"] == "Skipped"
    )

    relevant_pages = sum(
        1 for item in results
        if item.get("page_type") == "relevant_link"
        and item["status"] == "Retrieved"
    )

    print("\n========== SOURCE FETCH SUMMARY ==========")
    print("Total pages attempted:", len(results))
    print("Successfully retrieved:", successful)
    print("Relevant pages retrieved:", relevant_pages)
    print("Failed:", failed)
    print("Skipped:", skipped)
    print("Saved file:", output_file)

    # --------------------------------------------------
    # 7. SAVE RESULTS
    # --------------------------------------------------

    output_file = (
        Path(__file__).resolve().parent
        / "retrieved_sources.json"
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    successful = sum(
        1
        for item in results
        if item["status"] == "Retrieved"
    )

    failed = sum(
        1
        for item in results
        if item["status"] == "Failed"
    )

    skipped = sum(
        1
        for item in results
        if item["status"] == "Skipped"
    )

    relevant_pages = sum(
        1
        for item in results
        if item.get("page_type") == "relevant_link"
        and item["status"] == "Retrieved"
    )

    print("\n========== SOURCE FETCH SUMMARY ==========")

    print("Total pages attempted:", len(results))
    print("Successfully retrieved:", successful)
    print("Relevant pages retrieved:", relevant_pages)
    print("Failed:", failed)
    print("Skipped:", skipped)

    print("Saved file:", output_file)

    print(
        "\nIMPORTANT: Retrieved pages are not automatically "
        "verified evidence. Check their actual content."
    )


if __name__ == "__main__":
    main()
