import urllib.request
import urllib.parse
from bs4 import BeautifulSoup
import time

BASE_URL = "http://181.197.198.42"

targets = [
    "Costamagna, Santiago",
    "Esandi, Nicolás",
    "Fagnano, José",
    "Garrone, Evasio",
    "Gavotto, Mateo",
    "Genghini, Zacarías",
    "Milanesio, Domingo",
    "Namuncurá, Ceferino",
    "Panaro, Bartolomé",
    "Vacchina, Bernardo",
    "Zatti, Artémides",
    "Zenone, Juan"
]

def get_html(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        return None

def find_slug(name):
    surname = name.split(',')[0].strip()
    query = urllib.parse.quote(surname)
    search_url = f"{BASE_URL}/index.php/informationobject/browse?query={query}"
    
    html = get_html(search_url)
    if not html:
        return None

    soup = BeautifulSoup(html, 'html.parser')
    
    # Logic: Look for the most relevant link in results
    # Priority: Exact match on full name
    
    best_slug = None
    
    # Standard AtoM search results
    for article in soup.find_all('article'):
        a_tag = article.find('a')
        if not a_tag: continue
        
        href = a_tag.get('href', '')
        text = a_tag.get_text(strip=True)
        
        if name.lower() in text.lower():
            # Found a likely candidate
            # Check if it's a filter link (AtoM weirdness)
            if 'creators=' in href or 'query=' in href:
                # Follow the jump
                # print(f"  (Following filter for {name}...)")
                inner_html = get_html(f"{BASE_URL}{href}")
                if inner_html:
                    inner_soup = BeautifulSoup(inner_html, 'html.parser')
                    # Take the first real result in the filtered page
                    first_res = inner_soup.find('article')
                    if first_res and first_res.find('a'):
                        href = first_res.find('a')['href']
            
            clean_slug = href.replace('/index.php/', '').split('?')[0]
            return clean_slug

    return None

print("--- Buscando Slugs Correctos ---")
for name in targets:
    slug = find_slug(name)
    if slug:
        print(f"[ENCONTRADO] {name} => {slug}")
    else:
        print(f"[NO ENCONTRADO] {name}")
    time.sleep(0.5)
