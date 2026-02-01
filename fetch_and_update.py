import json
import urllib.request
import urllib.parse
import re
import os
import time
from bs4 import BeautifulSoup

# Configuration
BASE_URL = "http://181.197.198.42"
JSON_FILE = "fondos.json"
RAW_IMG_DIR = "images/raw"

def get_html(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        if e.code == 404:
            # print(f"  URL returned 404: {url}") # Suppress repetitive 404 logs
            pass
        else:
            print(f"Error fetching {url}: {e}")
        return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def download_image(url, save_path):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(save_path, 'wb') as f:
                f.write(response.read())
        return True
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False

def find_fund_page_url(fund_name_search, search_html, original_fund_name, depth=0):
    if depth > 1: # Prevent infinite recursion if AtoM has complex nested filters
        print("    Max search depth reached.")
        return None

    soup = BeautifulSoup(search_html, 'html.parser')
    
    search_containers = soup.find_all(['div', 'ul'], class_=lambda x: x and ('list-group' in x.split() or 'result-list' in x.split() or 'io-list' in x.split() or 'search-results' in x.split()))
    if not search_containers:
        search_containers = [soup]

    scored_links = []
    
    original_full_name_lower = original_fund_name.lower().strip()
    original_surname_lower = original_full_name_lower.split(',')[0].strip()
    
    for container in search_containers:
        for a_tag in container.find_all('a', href=True):
            href = a_tag['href']
            text = a_tag.get_text(strip=True)
            text_lower = text.lower()
            
            score = 0
            
            if (href.startswith('/index.php/') and 
                not any(sys_path in href for sys_path in ['/informationobject/browse', '/actor/browse', '/repository/browse', '/function/browse', '/taxonomy/index/', '/user/login', '/about', '/privacy', '/contact', '/clipboard', '/search/autocomplete'])):
                
                # Check for filter links
                is_filter_link = '?' in href and ('creators=' in href or 'query=' in href) and '/informationobject/browse' in href
                
                if is_filter_link:
                    # If it's a filter link and matches the name, give it a medium score, it's a potential next step
                    if original_surname_lower in text_lower and original_full_name_lower in text_lower:
                        score += 6
                    elif original_surname_lower in text_lower:
                        score += 3
                    # Add a flag to indicate this is a filter link
                    scored_links.append((score, text, href, True)) # is_filter_link = True
                    # print(f"    - Candidate (Filter): Score={score}, Text='{text}', Href='{href}') # Removed debug for cleaner output
                else:
                    # Not a filter link, potentially a direct fund page
                    if original_full_name_lower == text_lower:
                        score += 10 # Exact text match
                    elif original_full_name_lower in text_lower:
                        score += 8 # Full name contained
                    elif original_surname_lower in text_lower:
                        score += 5 # Surname contained
                    elif original_full_name_lower in href.lower():
                        score += 4 # Full name in href
                    elif original_surname_lower in href.lower():
                        score += 3 # Surname in href
                    
                    if 'visit' in text_lower or 'visits' in text_lower:
                        score -= 5
                    if text_lower == 'archival descriptions':
                        score -= 10
                    if text_lower.isdigit():
                        score -= 10
                    
                    if score > 0:
                        scored_links.append((score, text, href, False)) # is_filter_link = False
                        # print(f"    - Candidate (Direct): Score={score}, Text='{text}', Href='{href}') # Removed debug for cleaner output

    if scored_links:
        scored_links.sort(key=lambda x: x[0], reverse=True)
        best_candidate = scored_links[0]
        
        print(f"  Best candidate for '{original_fund_name}': Score={best_candidate[0]}, Text='{best_candidate[1]}', Href='{best_candidate[2]}', IsFilter={best_candidate[3]})")

        if best_candidate[3] and depth == 0: # If it's a filter link and we are on the first search
            print(f"  [!] Found filter link. Performing second jump to: {BASE_URL}{best_candidate[2]}")
            filter_html = get_html(f"{BASE_URL}{best_candidate[2]}")
            if filter_html:
                return find_fund_page_url(fund_name_search, filter_html, original_fund_name, depth + 1) # Recurse
        elif not best_candidate[3]: # It's a direct link
            return best_candidate[2]
    
    print(f"  [!] No suitable direct link found for '{original_fund_name}'.")
    return None

def main():
    print("--- Starting Auto-Discovery and Image Fetching (Improved) ---")
    
    # Ensure directory exists
    if not os.path.exists(RAW_IMG_DIR):
        os.makedirs(RAW_IMG_DIR)

    # Load Funds
    with open(JSON_FILE, 'r', encoding='utf-8') as f:
        funds = json.load(f)

    updated_funds = []
    
    for fund in funds:
        name_surname = fund['name'].split(',')[0].strip() # "Fagnano"
        full_name = fund['name'].strip() # "Fagnano, José"
        
        # Prepare a search string that's likely to hit
        fund_name_search = full_name
        
        current_slug = fund['slug']
        
        print(f"\nProcessing: {full_name}")
        
        real_fund_slug = None
        
        # Try current slug first
        test_url = f"{BASE_URL}/index.php/{current_slug}"
        print(f"  Attempting direct URL: {test_url}")
        html_content = get_html(test_url)
        
        if html_content:
            print("  Direct URL successful.")
            real_fund_slug = current_slug
        else:
            print(f"  Direct URL failed for '{current_slug}'. Searching...")
            search_query_encoded = urllib.parse.quote(name_surname) # Search by surname
            search_url = f"{BASE_URL}/index.php/informationobject/browse?query={search_query_encoded}"
            
            print(f"  Searching at: {search_url}")
            search_html = get_html(search_url)
            
            if search_html:
                found_href = find_fund_page_url(name_surname, search_html, full_name, 0) # Pass original_fund_name and depth
                if found_href:
                    real_fund_slug = found_href.replace("/index.php/", "").split("?")[0]
                    print(f"  Found via search: {real_fund_slug}")
                    html_content = get_html(f"{BASE_URL}{found_href}")
                else:
                    print(f"  [!] No suitable link found in search results for '{full_name}'.")
            else:
                print(f"  [!] Failed to fetch search results for '{full_name}'.")

        if not real_fund_slug or not html_content_for_fund:
            print(f"  [!] Could not determine page for '{full_name}'. Skipping image download and slug update.")
            updated_funds.append(fund)
            continue

        # Update the slug in our data to the real one found
        fund['slug'] = real_fund_slug
        
        # 2. Extract Image from the fund page HTML
        # Note: html_content_for_fund is guaranteed to be defined and Truthy here because of the check above
        soup = BeautifulSoup(html_content_for_fund, 'html.parser')
        
        img_url = None
        # Look for image in the slider: <div id="atom-slider-images"> ... <img src="...">
        slider_div = soup.find(id="atom-slider-images")
        if slider_div:
            img_tag = slider_div.find('img', src=re.compile(r'/uploads/'))
            if img_tag:
                img_url = f"{BASE_URL}{img_tag['src']}"
        
        # If no image found in main fund page, try to find a "Fotografías" series link
        if not img_url:
            print("  [?] No image in main carousel. Looking for 'Fotografías' series...")
            # Look for links with text "Fotografías" or similar
            photo_series_link = None
            for a_tag in soup.find_all('a', href=True):
                if 'fotografía' in a_tag.get_text(strip=True).lower() or 'fotografia' in a_tag.get_text(strip=True).lower():
                    # Ensure it's an internal link and not a generic browse link
                    href = a_tag['href']
                    if href.startswith('/index.php/') and 'browse' not in href:
                        photo_series_link = href
                        break
            
            if photo_series_link:
                print(f"  [+] Found 'Fotografías' series: {photo_series_link}. Following...")
                photo_html = get_html(f"{BASE_URL}{photo_series_link}")
                if photo_html:
                    photo_soup = BeautifulSoup(photo_html, 'html.parser')
                    slider_div_sub = photo_soup.find(id="atom-slider-images")
                    if slider_div_sub:
                        img_tag_sub = slider_div_sub.find('img', src=re.compile(r'/uploads/'))
                        if img_tag_sub:
                            img_url = f"{BASE_URL}{img_tag_sub['src']}"
                            print(f"  [+] Found image in sub-series!")
        else:
            img_url = None

        if img_url:
            print(f"  Found Image: {img_url}")
            save_path = f"{RAW_IMG_DIR}/{fund['slug']}.jpg"
            if download_image(img_url, save_path):
                print(f"  [OK] Downloaded to {save_path}")
            else:
                print("  [!] Download failed")
        else:
            print("  [!] No image found in carousel on the fund page.")
            
        updated_funds.append(fund)
        time.sleep(0.5) # Be nice to the server

    # Save updated JSON
    print("\nUpdating fondos.json with verified slugs...")
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(updated_funds, f, indent=4, ensure_ascii=False)
    print("Done.")

if __name__ == "__main__":
    main()