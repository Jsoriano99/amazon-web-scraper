# io_utils.py

import codecs
import csv
from typing import List

from scraper_core import Product

def read_urls_from_file(path: str) -> List[str]:
    """
    Lee un archivo de texto con URLs (una por línea) y devuelve una lista de strings.

    - Espera UTF-8. También acepta UTF-16 si el archivo empieza por su marca (BOM),
      como lo guardan algunos programas de Windows.
    - Ignora líneas vacías.
    """
    with open(path, "rb") as f:
        raw = f.read()

    is_utf16 = raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE))
    text = raw.decode("utf-16" if is_utf16 else "utf-8-sig")

    return [line.strip() for line in text.splitlines() if line.strip()]


def save_products_to_csv(products: List[Product], path: str) -> None:
    """Guarda una lista de Product en CSV."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["product_url", "title", "price"])

        # escribe una fila por producto
        for p in products:
            writer.writerow([p.product_url, p.title, p.price])
