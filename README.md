# Automação de Cadastro de Produtos com PyAutoGUI

Projeto de **Automação de Processos (RPA)** desenvolvido em Python durante aulas da **Hashtag Programação**. O objetivo é automatizar o processo de **login em um sistema web e cadastro em massa de produtos** a partir de uma planilha CSV, simulando interações humanas com teclado e mouse.

> Projeto desenvolvido com base nas aulas da Hashtag Programação. Implementação, ajustes de automação e estruturação por **Caio Marques** para fins de estudo e portfólio.

---

## 🎯 Objetivo do Projeto

Automatizar tarefas repetitivas e manuais para:

* Reduzir tempo de cadastro de produtos
* Minimizar erros humanos
* Aumentar a produtividade operacional

O sistema lê uma base de dados em CSV e preenche automaticamente os campos de um formulário web, simulando a navegação de um usuário real.

---

## ⚙️ Solução Desenvolvida

O projeto segue um fluxo de **Robotic Process Automation (RPA)**:

1. Abre o navegador automaticamente
2. Acessa a página de login do sistema
3. Realiza autenticação
4. Lê a base de dados de produtos (CSV)
5. Preenche o formulário campo a campo
6. Submete os dados
7. Repete o processo até o fim da planilha

---

## 🧠 O que eu aprendi com este projeto

* Automação de interfaces gráficas com **PyAutoGUI**
* Leitura e manipulação de dados com **Pandas**
* Sincronização de processos com `time.sleep` e `pyautogui.PAUSE`
* Lógica de repetição baseada em dados de planilhas
* Cuidados com automação em ambientes reais (resolução de tela e posições do mouse)

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **PyAutoGUI** — Automação de mouse e teclado
* **Pandas** — Leitura de arquivos CSV
* **Time** — Controle de tempo e sincronização

---

## 📂 Estrutura do Projeto

```bash
📁 automacao-cadastro-produtos
 ├── main.py
 ├── produtos.csv
 └── README.md
```

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/seu-usuario/automacao-cadastro-produtos.git
cd automacao-cadastro-produtos
```

### 2️⃣ Crie e ative o ambiente virtual

```bash
python -m venv venv

# Windows
venv\\Scripts\\activate

# Linux/Mac
source venv/bin/activate
```

### 3️⃣ Instale as dependências

```bash
pip install pyautogui pandas
```

---

## ⚠️ Configurações Importantes

Este projeto depende da **resolução da tela e posição do mouse**. Antes de rodar:

* Ajuste os valores de `x` e `y` nos comandos `pyautogui.click()`
* Garanta que o navegador esteja no mesmo layout do ambiente de desenvolvimento
* Recomenda-se rodar em modo tela cheia

Para descobrir coordenadas do mouse:

```python
import pyautogui
print(pyautogui.position())
```

---

## 🔄 Fluxo de Funcionamento

```text
Inicia Script
     ↓
Abre Navegador
     ↓
Acessa Sistema Web
     ↓
Realiza Login
     ↓
Lê CSV de Produtos
     ↓
Preenche Formulário
     ↓
Envia Dados
     ↓
Repete até Final
```

---

## 🔮 Melhorias Futuras

* 🌐 Substituir automação visual por **API ou Web Scraping com Selenium/Playwright**
* 🧠 Validar dados antes do envio
* 📊 Criar logs de execução e relatórios
* 🔐 Criptografar credenciais com variáveis de ambiente
* 🐳 Containerizar o projeto com Docker
* 🖥️ Criar interface gráfica para controle da automação

---

## ⭐ Considerações Finais

Este projeto demonstra a aplicação prática de **automação em processos empresariais reais**, mostrando como tarefas manuais podem ser transformadas em fluxos automatizados, eficientes e escaláveis.

Se esse projeto te ajudou ou inspirou, deixa uma ⭐ no repositório — isso fortalece muito meu portfólio! 🚀🔥
