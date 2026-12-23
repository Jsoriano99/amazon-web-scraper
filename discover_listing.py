# discover_listing.py

from typing import List
from urllib.parse import urljoin

from browser_manager import BrowserManager


def extract_product_urls_from_listing(listing_url: str, max_products: int = 50) -> List[str]:
    """Devuelve las URLs de los productos de una página de resultados, sin repetidas."""
    urls = []

    with BrowserManager(headless=False) as page:
        try:
            page.goto(listing_url, timeout=60000)
            page.wait_for_selector("div.s-main-slot", timeout=60000)
        except Exception as e:
            print(f"[ERROR] No se pudo cargar el listado {listing_url}: {e}")
            return []

        # Un bloque por producto
        results = page.locator(
            "div.s-main-slot div[data-asin][data-component-type='s-search-result']"
        )

        for i in range(min(results.count(), max_products)):
            # Enlace principal del producto dentro de su propio bloque
            link = results.nth(i).locator("a.a-link-normal[href*='/dp/']")
            if link.count():
                urls.append(urljoin(listing_url, link.first.get_attribute("href")))

    # Elimina duplicados y mantiene el orden
    return list(dict.fromkeys(urls))


if __name__ == "__main__":
    listing_url = "https://www.amazon.es/s?k=iphone+16"
    urls = extract_product_urls_from_listing(listing_url, max_products=5)

    print("\nPRODUCTOS ENCONTRADOS:")
    for u in urls:
        print(u)
