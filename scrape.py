import requests
from bs4 import BeautifulSoup
import csv
import time
import re
from urllib.parse import urljoin, urlparse
from typing import List, Dict

# Configuration Constants
# =======================

# Base URL for the archived MyFootDr website (Wayback Machine)
BASE_URL = "https://web.archive.org/web/20250708180027/https://www.myfootdr.com.au"

# Main clinics page URL - starting point for scraping
MAIN_CLINICS_URL = f"{BASE_URL}/our-clinics/"

# HTTP headers to mimic a real browser request
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}


def fetch_page(url: str) -> str:
    """
    Fetch HTML content from a given URL with error handling and rate limiting.
    """
    try:
        # Polite delay to avoid rate limiting and be respectful to servers
        time.sleep(1)
        
        # Make HTTP GET request with browser-like headers
        response = requests.get(url, headers=HEADERS)
        
        # Raise exception for bad status codes (4xx, 5xx)
        response.raise_for_status()
        
        return response.text
        
    except requests.RequestException as e:
        # Log error and return empty string to allow graceful failure
        print(f"Error fetching {url}: {e}")
        return ""


def extract_regions(html: str) -> List[str]:
    """
    Extract region URLs from the main clinics page.
    """
    soup = BeautifulSoup(html, 'lxml')
    
    # Find the "Our Clinics" navigation item
    our_clinics_li = soup.find("a", string="Our Clinics").find_parent("li")

    # Extract all sub-region links (skip the first link which is "Our Clinics" itself)
    region_links = our_clinics_li.find_all("a")[1:]
    
    result_links = []
    for link in region_links:
        # Clean the Wayback Machine URL format
        # Original format: /web/{timestamp}/https://www.myfootdr.com.au/region/
        # Clean format: https://www.myfootdr.com.au/region/
        href = link['href']
        clean_url = href.split("/web/")[1].split("/", 1)[1]
        result_links.append(clean_url)
        
    return result_links


def extract_clinics(html: str) -> List[str]:
    """
    Extract individual clinic URLs from a region page.
    """
    soup = BeautifulSoup(html, 'lxml')
    
    # Find the main container div for regional clinics
    container = soup.find("div", class_="div-table responsive-table regional-clinics w100")

    if not container:
        print("Error: Regional clinics container not found")
        return []

    # Extract all links within the container
    raw_links = container.find_all("a", href=True)

    clinic_urls = []

    # Clean URLs by removing Wayback Machine prefixes
    for tag in raw_links:
        url = tag["href"]
        
        # Remove Wayback Machine prefix if present
        if "/web/" in url:
            # Extract only the https:// part
            url = url[url.find("https://"):]
        
        clinic_urls.append(url)

    return clinic_urls


def extract_clinic_details(html: str, clinic_url: str) -> Dict[str, str]:
    """
    Extract detailed information from an individual clinic page.
    """
    soup = BeautifulSoup(html, 'lxml')
    
    # Initialize details dictionary with empty values
    details = {
        'Name of Clinic': '',
        'Address': '',
        'Email': '',
        'Phone': '',
        'Services': ''
    }
    
    # Extract clinic name from h1 tag
    h1 = soup.find('h1')
    if h1:
        details['Name of Clinic'] = h1.get_text(strip=True)
        print(f"Found clinic: {details['Name of Clinic']}")
    
    # Extract address information
    address_container = soup.find('div', class_="address")
    if address_container:
        a_tag = address_container.find("a")
        if a_tag:
            # Remove icon spans that may interfere with text extraction
            icon = a_tag.find("span", class_="i-heartxp")
            if icon:
                icon.decompose()  # Remove icon completely from the parse tree
            
            details['Address'] = a_tag.get_text(separator=' ', strip=True)
    
    print(f"Address: {details['Address']}")
    
    # Extract email address from mailto links
    email_container = soup.find('a', title=re.compile(r"Send an email to"))
    if email_container:
        # Remove icon spans
        icon_email = email_container.find("span", class_="i-heartxp")
        if icon_email:
            icon_email.decompose()
        
        details['Email'] = email_container.get_text(strip=True)
    
    print(f"Email: {details['Email']}")
    
    # Extract phone number from specific button/link
    phone_container = soup.find('a', class_="smart-button rose-button rose-o desktoponly")
    if phone_container:
        # Remove "Call " prefix (first 5 characters) from phone text
        phone_text = phone_container.get_text(strip=True)
        details['Phone'] = phone_text[5:] if len(phone_text) > 5 else phone_text
    
    print(f"Phone: {details['Phone']}")
    
    # Extract services information
    services_list = []
    
    # Find the "Services Available" section
    h2_tag = soup.find("h2", string=lambda text: text and text.strip() == "Services Available")
    
    if h2_tag:
        # Get the parent div containing services
        services_div = h2_tag.find_parent("div")
        if services_div:
            # Find all h3 tags within the services section
            h3s = services_div.find_all('h3')
            for h3 in h3s:
                services_list.append(h3.get_text(strip=True))
    
    # Join services with commas
    details['Services'] = ', '.join(services_list)
    print(f"Services: {details['Services']}")
    
    return details


def main():
    """
    Main execution function for the clinic data scraper.
    """
    print("Starting MyFootDr clinic data scraper...")
    print("=" * 50)
    
    # Step 1: Fetch main clinics page and extract regions
    print("\n1. Fetching main clinics page...")
    main_html = fetch_page(MAIN_CLINICS_URL)
    
    if not main_html:
        print("Failed to fetch main page. Exiting.")
        return
    
    regions = extract_regions(main_html)
    print(f"Found {len(regions)} regions.")
    
    # Initialize list to store all clinic data
    all_clinics = []
    
    # Step 2: Process each region
    print("\n2. Processing regions and extracting clinics...")
    for region in regions:
        print(f"\nProcessing region: {region}")
        
        # Fetch region page
        region_html = fetch_page(region)
        if not region_html:
            print(f"  Warning: Failed to fetch region page, skipping...")
            continue
        
        # Extract clinics from region page
        clinics = extract_clinics(region_html)
        print(f"  Found {len(clinics)} clinics in this region.")
        
        # Step 3: Process each clinic in the region
        for clinic_url in clinics:
            print(f"  Processing clinic: {clinic_url}")
            
            # Fetch clinic page
            clinic_html = fetch_page(clinic_url)
            if clinic_html:
                # Extract clinic details
                details = extract_clinic_details(clinic_html, clinic_url)
                all_clinics.append(details)
                print(f"  ✓ Successfully scraped: {details['Name of Clinic']}")
            else:
                print(f"  ✗ Failed to fetch clinic page, skipping...")
    
    # Step 4: Save data to CSV file
    print(f"\n3. Saving data to CSV file...")
    if all_clinics:
        # Define CSV column headers
        fieldnames = ['Name of Clinic', 'Address', 'Email', 'Phone', 'Services']
        
        # Write data to CSV file with proper encoding
        with open('myfootdr_clinics.csv', 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_clinics)
        
        print(f"\n✓ Success! Scraped {len(all_clinics)} clinics.")
        print(f"✓ Data saved to 'myfootdr_clinics.csv'")
        
    else:
        print("\n✗ No clinics were scraped. Please check:")
        print("  - Network connectivity")
        print("  - Website availability")
        print("  - HTML selectors (may need updating)")
        print("  - Wayback Machine timestamp")
    
    print("\nScraping completed.")


# Script entry point
if __name__ == "__main__":
    main()
