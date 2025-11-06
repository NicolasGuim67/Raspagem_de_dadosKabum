from time import sleep
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
import pandas as pd


options = Options()
options.add_experimental_option('detach',True)

driver = Chrome(options=options)
driver.get('https://www.kabum.com.br/computadores/pc')


dados = {
    "produto": [],
    "preco": [],
    "desconto": [],
}


elementos =driver.find_elements('css selector','#listing > div.sc-bqyKOL.sc-1edb36ab-1.dmLEtt.cdfLWB > div > div > div.sc-hBEYId.ftaUnP > div > main > div > article')

urls = [elemento.get_attribute('href') for elemento in elementos]
print(urls)

for url in urls[:10]:
    driver.get(url)
    sleep(1)

