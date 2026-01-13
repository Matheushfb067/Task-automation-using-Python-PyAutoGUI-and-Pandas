# 🤖 Automação de Cadastro de Produtos com PyAutoGUI

Este projeto realiza uma **automação de cadastro de produtos em um sistema web**, simulando ações humanas como:

- abrir o navegador  
- acessar um site  
- realizar login  
- ler uma base de dados (.csv)  
- preencher formulários automaticamente  

O projeto foi desenvolvido durante o **Intensivo de Python da Hashtag Treinamentos**, originalmente aplicado em **Windows**, e aqui foi **adaptado por mim para funcionar no Linux**, que é meu sistema operacional de uso diário.

---

## 🎯 Objetivo da aplicação

Automatizar o cadastro de centenas de produtos em um sistema web a partir de um arquivo `produtos.csv`, evitando trabalho manual repetitivo.

A automação:

1. Abre o terminal Linux
2. Digita o comando de abertura do navegador
3. Abre o navegador  
4. Acessa o site do sistema  
5. Faz login  
6. Lê a planilha de produtos  
7. Cadastra automaticamente cada item no formulário  

---

## 🧠 Tecnologias utilizadas

- Python 3.12+
- PyAutoGUI
- Pandas
- Google Chrome
- Linux (Xorg)

---

## 🗂 Estrutura do projeto

```text
PYTHON-POWERUP/
│
├── Gabarito/
│   ├── code.py        # Código principal da automação
│   ├── aux.py         # Captura coordenadas do mouse
|   |__ teste.py       # Teste de movimentação do mouse
│
├── produtos.csv      # Base de dados dos produtos
├── venv/              # Ambiente virtual Python
└── README.md
```

---

## ⚙️ Inicialização do ambiente no Linux

Siga os passos abaixo para preparar o ambiente e executar a automação.

### 1️⃣ Criar Ambiente virtual

```bash
python3 -m venv venv
```

### 2️⃣ Ativar o ambiente virtual
```bash
source venv/bin/activate
```

### 3️⃣ Instalar bibliotecas necessárias

Forma recomendada (usando o arquivo requirements.txt):

```bash
pip install -r requirements.txt
```
Ou, manualmente:
```bash
pip install pyautogui pandas
```

### 4️⃣ Executar o programa
```bash 
python code.py
```

--- 

## 🔧 Alterações em relação ao código da aula

O projeto original foi apresentado utilizando **Windows**.  
Neste repositório, o código foi **adaptado para Linux**, com algumas mudanças importantes:

- Em vez de utilizar a tecla **Win** para abrir o navegador, foi utilizada a combinação:
  ```python
  pyautogui.hotkey('ctrl', 'alt', 't')
  ```
  para abrir o terminal Linux 
  
- A abertura do navegador passou a ser feita digitando o comando:
    ```python
    pyautogui.write('google-chrome')
    ```

---

## 👨‍💻 Autor

**Matheus Henrique**  
Estudante de Engenharia de Software  
Projeto desenvolvido para fins de estudo em automação, RPA e integração Python + sistemas web.