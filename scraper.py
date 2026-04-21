import requests
from bs4 import BeautifulSoup
import csv
import time
import re
import os
import json
from datetime import datetime

# ============================================================
# CONFIGURATION
# ============================================================

BASE = "https://www.castorama.fr"
FILTER = "?Vendu+par=Castorama&sort=product.best_seller"

CATEGORY_URLS = {
    # Meuble de salle de bains
    "Meuble vasque": f"{BASE}/meuble-vasque/cat_id_0003854.cat{FILTER}",
    "Meuble sous-vasque": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/meuble-sous-vasque/cat_id_4210.cat{FILTER}",
    "Meuble sous lavabo": f"{BASE}/meuble-sous-lavabo/cat_id_0004515.cat{FILTER}",
    "Meuble de salle de bains faible profondeur": f"{BASE}/meuble-de-salle-de-bains-faible-profondeur/cat_id_0003481.cat{FILTER}",
    "Ensemble meuble de salle de bains": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/ensemble-meuble-de-salle-de-bains/cat_id_0005988.cat{FILTER}",
    "Armoire de salle de bains": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/colonne-et-armoire-de-salle-de-bains/armoire-de-salle-de-bains/cat_id_0006019.cat{FILTER}",
    "Colonne de salle de bains": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/colonne-et-armoire-de-salle-de-bains/colonne-de-salle-de-bains/cat_id_0006020.cat{FILTER}",
    "Etagère salle de bains": f"{BASE}/salle-de-bains-et-wc/accessoires-de-salle-de-bains/tablette-et-etagere-de-salle-de-bains/cat_id_1367.cat{FILTER}",
    "Armoire de toilette": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/armoire-de-toilette/cat_id_4208.cat{FILTER}",
    "Plan de travail salle de bains": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/plan-de-travail-salle-de-bains/cat_id_4184.cat{FILTER}",
    # Lavabo, vasque et plan vasque
    "Plan simple vasque": f"{BASE}/plan-simple-vasque/cat_id_0002833.cat{FILTER}",
    "Plan double vasque": f"{BASE}/plan-double-vasque/cat_id_0002834.cat{FILTER}",
    "Plan vasque lave-mains": f"{BASE}/plan-vasque-lave-mains/cat_id_0002835.cat{FILTER}",
    "Vasque à poser": f"{BASE}/vasque-a-poser/cat_id_0002836.cat{FILTER}",
    "Vasque à encastrer": f"{BASE}/vasque-a-encastrer/cat_id_0002837.cat{FILTER}",
    "Vasque à suspendre": f"{BASE}/vasque-a-suspendre/cat_id_0003319.cat{FILTER}",
    "Lavabo": f"{BASE}/salle-de-bains-et-wc/lavabo-vasque-et-plan-vasque/lavabo/cat_id_0001303.cat{FILTER}",
    # Douche
    "Receveur de douche": f"{BASE}/salle-de-bains-et-wc/douche/receveur-de-douche/cat_id_3389.cat{FILTER}",
    "Porte de douche": f"{BASE}/salle-de-bains-et-wc/douche/porte-de-douche/cat_id_3384.cat{FILTER}",
    "Paroi de douche à l'italienne": f"{BASE}/paroi-de-douche-a-litalienne/cat_id_0003471.cat{FILTER}",
    "Paroi de douche fixe": f"{BASE}/paroi-de-douche-fixe/cat_id_0003473.cat{FILTER}",
    "Paroi de douche avec porte": f"{BASE}/paroi-de-douche-avec-porte/cat_id_0003474.cat{FILTER}",
    "Cabine de douche": f"{BASE}/salle-de-bains-et-wc/douche/cabine-de-douche/cat_id_3373.cat{FILTER}",
    "Panneau mural de salle de bains": f"{BASE}/salle-de-bains-et-wc/douche/panneau-mural/cat_id_5425.cat{FILTER}",
    "Pommeau de douche, flexible et barre de douche": f"{BASE}/salle-de-bains-et-wc/colonne-et-pommeau-de-douche/douchette-flexible-et-barre-de-douche/cat_id_3383.cat{FILTER}",
    "Niche de salle de bains": f"{BASE}/niche-de-salle-de-bains/cat_id_0005710.cat{FILTER}",
    "Accessoire de douche": f"{BASE}/salle-de-bains-et-wc/douche/accessoire-de-douche/cat_id_3372.cat{FILTER}",
    # Colonne de douche
    "Colonne de douche thermostatique": f"{BASE}/colonne-de-douche-thermostatique/cat_id_0002653.cat{FILTER}",
    "Colonne de douche hydromassante": f"{BASE}/salle-de-bains-et-wc/colonne-et-pommeau-de-douche/colonne-de-douche-hydromassante/cat_id_3460.cat{FILTER}",
    "Colonne de douche sans robinetterie": f"{BASE}/colonne-de-douche-sans-robinetterie/cat_id_0002655.cat{FILTER}",
    "Colonne de douche mécanique": f"{BASE}/colonne-de-douche-mecanique/cat_id_0002654.cat{FILTER}",
    "Colonne de douche encastrable": f"{BASE}/colonne-de-douche-encastrable/cat_id_0002656.cat{FILTER}",
    # Baignoire
    "Baignoire droite": f"{BASE}/salle-de-bains-et-wc/baignoire/baignoire-droite/cat_id_766.cat{FILTER}",
    "Baignoire balnéo": f"{BASE}/salle-de-bains-et-wc/baignoire/baignoire-balneo/cat_id_3913.cat{FILTER}",
    "Baignoire îlot": f"{BASE}/salle-de-bains-et-wc/baignoire/baignoire-ilot/cat_id_4018.cat{FILTER}",
    "Baignoire d'angle": f"{BASE}/salle-de-bains-et-wc/baignoire/baignoire-d-angle/cat_id_2418.cat{FILTER}",
    "Baignoire asymétrique": f"{BASE}/salle-de-bains-et-wc/baignoire/baignoire-asymetrique/cat_id_0001607.cat{FILTER}",
    "Baignoire douche": f"{BASE}/baignoire-douche/cat_id_0007510.cat{FILTER}",
    "Pare-baignoire": f"{BASE}/salle-de-bains-et-wc/baignoire/pare-baignoire/cat_id_3380.cat{FILTER}",
    "Tablier et habillage de baignoire": f"{BASE}/salle-de-bains-et-wc/baignoire/tablier-et-pied-de-baignoire/cat_id_4358.cat{FILTER}",
    "Colonne de baignoire": f"{BASE}/salle-de-bains-et-wc/baignoire/colonne-de-douche-pour-baignoire/cat_id_0001929.cat{FILTER}",
    # WC et lave-mains
    "WC à poser": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/wc-a-poser/cat_id_1710.cat{FILTER}",
    "WC suspendu": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/wc-suspendu-et-chasse-d-eau/cat_id_3938.cat{FILTER}",
    "WC chimique et broyeur": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/broyeur-et-wc-chimique/cat_id_3935.cat{FILTER}",
    "WC japonais": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/wc-japonais/cat_id_0002042.cat{FILTER}",
    "Abattant WC": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/abattant-et-accessoire-de-wc/abattant-wc/cat_id_3359.cat{FILTER}",
    "Meuble WC": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/abattant-et-accessoire-de-wc/armoire-et-etagere-wc/cat_id_3360.cat{FILTER}",
    "Lave-mains": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/lave-mains/cat_id_1700.cat{FILTER}",
    "Bidet": f"{BASE}/bidet/cat_id_0004521.cat{FILTER}",
    "Urinoir": f"{BASE}/urinoir/cat_id_0004522.cat{FILTER}",
    "Chasse d'eau": f"{BASE}/plomberie/alimentation-en-eau/mecanisme-de-wc/cat_id_2278.cat{FILTER}",
    # Robinet et mitigeur de salle de bains
    "Robinet lavabo et vasque": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/robinet-lavabo-et-vasque/cat_id_3947.cat{FILTER}",
    "Robinet de baignoire": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/robinet-de-baignoire/cat_id_756.cat{FILTER}",
    "Robinet de douche": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/robinet-de-douche/cat_id_3425.cat{FILTER}",
    "Robinet lave-mains": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/robinet-lave-mains/cat_id_5022.cat{FILTER}",
    "Robinet de bidet": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/robinet-de-bidet/cat_id_0001716.cat{FILTER}",
    "Accessoire de robinet": f"{BASE}/salle-de-bains-et-wc/robinet-de-salle-de-bains/accessoire-robinet-salle-de-bains/cat_id_3402.cat{FILTER}",
    # Miroir de salle de bains
    "Miroir lumineux": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/miroir-de-salle-de-bains/miroir-lumineux/cat_id_0001976.cat{FILTER}",
    "Miroir simple": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/miroir-de-salle-de-bains/miroir-simple/cat_id_0001977.cat{FILTER}",
    "Miroir grossissant": f"{BASE}/salle-de-bains-et-wc/meuble-de-salle-de-bains/miroir-de-salle-de-bains/miroir-grossissant/cat_id_0001978.cat{FILTER}",
    "Miroir grossissant lumineux": f"{BASE}/miroir-grossissant-lumineux/cat_id_0004168.cat{FILTER}",
    # Accessoires de salle de bains
    "Étendoir à linge": f"{BASE}/salle-de-bains-et-wc/accessoires-de-salle-de-bains/sechoir-a-linge/cat_id_3354.cat{FILTER}",
    "Accessoire de meuble de salle de bains": f"{BASE}/accessoire-de-meuble-de-salle-de-bains/cat_id_0003262.cat{FILTER}",
    "Accessoire de baignoire": f"{BASE}/salle-de-bains-et-wc/baignoire/accessoire-de-baignoire/cat_id_774.cat{FILTER}",
    "Accessoire WC": f"{BASE}/salle-de-bains-et-wc/wc-et-lave-mains/abattant-et-accessoire-de-wc/cat_id_3358.cat{FILTER}",
    # Salle de bains PMR
    "Cabine de douche PMR": f"{BASE}/salle-de-bains-et-wc/accessibilite-et-securite-de-la-salle-de-bains/ensemble-de-douche-pmr/cat_id_0001530.cat{FILTER}",
    "Baignoire à porte": f"{BASE}/baignoire-a-porte/cat_id_0006280.cat{FILTER}",
    "WC PMR": f"{BASE}/wc-pmr/cat_id_0003487.cat{FILTER}",
    "Barre d'appui": f"{BASE}/salle-de-bains-et-wc/accessibilite-et-securite-de-la-salle-de-bains/barre-dappui/cat_id_0001528.cat{FILTER}",
    "Siège de douche": f"{BASE}/salle-de-bains-et-wc/accessibilite-et-securite-de-la-salle-de-bains/siege-de-douche/cat_id_0001529.cat{FILTER}",
    # Linge de bain
    "Serviette de bain": f"{BASE}/salle-de-bains-et-wc/accessoires-de-salle-de-bains/serviette-de-bain/cat_id_0001326.cat{FILTER}",
    "Serviette de toilette": f"{BASE}/serviette-de-toilette/cat_id_0006666.cat{FILTER}",
    "Peignoir de bain": f"{BASE}/peignoir-de-bain/cat_id_0006664.cat{FILTER}",
    "Gant de toilette": f"{BASE}/gant-de-toilette/cat_id_0006665.cat{FILTER}",
    # Sèche-serviettes
    "Sèche-serviettes électrique": f"{BASE}/chauffage-climatisation-et-ventilation/seche-serviettes/seche-serviettes-electrique/cat_id_3458.cat{FILTER}",
    "Sèche-serviettes soufflant": f"{BASE}/seche-serviettes-soufflant/cat_id_0003364.cat{FILTER}",
    "Sèche-serviettes eau chaude": f"{BASE}/chauffage-climatisation-et-ventilation/seche-serviettes/seche-serviettes-eau-chaude/cat_id_985.cat{FILTER}",
    "Sèche-serviettes mixte": f"{BASE}/seche-serviettes-mixte/cat_id_0003363.cat{FILTER}",
    # Buanderie
    "Rangement buanderie": f"{BASE}/rangement-buanderie/cat_id_0002859.cat{FILTER}",
    "Meuble buanderie": f"{BASE}/meuble-buanderie/cat_id_0002860.cat{FILTER}",
    "Plan de travail buanderie": f"{BASE}/plan-de-travail-buanderie/cat_id_0002867.cat{FILTER}",
    "Évier et robinet de buanderie": f"{BASE}/evier-et-robinet-de-buanderie/cat_id_0002864.cat{FILTER}",
    "Accessoire buanderie": f"{BASE}/accessoire-buanderie/cat_id_0002868.cat{FILTER}",
}

