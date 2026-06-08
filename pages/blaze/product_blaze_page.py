"""
Page Object para la página de detalle de producto en demoblaze
"""
import allure
from .base_blaze_page import BasePage


class ProductPage(BasePage):
    """
    Representa la página de detalle de un producto.
    URL base: https://www.demoblaze.com/
    """

    # ── Selectores ──────────────────────────────────────────────────────────
    PRODUCT_TITLE = "h2.name"
    PRODUCT_PRICE = "h3.price-container"
    ADD_TO_CART_BUTTON = "a.btn.btn-success.btn-lg"


    # URL del producto específico
    PRODUCT_URL = "https://www.demoblaze.com/prod.html?idp_=12"

    def __init__(self, page):
        super().__init__(page)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def open(self):
        """Navega directamente a la página del producto Dell i7 8gb."""
        with allure.step(f"Navegar a la página del producto: {self.PRODUCT_URL}"):
            self.navigate_to(self.PRODUCT_URL)
            # 🔥 CORRECCIÓN: Fuerza a Playwright a esperar a que la URL sea la de la Laptop
            self.page.wait_for_url(self.PRODUCT_URL, timeout=10000)
            # Asegura que el selector del título sea visible antes de continuar
            self.wait_for_selector(self.PRODUCT_TITLE)
            self.take_screenshot("Página del producto cargada")

    def get_product_title(self) -> str:
        """Retorna el título del producto visible en la página."""
        with allure.step("Obtener el título del producto"):
            self.wait_for_selector(self.PRODUCT_TITLE)
            title = self.page.locator(self.PRODUCT_TITLE).first.inner_text().strip()
            allure.attach(
                title,
                name="Título obtenido",
                attachment_type=allure.attachment_type.TEXT,
            )
            return title

    def get_product_price(self) -> str:
        """Retorna el precio del producto visible en la página."""
        with allure.step("Obtener el precio del producto"):
            self.wait_for_selector(self.PRODUCT_PRICE)
            price = self.page.locator(self.PRODUCT_PRICE).first.inner_text().strip()
            allure.attach(
                price,
                name="Precio obtenido",
                attachment_type=allure.attachment_type.TEXT,
            )
            return price

    def add_to_cart(self):
        """Hace clic en Add to Cart y maneja la alerta mediante eventos oficiales."""
        with allure.step("Hacer clic en 'Add to Cart'"):
            self.wait_for_selector(self.ADD_TO_CART_BUTTON)
            self.take_screenshot("Antes de agregar al carrito")

            # ✅ Sintaxis oficial y síncrona para capturar el diálogo en Python
            with self.page.expect_event("dialog") as dialog_info:
                self.page.locator(self.ADD_TO_CART_BUTTON).click()
            
            # Recuperamos el diálogo e interactuamos con él
            dialog = dialog_info.value
            print(f"Alerta capturada: {dialog.message}")
            dialog.accept()  # Acepta el cuadro flotante "Product added"

            # ⏳ Pausa de seguridad para que la sesión de DemoBlaze guarde el producto
            self.page.wait_for_timeout(3000)
            self.take_screenshot("Después de agregar al carrito")

    def get_cart_count(self) -> int:
        """Retorna la cantidad de artículos en el carrito (ícono del header)."""
        try:
            self.wait_for_selector(self.CART_COUNT, timeout=5000)
            count_text = self.page.locator(self.CART_COUNT).first.inner_text().strip()
            return int(count_text)
        except Exception:
            return 0
