import pyautogui
import time 
import pandas

#passo a passo do programa
link = "site para preencher os dados"
pyautogui.PAUSE = 0.5
# passo: 1 Entrar no sistema da empresa 
# abrir o navegador
import pyautogui

pyautogui.press("win")
pyautogui.write("brave")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
# pausa para o site carregar
time.sleep(3)

# passo: 2 Fazer login
#clicar no campo de email
pyautogui.click(x=775, y=375)
pyautogui.write("python123@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.click(x=936, y=523)
time.sleep(3)
# passo: 3 Abrir base de dados 
tabela = pandas.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar um produto
for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=653, y=294)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if obs !="nan":
        pyautogui.write("obs")
    pyautogui.press("tab")
    pyautogui.press("enter")
    
    pyautogui.scroll(5000)
    # Passo 5: Repetir o processo de cadastro até o fim