MAX_PAGES = 50
DELAY_LISTING = 0.5
DELAY_DETAIL = 0.5

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(SCRIPT_DIR, "data", "products_raw.csv")
LOG_FILE = os.path.join(SCRIPT_DIR, "data", "scraper_log.txt")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept-Language": "fr-FR,fr;q=0.9",
    "Accept": "text/html,application/xhtml+xml",
}

FIELDNAMES = [
    "product_name", "reference", "price", "original_price", "is_promo",
    "category", "rating", "reviews",
    "marque", "gamme", "type_article", "matiere", "couleur", "effet",
    "hauteur", "largeur", "profondeur",
    "garantie", "assemblage", "inclus", "lieu_fabrication",
    "reference_produit", "product_description",
    "image_url", "product_url",
    "all_specs",
    "style", "installation_difficulty",
    "description_vendeur", "compatible_products", "typical_customer_profile",
]


# ============================================================
# HELPERS
# ============================================================

def clean_text(text):
    if not text:
        return ""
    return " ".join(text.strip().split())

def extract_reference(url):
    match = re.search(r"/(\d+)_CAFR\.prd", url)
    return match.group(1) if match else ""

def safe_request(url, retries=2):
    for attempt in range(retries + 1):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=20)
            resp.raise_for_status()
            return resp
        except requests.RequestException:
            if attempt < retries:
                time.sleep(2)
            else:
                return None

