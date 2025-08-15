# -*- coding: utf-8 -*-
"""
Este módulo implementa um sistema bancário simples via terminal.

Funcionalidades:
- Depositar valores
- Sacar valores (com limites de quantidade e valor)
- Exibir extrato de transações
- Persistência de dados em um arquivo JSON.
"""

import json
import os
from datetime import datetime

# --- Constantes do Sistema ---
LIMITE_SAQUES = 3
LIMITE_POR_SAQUE = 500.0
ARQUIVO_DADOS = "dados_bancarios.json"


# --- Funções de Persistência ---

def carregar_dados():
    """
    Carrega os dados da conta (saldo e extrato) de um arquivo JSON.
    Se o arquivo não existir, retorna um estado inicial padrão.

    Returns:
        dict: Um dicionário contendo o saldo e o extrato da conta.
    """
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"[ERRO] Falha ao ler o arquivo de dados: {e}. Começando com dados zerados.")
            return {"saldo": 0.0, "extrato": []}
    return {"saldo": 0.0, "extrato": []}


def salvar_dados(dados_conta):
    """
    Salva os dados da conta (saldo e extrato) em um arquivo JSON.

    Args:
        dados_conta (dict): O dicionário com os dados da conta a serem salvos.
    """
    try:
        with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
            json.dump(dados_conta, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"[ERRO] Não foi possível salvar os dados: {e}")


# --- Funções de Interface ---

def mostrar_menu(saldo_atual):
    """
    Exibe o menu de opções formatado para o usuário.

    Args:
        saldo_atual (float): O saldo atual da conta para exibição.
    """
    print("\n" + "=" * 40)
    print(" BEM-VINDO AO BANCO DIGITAL ".center(40, "="))
    print("=" * 40)
    print(f"  Saldo Atual: R$ {saldo_atual:,.2f}")
    print("""
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    """)
    return input("=> ").lower().strip()


def exibir_mensagem(mensagem, tipo="info"):
    """
    Exibe uma mensagem formatada de sucesso ou erro.

    Args:
        mensagem (str): A mensagem a ser exibida.
        tipo (str): O tipo da mensagem ('sucesso' ou 'erro').
    """
    if tipo == "sucesso":
        print(f"\n✅ [SUCESSO] {mensagem}")
    elif tipo == "erro":
        print(f"\n❌ [ERRO] {mensagem}")
    else:
        print(f"\nℹ️  [INFO] {mensagem}")


# --- Funções de Operações Bancárias ---

def depositar(dados_conta):
    """
    Realiza a operação de depósito na conta.
    Solicita um valor ao usuário, valida e, se for válido, atualiza o saldo
    e registra a transação no extrato.

    Args:
        dados_conta (dict): O dicionário com os dados atuais da conta.

    Returns:
        dict: O dicionário com os dados da conta atualizados.
    """
    try:
        valor = float(input("Informe o valor do depósito: R$ "))
        if valor > 0:
            dados_conta["saldo"] += valor
            transacao = {
                "tipo": "Depósito",
                "valor": valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }
            dados_conta["extrato"].append(transacao)
            exibir_mensagem(f"Depósito de R$ {valor:.2f} realizado.", tipo="sucesso")
        else:
            exibir_mensagem("O valor informado é inválido. Deposite apenas valores positivos.", tipo="erro")
    except ValueError:
        exibir_mensagem("Entrada inválida. Por favor, informe um número.", tipo="erro")
    return dados_conta


def sacar(dados_conta):
    """
    Realiza a operação de saque da conta.
    Verifica o saldo, o limite por saque e o número de saques diários
    antes de efetuar a transação.

    Args:
        dados_conta (dict): O dicionário com os dados atuais da conta.

    Returns:
        dict: O dicionário com os dados da conta atualizados.
    """
    try:
        valor = float(input("Informe o valor do saque: R$ "))

        # Validações
        excedeu_saldo = valor > dados_conta["saldo"]
        excedeu_limite = valor > LIMITE_POR_SAQUE

        hoje = datetime.now().date()
        saques_hoje = sum(
            1 for t in dados_conta["extrato"]
            if t["tipo"] == "Saque" and datetime.strptime(t["data"], "%d-%m-%Y %H:%M:%S").date() == hoje
        )
        excedeu_saques = saques_hoje >= LIMITE_SAQUES

        if valor <= 0:
            exibir_mensagem("O valor informado é inválido. Saque apenas valores positivos.", tipo="erro")
        elif excedeu_saldo:
            exibir_mensagem(f"Saldo insuficiente. Seu saldo atual é de R$ {dados_conta['saldo']:.2f}.", tipo="erro")
        elif excedeu_limite:
            exibir_mensagem(f"O valor do saque excede o limite de R$ {LIMITE_POR_SAQUE:.2f} por operação.", tipo="erro")
        elif excedeu_saques:
            exibir_mensagem(f"Número máximo de {LIMITE_SAQUES} saques diários excedido.", tipo="erro")
        else:
            dados_conta["saldo"] -= valor
            transacao = {
                "tipo": "Saque",
                "valor": valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }
            dados_conta["extrato"].append(transacao)
            exibir_mensagem(f"Saque de R$ {valor:.2f} realizado.", tipo="sucesso")

    except ValueError:
        exibir_mensagem("Entrada inválida. Por favor, informe um número.", tipo="erro")

    return dados_conta


def exibir_extrato(dados_conta):
    """
    Exibe o extrato completo de transações da conta.

    Args:
        dados_conta (dict): O dicionário com os dados da conta.
    """
    print("\n" + " EXTRATO BANCÁRIO ".center(40, "="))

    if not dados_conta["extrato"]:
        print("\nNão foram realizadas movimentações.".center(40))
    else:
        for transacao in dados_conta["extrato"]:
            valor_formatado = f"R$ {transacao['valor']:>10.2f}"
            print(f"{transacao['data']} - {transacao['tipo']:<9} - {valor_formatado}")

    print("-" * 40)
    print(f"Saldo Final: R$ {dados_conta['saldo']:>24,.2f}")
    print("=" * 40)


# --- Função Principal ---

def main():
    """
    Função principal que gerencia o fluxo do sistema bancário.
    """
    dados_conta = carregar_dados()

    while True:
        opcao = mostrar_menu(dados_conta["saldo"])

        if opcao == 'd':
            dados_conta = depositar(dados_conta)
            salvar_dados(dados_conta)
        elif opcao == 's':
            dados_conta = sacar(dados_conta)
            salvar_dados(dados_conta)
        elif opcao == 'e':
            exibir_extrato(dados_conta)
        elif opcao == 'q':
            print("\nObrigado por utilizar nosso banco. Volte sempre!")
            break
        else:
            exibir_mensagem("Operação inválida. Por favor, selecione uma opção válida.", tipo="erro")


if __name__ == "__main__":
    main()