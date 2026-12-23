"""Tests con páginas de ejemplo locales: no se conectan a Amazon."""

import csv

import pytest
from playwright.sync_api import sync_playwright

from io_utils import read_urls_from_file, save_products_to_csv
from scraper_core import Product, get_product_details


@pytest.fixture(scope="module")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser.new_page()
        browser.close()


def write_html(tmp_path, body):
    path = tmp_path / "producto.html"
    path.write_text(f'<meta charset="utf-8">{body}', encoding="utf-8")
    return path.as_uri()


def test_extrae_titulo_y_precio(page, tmp_path):
    url = write_html(
        tmp_path,
        '<span id="productTitle"> Cargador 65W </span><span class="a-offscreen">39,99€</span>',
    )
    assert get_product_details(page, url) == Product(url, "Cargador 65W", "39,99€")


def test_producto_sin_precio(page, tmp_path):
    url = write_html(tmp_path, '<span id="productTitle">Agotado</span>')
    assert get_product_details(page, url).price == "N/A"


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig", "utf-16"])
def test_lee_urls_en_varias_codificaciones(tmp_path, encoding):
    path = tmp_path / "urls.txt"
    path.write_text("https://a.es/dp/1\n\n  https://a.es/dp/22 \n", encoding=encoding)
    assert read_urls_from_file(str(path)) == ["https://a.es/dp/1", "https://a.es/dp/22"]


def test_guarda_csv(tmp_path):
    path = tmp_path / "products.csv"
    save_products_to_csv([Product("https://a.es/dp/1", "Té, verde", "3,50€")], str(path))
    with open(path, encoding="utf-8", newline="") as f:
        assert list(csv.reader(f)) == [
            ["product_url", "title", "price"],
            ["https://a.es/dp/1", "Té, verde", "3,50€"],
        ]
