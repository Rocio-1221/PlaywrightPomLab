"""
Step definitions para la feature: Agregar artículo al carrito y finalizar compra.
Usa pytest-bdd para mapear los pasos Gherkin a código Python.
Incluye decoradores Allure para enriquecer el reporte.
"""
import allure
import pytest
from pytest_bdd import scenario, given, when, then, parsers

from pages.blaze.product_blaze_page import ProductPage
from pages.blaze.cart_blaze_page import CartPage

# Constante para la ruta del archivo feature
FEATURE_PATH = "../features/blaze/agregar_carrito.feature"

# ── Casos de Prueba (Escenarios Vinculados con Allure) ─────────────────────────

@allure.feature("Catálogo de productos")
@allure.story("Verificar información del producto")
@allure.severity(allure.severity_level.NORMAL)
@scenario(FEATURE_PATH, "Verificar título y precio del producto")
def test_verificar_titulo_y_precio():
    """Vínculo para el escenario de verificación de metadatos de producto."""
    pass


@allure.feature("Carrito de compras")
@allure.story("Agregar producto al carrito")
@allure.severity(allure.severity_level.CRITICAL)
@scenario(FEATURE_PATH, "Agregar un artículo al carrito y verificarlo")
def test_agregar_articulo_y_verificar():
    """Vínculo para el escenario básico de adición al carrito."""
    pass

@allure.feature("Carrito de compras")
@allure.story("Finalizar la compra de un producto")
@allure.severity(allure.severity_level.CRITICAL)
@scenario(FEATURE_PATH, "Finalizar la compra de un producto con éxito")
def test_finalizar_compra_checkout():
    """Vínculo para el nuevo escenario de checkout."""
    pass

# ── Background Step ───────────────────────────────────────────────────────────

@given(parsers.parse('que estoy en la página del producto "{product_name}"'))
def navigate_to_product(product_page: ProductPage, product_name: str):
    """Navega a la página del producto indicado."""
    with allure.step(f"Abrir la página del producto '{product_name}'"):
        product_page.open()


# ── Reutilización de Pasos Compartidos (Steps Limpios sin Allure arriba) ───────

@then(parsers.parse('el título del producto debe ser "{expected_title}"'))
def verify_product_title(product_page: ProductPage, expected_title: str):
    """Verifica que el título del producto coincida con el esperado."""
    with allure.step(f"Verificar que el título sea '{expected_title}'"):
        actual_title = product_page.get_product_title()
        allure.attach(
            f"Esperado : '{expected_title}'\nObtenido : '{actual_title}'",
            name="Comparación de título",
            attachment_type=allure.attachment_type.TEXT,
        )
        product_page.take_screenshot("Título del producto verificado")
        assert actual_title == expected_title, (
            f"Título esperado: '{expected_title}', pero se encontró: '{actual_title}'"
        )


@then(parsers.parse('el precio del producto debe ser "{expected_price}"'))
def verify_product_price(product_page: ProductPage, expected_price: str):
    """Verifica que el precio del producto coincida con el esperado."""
    with allure.step(f"Verificar que el precio sea '{expected_price}'"):
        actual_price = product_page.get_product_price()
        allure.attach(
            f"Esperado : '{expected_price}'\nObtenido : '{actual_price}'",
            name="Comparación de precio",
            attachment_type=allure.attachment_type.TEXT,
        )
        product_page.take_screenshot("Precio del producto verificado")
        assert actual_price == expected_price, (
            f"Precio esperado: '{expected_price}', pero se encontró: '{actual_price}'"
        )


@when("agrego el producto al carrito")
def add_product_to_cart(product_page: ProductPage):
    """Hace clic en el botón 'Agregar al carrito'."""
    with allure.step("Hacer clic en el botón 'Add to Cart'"):
        product_page.add_to_cart()


@then(parsers.parse('el producto "{product_name}" debe aparecer en el carrito'))
def verify_product_in_cart(product_page: ProductPage, cart_page: CartPage, product_name: str):
    """Navega al carrito usando el menú y verifica que el producto esté presente."""
    with allure.step(f"Verificar que '{product_name}' aparece en el carrito"):
        cart_page.page = product_page.page
        
        # 🔥 En lugar de cart_page.open(), hacemos clic en el botón 'Cart' del menú superior
        cart_page.page.locator("#cartur").click()
        
        assert cart_page.is_product_in_cart(product_name), (
            f"El producto '{product_name}' no se encontró en el carrito."
        )


@when("navego al carrito de compras")
def navigate_to_cart(cart_page: CartPage):
    """Navega a la página del carrito."""
    with allure.step("Navegar a la pantalla del carrito"):
        cart_page.open()


@when(parsers.parse('procedo al pago ingresando los datos "{name}", "{country}", "{city}", "{card}", "{month}", "{year}"'))
def proceed_to_checkout(cart_page: CartPage, name: str, country: str, city: str, card: str, month: str, year: str):
    """Llena el formulario de orden en el carrito."""
    with allure.step(f"Completar formulario de compra para el usuario: {name}"):
        cart_page.checkout_product(name, country, city, card, month, year)


@then(parsers.parse('la compra debe completarse exitosamente mostrando el mensaje "{expected_msg}"'))
def verify_purchase_success(cart_page: CartPage, expected_msg: str):
    """Valida que aparezca el mensaje de éxito de SweetAlert."""
    with allure.step(f"Validar que el mensaje de éxito sea: '{expected_msg}'"):
        actual_msg = cart_page.get_confirmation_message()
        
        assert actual_msg == expected_msg, (
            f"Error en la orden: Se esperaba '{expected_msg}', pero se leyó '{actual_msg}'"
        )