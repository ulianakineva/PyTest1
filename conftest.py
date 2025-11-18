# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    """
    Добавляет параметр командной строки для выбора языка интерфейса.
    
    Args:
        parser: Parser для добавления параметров командной строки
    """
    parser.addoption(
        '--language', 
        action='store', 
        default='en',
        help="Choose language: es, fr, ru, etc."
    )


@pytest.fixture(scope="function")
def browser(request):
    """
    Фикстура для инициализации браузера с указанным языком.
    
    Args:
        request: Объект запроса pytest для доступа к параметрам командной строки
        
    Yields:
        webdriver.Chrome: Экземпляр браузера с настроенным языком
    """
    language = request.config.getoption("language")
    
    options = Options()
    options.add_experimental_option('prefs', {'intl.accept_languages': language})
    
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