def get_page_url(base_url, page_num):
    if page_num <= 1:
        return base_url
    sep = "&" if "?" in base_url else "?"
    return f"{base_url}{sep}page={page_num}"

def log(msg):
    print(msg)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{msg}\n")
    except Exception:
        pass


# ============================================================
# PRICE PARSING
# ============================================================

def parse_listing_prices(link_text):
    text = link_text.replace("\xa0", " ")
    text = re.sub(r"Dont\s+[\d\s,]+\s*€[^€]*", "", text)
    text = re.sub(r"Payez\s+en\s+.*?€[^€]*", "", text)
    text = re.sub(r"Vous\s+économisez\s+[\d\s,]+\s*€", "", text)
    text = re.sub(r"Frais\s+de\s+livraison\s+inclus[^€]*", "", text)

    prices = re.findall(r"([\d\s]+[,]\d{2})\s*€", text)
    all_prices = []
    for p in prices:
        try:
            val = float(p.replace(" ", "").replace(",", "."))
            if val > 0:
                all_prices.append(val)
        except ValueError:
            continue

    current_price = None
    original_price = None
    is_promo = "Promotion" in link_text

    if len(all_prices) >= 2:
        original_price = all_prices[0]
        current_price = all_prices[1]
        is_promo = True
    elif len(all_prices) == 1:
        current_price = all_prices[0]

    return current_price, original_price, is_promo

