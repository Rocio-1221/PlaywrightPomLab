Feature: Agregar artículo al carrito
 
    Scenario: Agregar Bronze sandals desde el catálogo al carrito
      Given que estoy en el catálogo de productos
      When hago clic en el producto "Bronze sandals"
      And agrego el producto al carrito
      Then el producto "Bronze sandals" debe aparecer en el carrito