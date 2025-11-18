# test_items.py
import time


def test_add_to_cart_button_presence(browser):
    """
    Проверяет наличие кнопки добавления в корзину на странице товара.
    
    Args:
        browser: Фикстура браузера с настроенным языком интерфейса
    """
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    
    # Задержка для визуальной проверки языка интерфейса
    time.sleep(30)
    
    add_to_cart_button = browser.find_elements_by_css_selector("button.btn-add-to-basket")
    
    assert len(add_to_cart_button) > 0, "Add to cart button is not present on the page"
    assert add_to_cart_button[0].is_displayed(), "Add to cart button is not visible"