def extract_price_from_jsonld(soup):
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string)
            if isinstance(data, list):
                for item in data:
                    if item.get("@type") == "Product":
                        data = item
                        break
                else:
                    continue
            if data.get("@type") != "Product":
                continue
            offers = data.get("offers", {})
            if isinstance(offers, list):
                offers = offers[0] if offers else {}
            price = None
            if "price" in offers:
                try:
                    price = float(offers["price"])
                except (ValueError, TypeError):
                    pass
            if price is None and "lowPrice" in offers:
                try:
                    price = float(offers["lowPrice"])
                except (ValueError, TypeError):
                    pass
            return price
        except (json.JSONDecodeError, TypeError, KeyError):
            continue
    return None


# ============================================================
# PRODUCT DETAIL PAGE
# ============================================================

def scrape_product_detail(product_url):
    try:
        resp = safe_request(product_url)
        if not resp:
            return {}
        soup = BeautifulSoup(resp.text, "html.parser")

        jsonld_price = extract_price_from_jsonld(soup)

        spec_pairs = {}
        for table in soup.find_all("table"):
            for row in table.find_all("tr"):
                th = row.find("th")
                td = row.find("td")
                if th and td:
                    key = clean_text(th.get_text())
                    val = clean_text(td.get_text())
                    if key and val:
                        spec_pairs[key] = val
        for dl in soup.find_all("dl"):
            dts = dl.find_all("dt")
            dds = dl.find_all("dd")
            for dt, dd in zip(dts, dds):
                key = clean_text(dt.get_text())
                val = clean_text(dd.get_text())
                if key and val:
                    spec_pairs[key] = val

        details = {
            "detail_price": jsonld_price,
            "marque": spec_pairs.get("Marque", ""),
            "gamme": spec_pairs.get("Gamme", ""),
            "matiere": spec_pairs.get("Matière", ""),
            "couleur": spec_pairs.get("Couleur", ""),
            "hauteur": spec_pairs.get("Hauteur (cm)", spec_pairs.get("Hauteur", "")),
            "largeur": spec_pairs.get("Largeur (cm)", spec_pairs.get("Largeur", "")),
            "profondeur": spec_pairs.get("Profondeur (cm)", spec_pairs.get("Profondeur", "")),
            "type_article": spec_pairs.get("Type d'article", spec_pairs.get("Type de produit", "")),
            "garantie": spec_pairs.get("Garantie fabricant", spec_pairs.get("Garantie", "")),
            "assemblage": spec_pairs.get("Assemblage requis", ""),
            "inclus": spec_pairs.get("Inclus", ""),
            "effet": spec_pairs.get("Effet", ""),
            "reference_produit": spec_pairs.get("Référence produit", ""),
            "lieu_fabrication": spec_pairs.get("Lieu de fabrication", ""),
            "all_specs": json.dumps(spec_pairs, ensure_ascii=False) if spec_pairs else "",
        }

        desc_parts = []
        for heading in soup.find_all(["h2", "h3"]):
            ht = clean_text(heading.get_text())
            if any(kw in ht for kw in ["Informations sur le produit", "Caractéristiques et avantages", "Description"]):
                sib = heading.find_next_sibling()
                while sib and sib.name not in ["h2", "h3"]:
                    text = clean_text(sib.get_text())
                    if text and len(text) > 10:
                        desc_parts.append(text)
                    sib = sib.find_next_sibling()
        details["product_description"] = " | ".join(desc_parts[:10]) if desc_parts else ""
        return details
    except Exception:
        return {}


