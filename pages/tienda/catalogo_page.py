"""
Page Object para la página de detalle del catalogo del producto en sauce-demo.myshopify.com.
"""
import allure
from .base_page import BasePage


class CatalogoPage(BasePage):
    """
    Representa la página de detalle de un producto.
    URL base: https://sauce-demo.myshopify.com
    """

    # ── Selectores ──────────────────────────────────────────────────────────
    CATALOGO_PRODUCT_NAME = "a.animated:has(h3:text-is('{name}'))"


    # URL del producto específico
    CATALOGO_URL = "https://sauce-demo.myshopify.com/collections/all"

    def __init__(self, page):
        super().__init__(page)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def open(self):
        """Navega directamente a la página del catálogo de producto."""
        with allure.step(f"Navegar al catalogo: {self.CATALOGO_URL}"):
            self.navigate_to(self.CATALOGO_URL)
            self.page.wait_for_load_state("networkidle")
            self.take_screenshot("Página del catalogo de productos")

    def click_producto(self, producto:str):
        """Hace click en el producto Bronze sandals."""
        with allure.step("Hacer click en el producto del catálogo"):
            selector = self.CATALOGO_PRODUCT_NAME.format(name=producto)
            self.wait_for_selector(selector)
            self.take_screenshot("Imagen producto")
            allure.attach(
                "Link imagen",
                name="Seleccionar producto",
                attachment_type=allure.attachment_type.TEXT,
            )
            self.page.locator(selector).click()
            self.page.wait_for_load_state("networkidle")
            self.take_screenshot("Producto cargado")
