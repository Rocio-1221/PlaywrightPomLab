@blaze
Feature: Agregar artículo al carrito
  Como cliente de Demo Blaze
  Quiero agregar un artículo al carrito
  Para poder comprarlo

  Background:
    Given que estoy en la página del producto "Dell i7 8gb"

  Scenario: Verificar título y precio del producto
    Then el título del producto debe ser "Dell i7 8gb"
    And el precio del producto debe ser "$700 *includes tax"

  Scenario: Agregar un artículo al carrito y verificarlo
    When agrego el producto al carrito
    Then el producto "Dell i7 8gb" debe aparecer en el carrito

  Scenario: Finalizar la compra de un producto con éxito
    Given que estoy en la página del producto "Dell i7 8gb"
    When agrego el producto al carrito
    And navego al carrito de compras
    And procedo al pago ingresando los datos "Rocio", "Colombia", "Fusagasuga", "123456789", "Diciembre", "2026"
    Then la compra debe completarse exitosamente mostrando el mensaje "Thank you for your purchase!"  