# ============================================================
# CATEGORY LISTING
# ============================================================

def scrape_listing_page(soup):
    products = []
    product_links = soup.find_all("a", href=re.compile(r"/[\w-]+/\d+_CAFR\.prd"))
    seen_refs = set()
    for link in product_links:
        try:
            href = link.get("href", "")
            ref = extract_reference(href)
            if not ref or ref in seen_refs:
                continue
            seen_refs.add(ref)
            if "/mkp/" in href:
                continue

            name_text = ""
            name_candidates = []
            for child in link.descendants:
                if hasattr(child, "string") and child.string:
                    t = clean_text(child.string)
                    if len(t) > 15 and not any(s in t for s in [
                        "€", "étoile", "avis", "Vendu", "Vous économisez",
                        "Promotion", "Nouveau", "Sponsorisé", "Qualité prix",
                        "Prix valable", "Livraison", "Dont ", "Payez en",
                        "Frais de", "eco-participation", "Indisponible",
                        "Quantité limitée", "Profitez", "Découvrez"
                    ]):
                        name_candidates.append(t)
            if name_candidates:
                name_text = max(name_candidates, key=len)
            else:
                img = link.find("img")
                if img:
                    name_text = clean_text(img.get("alt", ""))
            if not name_text:
                continue

            link_text = link.get_text()
            current_price, original_price, is_promo = parse_listing_prices(link_text)

            rating = ""
            rm = re.search(r"([\d,.]+)\s*étoiles?\s*sur\s*5", link_text)
            if rm:
                rating = rm.group(1).replace(",", ".")
            reviews = ""
            rvm = re.search(r"\((\d+)\)", link_text)
            if rvm:
                reviews = rvm.group(1)

            image_url = ""
            img = link.find("img")
            if img:
                image_url = img.get("src", "") or img.get("data-src", "")

            product_url = href if href.startswith("http") else f"https://www.castorama.fr{href}"

            products.append({
                "product_name": name_text,
                "reference": ref,
                "price": current_price,
                "original_price": original_price,
                "is_promo": is_promo,
                "rating": rating,
                "reviews": reviews,
                "image_url": image_url,
                "product_url": product_url,
            })
        except Exception:
            continue
    return products


