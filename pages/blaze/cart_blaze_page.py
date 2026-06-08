"""
Page Object para la página del carrito en sauce-demo.myshopify.com.
"""
import allure
from .base_blaze_page import BasePage


class CartPage(BasePage):
    """
    Representa la página del carrito de compras.
    URL: https://www.demoblaze.com/cart.html
    """

    # ── Selectores ──────────────────────────────────────────────────────────
    CART_URL = "https://www.demoblaze.com/cart.html"
    PRODUCT_TITLE = "h4.card-title a.hrefch"
    PRODUCT_LINK = "a[href='prod.html?idp_=12']"
    PLACE_ORDER_BUTTON = "button[data-target='#orderModal']"
    NAME_INPUT = "#name"
    COUNTRY_INPUT = "#country"
    CITY_INPUT = "#city"
    CARD_INPUT = "#card"
    MONTH_INPUT = "#month"
    YEAR_INPUT = "#year"
    PURCHASE_BUTTON = "button[onclick='purchaseOrder()']"
    SUCCESS_MARK = ".sweet-alert h2"  # Texto "Thank you for your purchase!"
    CONFIRM_BUTTON = ".confirm"

    def __init__(self, page):
        super().__init__(page)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def open(self):
        """Navega a la página del carrito."""
        with allure.step("Abrir la página del carrito"):
            # Si el botón del carrito está en el header, puedes hacerle clic:
            # self.page.locator("#cartur").click()
            # O si navegas por URL:
            self.page.goto("https://www.demoblaze.com/cart.html")
            # 🔥 CORRECCIÓN: Espera la URL del carrito en lugar de networkidle
            self.page.wait_for_url("**/cart.html", timeout=10000)
            # Opcional: Espera a que la tabla o el botón de compra sea visible
            self.page.wait_for_selector("button.btn-success", timeout=5000)

    def get_cart_item_names(self) -> list[str]:
        """Retorna una lista con los nombres de todos los artículos en el carrito."""
        with allure.step("Obtener nombres de artículos en el carrito"):
            # Esperar a que el elemento esté en el DOM (puede estar oculto por CSS del drawer)
            self.page.wait_for_selector(self.CART_ITEM_TITLE, state="attached", timeout=10000)
            items = self.page.locator(self.CART_ITEM_TITLE).all()
            names = [item.inner_text().strip() for item in items]
            allure.attach(
                "\n".join(names) if names else "(carrito vacío)",
                name="Artículos en el carrito",
                attachment_type=allure.attachment_type.TEXT,
            )
            return names

    def is_product_in_cart(self, product_name: str) -> bool:
        """
        Verifica si un producto específico está en la tabla del carrito.
        Espera dinámicamente a que el texto aparezca para evitar falsos negativos.
        """
        with allure.step(f"Verificar que '{product_name}' está en el carrito"):
            try:
                # ⏳ ESTRATEGIA ROBUSTA: Espera a que la tabla contenga el nombre del producto
                # Usamos un selector de tipo texto dentro de la zona de la tabla
                locator_producto = self.page.locator(f"#tbodyid >> text={product_name}")
                
                # Le damos hasta 7 segundos para que el servidor pinte el producto en la tabla
                locator_producto.wait_for(state="visible", timeout=7000)
                
                found = True
                allure.attach(
                    f"Buscando: '{product_name}'\nResultado: ✅ Encontrado con éxito",
                    name="Resultado de verificación",
                    attachment_type=allure.attachment_type.TEXT,
                )
                self.take_screenshot("Carrito con producto")
                return found
                
            except Exception as e:
                # Si lanza timeout es porque el artículo de verdad nunca apareció
                self.take_screenshot("Carrito — producto NO encontrado")
                allure.attach(
                    f"No se encontró el producto '{product_name}' tras esperar el renderizado.\nError: {str(e)}",
                    name="Error en verificación",
                    attachment_type=allure.attachment_type.TEXT,
                )
                return False

    def checkout_product(self, name, country, city, card, month, year):
        """Hace clic en Place Order y llena el formulario de compra."""
        with allure.step("Iniciar proceso de pago (Checkout)"):
            # Clic en el botón "Place Order" para abrir el modal
            self.page.locator(self.PLACE_ORDER_BUTTON).click()
            self.page.wait_for_selector(self.NAME_INPUT, state="visible")
            
            # Rellenar el formulario
            self.page.locator(self.NAME_INPUT).fill(name)
            self.page.locator(self.COUNTRY_INPUT).fill(country)
            self.page.locator(self.CITY_INPUT).fill(city)
            self.page.locator(self.CARD_INPUT).fill(card)
            self.page.locator(self.MONTH_INPUT).fill(month)
            self.page.locator(self.YEAR_INPUT).fill(year)
            
            self.take_screenshot("Formulario de compra lleno")
            
            # Clic en Purchase
            self.page.locator(self.PURCHASE_BUTTON).click()

    def get_confirmation_message(self) -> str:
        """Obtiene el texto de confirmación de la SweetAlert."""
        with allure.step("Obtener mensaje de éxito de la compra"):
            self.page.wait_for_selector(self.SUCCESS_MARK, timeout=5000)
            return self.page.locator(self.SUCCESS_MARK).inner_text().strip()