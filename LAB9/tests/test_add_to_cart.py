from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_add_first_search_result_to_cart(login_driver):  # используем фикстуру login_driver
    driver = login_driver  # Selenium WebDriver

    home = HomePage(driver)
    home.open()
    home.search("computer")

    sp = SearchPage(driver)
    sp.open_first_result()

    pp = ProductPage(driver)
    product_name = pp.get_product_name().strip()
    pp.add_to_cart()
    msg = pp.get_add_to_cart_message()

    assert "added to your shopping cart" in (msg or ""), \
        f"Ожидалось сообщение об успешном добавлении, получили: {msg}"

    cart = CartPage(driver)
    cart.open()

    # Проверка корзины
    count = cart.get_cart_items_count()
    print("Товаров в корзине:", count)
    assert count > 0, "Корзина пуста!"

    # Проверка имени первого товара
    item_name = cart.get_first_item_name()
    print("Первый товар в корзине:", item_name)
    assert product_name in item_name, \
        f"Ожидалось наличие товара '{product_name}', получили '{item_name}'"