def scrape_category_all_pages(category_name, base_url):
    try:
        log(f"\n  [{category_name}]")
        resp = safe_request(base_url)
        if not resp:
            log(f"    SKIPPED — could not fetch listing page")
            return []

        soup = BeautifulSoup(resp.text, "html.parser")
        all_products = scrape_listing_page(soup)
        log(f"    Page 1: {len(all_products)} products")

        seen_refs = set(p["reference"] for p in all_products)
        page = 2
        while page <= MAX_PAGES:
            time.sleep(DELAY_LISTING)
            page_url = get_page_url(base_url, page)
            resp = safe_request(page_url)
            if not resp:
                log(f"    Page {page}: FAILED — stopping")
                break
            soup = BeautifulSoup(resp.text, "html.parser")
            page_products = scrape_listing_page(soup)
            if len(page_products) < 3:
                log(f"    Page {page}: {len(page_products)} products — end reached")
                break
            new_products = [p for p in page_products if p["reference"] not in seen_refs]
            if len(new_products) < 3:
                log(f"    Page {page}: {len(new_products)} new out of {len(page_products)} — end reached (duplicates)")
                break
            for p in new_products:
                seen_refs.add(p["reference"])
            all_products.extend(new_products)
            log(f"    Page {page}: {len(new_products)} new products")
            page += 1

        for p in all_products:
            p["category"] = category_name
        log(f"    TOTAL: {len(all_products)}")
        return all_products
    except Exception as e:
        log(f"    CATEGORY ERROR: {e} — skipping")
        return []


# ============================================================
# CSV
# ============================================================

def save_csv(products, filepath):
    try:
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES, quoting=csv.QUOTE_ALL, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(products)
    except Exception as e:
        log(f"  CSV SAVE ERROR: {e}")


# ============================================================
# MAIN
# ============================================================

def main():
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write(f"Scraper started: {datetime.now().isoformat()}\n")

    total_categories = len(CATEGORY_URLS)
    all_products = []
    failed_categories = []

    log(f"\n{'='*60}")
    log(f"  Castorama Full Bathroom Catalog Scraper v5")
    log(f"  Categories: {total_categories}")
    log(f"  Mode: sequential (no threading)")
    log(f"  Delays: listing={DELAY_LISTING}s, detail={DELAY_DETAIL}s")
    log(f"{'='*60}")

    # ── STEP 1: Listing pages ──
    log(f"\n  STEP 1/2: Scraping listing pages...")

    for i, (name, url) in enumerate(CATEGORY_URLS.items(), 1):
        log(f"\n[Category {i}/{total_categories}]")
        products = scrape_category_all_pages(name, url)
        if not products:
            failed_categories.append(name)
        all_products.extend(products)

    # Dedup
    seen = set()
    unique = []
    for p in all_products:
        if p["reference"] not in seen:
            seen.add(p["reference"])
            unique.append(p)

    log(f"\n{'='*60}")
    log(f"  Listings complete!")
    log(f"  Raw: {len(all_products)} | Unique: {len(unique)}")
    log(f"  Failed categories: {len(failed_categories)}")
    for fc in failed_categories:
        log(f"    - {fc}")
    log(f"{'='*60}")

    save_csv(unique, OUTPUT_FILE)
    log(f"  Intermediate save done.")

    # ── STEP 2: Detail pages (sequential) ──
    est = len(unique) * (DELAY_DETAIL + 0.5) / 60
    log(f"\n  STEP 2/2: Fetching details ({len(unique)} products, ~{est:.0f} min)")

    failed_details = 0
    for i, product in enumerate(unique):
        short = product["product_name"][:50]
        print(f"  [{i+1}/{len(unique)}] {short}...", end="", flush=True)

        details = scrape_product_detail(product["product_url"])
        if details:
            detail_price = details.pop("detail_price", None)
            if detail_price is not None:
                product["price"] = detail_price
            product.update(details)
            print(" OK")
        else:
            failed_details += 1
            print(" FAILED")

        time.sleep(DELAY_DETAIL)

        if (i + 1) % 50 == 0:
            save_csv(unique, OUTPUT_FILE)
            log(f"  >> Saved progress ({i+1}/{len(unique)}) <<")

    save_csv(unique, OUTPUT_FILE)

    # Summary
    prices = [p["price"] for p in unique if p.get("price") is not None]
    log(f"\n{'='*60}")
    log(f"  DONE!")
    log(f"  Products: {len(unique)}")
    log(f"  With price: {len(prices)}")
    if prices:
        log(f"  Price range: {min(prices):.2f}€ - {max(prices):.2f}€")
    log(f"  Failed categories: {len(failed_categories)}")
    log(f"  Failed details: {failed_details}")
    log(f"  Output: {OUTPUT_FILE}")
    log(f"  Finished: {datetime.now().isoformat()}")
    log(f"{'='*60}")


if __name__ == "__main__":
    main()
