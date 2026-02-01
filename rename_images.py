import os

# Base directory for images
IMG_DIR = "images/fondos"

# Map: Old Slug -> New Slug
renames = {
    "fondo-santiago-costamagna": "santiago-costamagna-2",
    "fondo-nicolas-esandi": "nicolas-esandi-2",
    "fondo-jose-fagnano": "jose-fagnano-2",
    "fondo-evasio-garrone": "evasio-garrone-2",
    "fondo-mateo-gavotto": "mateo-gavoto",
    "fondo-zacarias-genghini": "zacarias-genghini-3",
    "fondo-domingo-milanesio": "domingo-milanesio-2",
    "fondo-ceferino-namuncura": "ceferino-namuncura-2",
    "fondo-bartolome-panaro": "bartolome-panaro-2",
    "fondo-bernardo-vacchina": "bernardo-vacchina-2",
    "fondo-artemides-zatti": "artemides-zatti-santo",
    "fondo-juan-zenone": "juan-zenone-2"
}

print(f"--- Renaming Images in {IMG_DIR} ---")

if not os.path.exists(IMG_DIR):
    print(f"Error: Directory {IMG_DIR} does not exist.")
    exit(1)

for old_slug, new_slug in renames.items():
    old_path = os.path.join(IMG_DIR, f"{old_slug}.jpg")
    new_path = os.path.join(IMG_DIR, f"{new_slug}.jpg")
    
    # Check if old file exists
    if os.path.exists(old_path):
        # Check if new file already exists (to avoid overwriting if run twice)
        if os.path.exists(new_path):
            print(f"[SKIP] Target already exists: {new_slug}.jpg")
        else:
            try:
                os.rename(old_path, new_path)
                print(f"[OK] Renamed: {old_slug}.jpg -> {new_slug}.jpg")
            except Exception as e:
                print(f"[ERROR] Could not rename {old_slug}.jpg: {e}")
    else:
        # Maybe it was already renamed or never existed
        if os.path.exists(new_path):
             print(f"[INFO] Already correct: {new_slug}.jpg")
        else:
             print(f"[MISSING] Source file not found: {old_slug}.jpg")

print("--- Done ---")
