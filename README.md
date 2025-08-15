# Sistema Bancário Simples em Python

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Um sistema bancário simples, desenvolvido em Python para execução via terminal (CLI), como parte de um projeto de portfólio. O sistema permite realizar depósitos, saques (com limites específicos) e consultar o extrato de transações. Os dados da conta são persistidos em um arquivo JSON para manter o estado entre as execuções.

## ✨ Funcionalidades

- **[d] Depositar:** Permite ao usuário adicionar fundos à conta. Apenas valores positivos são aceitos.
- **[s] Sacar:** Permite ao usuário retirar fundos da conta, sujeito às seguintes regras:
  - O valor do saque não pode exceder o saldo disponível.
  - Limite de R$ 500,00 por saque.
  - Máximo de 3 saques por dia.
- **[e] Extrato:** Exibe um histórico de todas as transações (depósitos e saques) realizadas, juntamente com a data e hora de cada operação e o saldo final da conta.
- **[q] Sair:** Encerra a aplicação.
- **Persistência de Dados:** Saldo e extrato são salvos no arquivo `dados_bancarios.json`, garantindo que os dados não sejam perdidos ao fechar o sistema.
- **Interface de Terminal Amigável:** Mensagens claras para orientar o usuário, com diferenciação entre sucesso e erro.

## 📂 Estrutura do Projeto

```
sistema-bancario/
│
├── banco_refatorado.py      # Script principal da aplicação
├── dados_bancarios.json     # Arquivo gerado para persistir os dados (após a 1ª execução)
└── README.md                # Este arquivo
```

## 🛠️ Requisitos

- **Python 3.6 ou superior.**

Nenhuma biblioteca externa é necessária para executar este projeto. Todos os módulos utilizados (`json`, `os`, `datetime`) fazem parte da biblioteca padrão do Python.

## 🚀 Como Executar

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/sistema-bancario.git](https://github.com/flpcnc/Banking-System-With-Python-Example.git)
    ```

2.  **Navegue até o diretório do projeto:**
    ```bash
    cd sistema-bancario
    ```

3.  **Execute o script Python:**
    ```bash
    python banco_refatorado.py
    ```

Ao ser executado pela primeira vez, o sistema criará o arquivo `dados_bancarios.json` para armazenar as informações da sua conta.

## 📝 Exemplos de Uso

### Menu Principal
Ao iniciar, o sistema exibe o menu principal com o saldo atual.
```
========================================
====== BEM-VINDO AO BANCO DIGITAL ======
========================================
  Saldo Atual: R$ 1,500.00

    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    
=>
```

### Operação de Depósito
```
=> d
Informe o valor do depósito: R$ 500

✅ [SUCESSO] Depósito de R$ 500.00 realizado.
```

### Tentativa de Saque com Erro
```
=> s
Informe o valor do saque: R$ 600

❌ [ERRO] O valor do saque excede o limite de R$ 500.00 por operação.
```

### Operação de Saque Concluído 
```
=> s
Informe o valor do saque: R$ 200

✅ [SUCESSO] Saque de R$ 200.00 realizado.
```

### Exibição do Extrato
```
=> e

=========== EXTRATO BANCÁRIO ===========
15-08-2025 17:32:39 - Depósito  - R$    1500.00
15-08-2025 17:33:03 - Depósito  - R$     500.00
15-08-2025 17:33:09 - Saque     - R$     200.00
----------------------------------------
Saldo Final: R$                 1,800.00
========================================
```

### Sair do Sistema
```
=> q

Obrigado por utilizar nosso banco. Volte sempre!
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE.md) para mais detalhes.

```text
MIT License

Copyright (c) 2025 Felipe Craveiro

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 👨‍💻 Autor

**Felipe Craveiro**.

[![LinkedIn](https://img.shields.io/badge/linkedin-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/felipe-craveiro/)
[![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/flpcnc)