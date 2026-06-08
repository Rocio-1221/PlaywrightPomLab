"""
Step definitions para la feature: Agregar artículo al carrito.
Usa pytest-bdd para mapear los pasos Gherkin a código Python.
Incluye decoradores Allure para enriquecer el reporte.
"""
import allure
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from pages.tienda.product_page import ProductPage
from pages.tienda.cart_page import CartPage
from pages.tienda.catalogo_page import CatalogoPage

# ── Cargar todos los escenarios del archivo .feature ─────────────────────────
scenarios("../features/catalogo.feature")


# ── Given ────────────────────────────────────────────────────────────────
@allure.feature("Catálogo de productos")
@allure.story("Agregar producto desde el catálogo")
@allure.severity(allure.severity_level.NORMAL)
@given('que estoy en el catálogo de productos')
def navigate_to_catalogo(catalogo_page: CatalogoPage):
    with allure.step("Abrir el catalogo de productos "):
        catalogo_page.open()

@allure.feature("Catálogo de productos")
@allure.story("Agregar producto desde el catálogo")
@allure.severity(allure.severity_level.NORMAL)
@when(parsers.parse('hago clic en el producto "{product}"'))
def click_producto_to_catalogo(catalogo_page: CatalogoPage,product: str):
    with allure.step("Seleccionar producto"):
        catalogo_page.click_producto(product)

@allure.feature("Catálogo de productos")
@allure.story("Agregar producto desde el catálogo")
@allure.severity(allure.severity_level.NORMAL)
@when("agrego el producto al carrito")
def add_catalogo_to_cart(catalogo_page: CatalogoPage):
    """Hace clic en el botón 'Agregar al carrito'."""
    with allure.step("Hacer clic en el botón 'Add to Cart'"):
        product_page = ProductPage(catalogo_page.page)
        product_page.add_to_cart()

@allure.feature("Catálogo de productos")
@allure.story("Agregar producto desde el catálogo")
@allure.severity(allure.severity_level.NORMAL)
@then(parsers.parse('el producto "{product_name}" debe aparecer en el carrito'))
def verify_catalogo_in_cart(catalogo_page: CatalogoPage, product_name: str):
    """Navega al carrito y verifica que el producto esté presente."""
    with allure.step(f"Verificar que '{product_name}' aparece en el carrito"):
        # Compartir la misma instancia de página para preservar la sesión/cookies
        cart_page = CartPage(catalogo_page.page)
        cart_page.open()
        assert cart_page.is_product_in_cart(product_name), (
            f"El producto '{product_name}' no se encontró en el carrito."
        )