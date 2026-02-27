# 🛒 Lista de Compras em Python

Um aplicativo de linha de comando (CLI) simples e interativo para gerenciar uma lista de compras. Desenvolvido em Python, o programa permite ao usuário adicionar, visualizar e remover itens de forma dinâmica em um loop contínuo.

## ✨ Funcionalidades

* **➕ Inserir Produtos (`i`)**: Permite adicionar múltiplos itens à lista de forma sequencial.
* **🗑️ Apagar Produtos (`a`)**: Remove itens específicos através do seu índice. Possui proteção contra erros de digitação (letras em vez de números) e índices inexistentes.
* **📋 Listar Produtos (`l`)**: Exibe todos os itens da lista enumerados. Dentro deste menu, é possível fazer edições rápidas (adicionar ou remover) sem precisar voltar ao menu principal.
* **🧹 Interface Limpa**: Utiliza a biblioteca `os` para limpar a tela do terminal a cada nova ação, mantendo a interface organizada e fácil de ler.
* **🚪 Sair (`s`)**: Encerra a execução do programa de forma segura.

## 🚀 Como executar o projeto

### Pré-requisitos
* [Python 3.x](https://www.python.org/downloads/) instalado na sua máquina.

### Passos
1. Clone este repositório ou baixe o arquivo do código.
2. Abra o seu terminal (Command Prompt, PowerShell ou terminal do Linux/Mac).
3. Navegue até o diretório onde o arquivo está salvo.
4. Execute o script com o comando:
   ```bash
   python lista_compras.py