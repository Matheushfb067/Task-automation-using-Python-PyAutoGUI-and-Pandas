# PASSO A PASSO DO PROGRAMA: 
# Passo 1: Entrar no sistema da empresa 
# Passo 2: Fazer login
# Passo 3: Abrir base de dados 
# Passo 4: Cadastrar um produto
# Passo 5: Repetir passo 4 até os produtos acabarem

# Bibliotecas: 
# pyautogui

import pyautogui
import pandas
import time


pyautogui.PAUSE = 0.7 # gera um delay de um segundo entre a execução de cada comando para não travar o código
time.sleep(2) # tempo para o usuario posicionar o mouse

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" # variavel que contem o link do site
email = "mateus@gmail.cmateus@gmail.com om"
senha = "123456"
# Passo 1: Entrar no sistema da empresa 

#abrir o terminal
pyautogui.hotkey('ctrl', 'alt', 't') # atalho para abrir o terminal linux
time.sleep(2)

# abrir o navegador
pyautogui.write('google-chrome') # comando para abrir o google chrome
pyautogui.press('enter')
time.sleep(6) # tempo para o navegador abrir

# Abertura de nova aba no navegador
pyautogui.hotkey('ctrl', 't') 
time.sleep(1)

# foca a barra de endereço
pyautogui.hotkey('ctrl', 'l') 
time.sleep(2)

# acessar o sistema da empresa - link: https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.write(link)
pyautogui.press('enter')
# fazer uma pausa maior para o site carregar totalmente 
pyautogui.sleep(6)

# Passo 2: Fazer login

# clicar no campo de email
pyautogui.click(x=724, y=479) # coordenadas do campo de email
pyautogui.write(email)
# clicar no campo de senha
pyautogui.press('tab') # passa para o proximo campo!
pyautogui.write(senha)
#clicar no botão de login
pyautogui.press('tab') # passa para o botão!
pyautogui.press('enter')
# fazer uma pausa maior para o site carregar totalmente 
pyautogui.sleep(4)

# Passo 3: Abrir base de dados (importar o arquivo produtos.csv)
# pip install pandas openpyxl
tabela = pandas.read_csv('produtos.csv') # ler a tabela de produtos
print(tabela)


# Passo 5: Repetir passo 4 até os produtos acabarem
# tabela.index é a linha da tabela para percorrer todas as linhas
for linha in tabela.index:
    # Passo 4: Cadastrar um produto
    # clicar no campo código do produto - rastrear a posição com o aux.py
    pyautogui.click(x=775, y=352)

    #campo código
    codigo = str(tabela.loc[linha, "codigo"]) # loc = localizar uma informação na tabela
    pyautogui.write(codigo)
    pyautogui.press('tab')

    # campo marca: 
    marca = str(tabela.loc[linha, "marca"]) # str = converter para string
    pyautogui.write(marca)
    pyautogui.press('tab')

    # campo tipo: 
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press('tab')

    # campo categoria: 
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press('tab')

    # campo preço: 
    preço = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preço)
    pyautogui.press('tab')

    # campo custo: 
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press('tab')

    # campo obs: 
    obs = str(tabela.loc[linha, "obs"])
    if obs != 'nan': 
        pyautogui.write(obs)
    pyautogui.press('tab') # ir para o botão enviar

    pyautogui.press('enter')

    # voltar para o inicio da tela
    pyautogui.scroll(5000)