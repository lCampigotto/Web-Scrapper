import time
from datetime import datetime, timezone, timedelta

from playwright.sync_api import sync_playwright


url = 'https://www.kabum.com.br/produto/475647/placa-de-video-rx-7600-gaming-oc-8g-amd-radeon-gigabyte-8gb-gddr6-128bits-rgb-gv-r76gaming-oc-8gd'

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=True)
    pagina = navegador.new_page()
    resposta = pagina.goto(url)
    time.sleep(3)
    preco_elemento = pagina.locator('h4.text-secondary-500').first
    preco_bruto = preco_elemento.inner_text()

def salvar_valor(parametro):
    with open(parametro, 'a', encoding='utf-8') as arquivo:
        fuso_ro = timezone(timedelta(hours=-4))
        data_hora = datetime.now(fuso_ro)
        mostrar = data_hora.strftime("%d/%m/%Y, %H:%M")
        arquivo.write(f"{preco_bruto},{mostrar}\n")

salvar_valor("Preços.csv")