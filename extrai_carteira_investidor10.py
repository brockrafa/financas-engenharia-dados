from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd
from tkinter import messagebox
import undetected_chromedriver as uc

from selenium.common.exceptions import NoSuchElementException

# Configuração do driver
options = uc.ChromeOptions()
service = Service(ChromeDriverManager().install())
driver = uc.Chrome(service=service, options=options)
driver.maximize_window()
# Acessar um site
url = "https://investidor10.com.br/gerenciador-de-carteiras/"
pessoa = 'rafael'

driver.get(url)

btn_carteiras = driver.find_element(By.XPATH, '/html/body/div[4]/header/div[1]/div/nav/ul/li[9]/a')
btn_carteiras.click()

time.sleep(2)

input_email = driver.find_element(By.XPATH, '//*[@id="modal-sign"]/div/div[1]/form[1]/div[1]/input')
input_senha = driver.find_element(By.XPATH, '//*[@id="modal-sign"]/div/div[1]/form[1]/div[2]/input')

resposta = messagebox.askquestion('Login Automatico','Deseja fazer o login de forma automatica? ')
if resposta == 'yes':
    input_email.send_keys("rafaelsuporte99@hotmail.com")
    input_senha.send_keys("2403R@fa")
    time.sleep(2)
    btn_entrar = driver.find_element(By.XPATH, '//*[@id="modal-sign"]/div/div[1]/form[1]/div[3]/input')
    btn_entrar.click()
    time.sleep(5)
else:
   messagebox.askquestion('Login Manual','Feche essa janela apenas depois que fizer o login. ')

aba_lancamentos = driver.find_element(By.XPATH, '/html/body/nav/div[2]/div/div[1]/a[7]').click()

time.sleep(5)

thead  = driver.find_element(By.TAG_NAME,'thead')
cabecalho = thead.find_elements(By.TAG_NAME, 'tr')
cab = []

for linha in cabecalho:
    colunas = linha.find_elements(By.TAG_NAME, 'th')
    cab.append([coluna.text for coluna in colunas])

paginas = driver.find_element(By.CLASS_NAME,'p-paginator')
ultima_pagina = int(driver.find_element(By.CLASS_NAME, "p-paginator-page-end").text)

pagina_atual = 1
dados = []
while True:
    tbody = driver.find_element(By.TAG_NAME,'tbody')
    linhas = tbody.find_elements(By.TAG_NAME, 'tr')
 
    for linha in linhas:
        colunas = linha.find_elements(By.TAG_NAME, 'td')
        dados.append([coluna.text for coluna in colunas])

    btn_proximo = driver.find_element(By.CLASS_NAME,'p-paginator-next')
    if btn_proximo.is_displayed():
        btn_proximo.click()
        time.sleep(3)
    else:
        break

df = pd.DataFrame(dados, columns=cab[0])

driver.quit()
df.to_parquet(f"./raw/dados_brutos_{pessoa}.parquet",compression='gzip')