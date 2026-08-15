# Python Essentials 1 - Jogo da Velha

Projeto do curso "Python Essentials 1" — implementação simples do jogo Jogo da Velha (Tic-Tac-Toe).

**Autor:** Joaquim Oliver

Descrição
- Programa em Python que simula uma partida de Jogo da Velha entre o computador e o usuário.
- Regras aplicadas: o computador joga com `X` e começa sempre colocando um `X` no centro; o usuário joga com `O`.
- O tabuleiro é armazenado como uma lista de 3 listas (linha por linha) e os quadrados livres são representados pelos dígitos `1` a `9`.

Como executar
1. Certifique-se de ter Python 3.8+ instalado.
2. No terminal, a partir da pasta do projeto, execute:

```bash
python -m src.main
```

ou

```bash
python src/main.py
```

Enviar para o GitHub
1. Inicialize o repositório (se ainda não tiver um):

```bash
git init
git add .
git commit -m "Inicial: Jogo da Velha - Python Essentials 1"
```

2. Crie um repositório no GitHub e depois associe-o e envie:

```bash
git remote add origin https://github.com/SEU_USUARIO/REPO.git
git branch -M main
git push -u origin main
```

Dependências
- Nenhuma dependência externa além da biblioteca padrão do Python.

Estrutura do projeto
- README.md - este arquivo.
- .gitignore - arquivos ignorados pelo git.
- requirements.txt - arquivo de dependências (vazio por enquanto).
- src/main.py - implementação do jogo.

Licença
Este projeto está sob a licença MIT — sinta-se livre para copiar, estudar e modificar.

Contatos
- Feito por Joaquim Oliver como exercício do curso.
