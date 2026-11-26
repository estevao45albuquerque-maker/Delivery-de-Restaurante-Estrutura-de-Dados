import os
import time
import random

from Pedidos import ArVL
from Prontos import Prontos
from Itens1 import TabelaHash
from Arquivos import salvar, carregar
from Lista_cardapio import Lista_cardapio
from Entregadores import Entregar

borda = "═"*140
centro = len(borda)

Hash = TabelaHash()
prontos = Prontos()
entregar = Entregar()

Hash.inserir("Simplão", 20)
Hash.inserir("X-Salada", 25)
Hash.inserir("X-Ovo", 25)
Hash.inserir("X-Bacon", 30)
Hash.inserir("X-Tudo", 35)
Hash.inserir("X-Infarto", 40)
salvar("cardapio", Hash)
restaurante = carregar("cardapio")

lista_pedir = carregar("pedidos")
entregar.inserir_fim("Valdir")
entregar.inserir_fim("Cleiton")
entregar.inserir_fim("Joselton")

def limpar_tela():  # função para limpar a tela
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_cardapio():
    restaurante = carregar("cardapio")
    largura = 45
    colunas = 3
    itens = Lista_cardapio()

    for cabeca in restaurante.tabela:
        atual = cabeca

        while atual is not None:
            bloco = [
                f"{atual.chave} - N°{atual.numero}",
                f"Preço: R$ {atual.valor:.2f}"
            ]

            itens.inserir_fim(bloco, atual.numero)
            atual = atual.prox
    
    if itens.primeiro is None:
        print("Nenhum produto cadastrado.")
        return

    print("\n" + borda)
    print("CARDÁPIO".center(centro))
    print(borda)
    print()
    atual = itens.primeiro

    while atual is not None:
        grupo = []
        contador = 0

        while atual is not None and contador < colunas:
            grupo.append(atual.dado)
            atual = atual.prox
            contador += 1

        altura = max(len(item) for item in grupo)

        for linha in range(altura):
            for item in grupo:
                texto = item[linha] if linha < len(item) else ""
                print(texto.ljust(largura), end="")

            print()
        print()
    print(borda)


def criar_item():
    while True:
        limpar_tela()
        mostrar_cardapio()
        print("1 - Adicionar")
        print("2 - Voltar")
        try:
            opcao = int(input("\nDeseja adicionar um novo item? "))

            if opcao == 1:
                while True:
                    try:
                        nome = input("Qual o nome do item? ")
                        real = int(input("Quanto ele vai custar (max 40)? "))
                        if real > 40:
                            real = 40
                        Hash.inserir(nome, real)
                        salvar("cardapio", Hash)
                        return
                    except ValueError:
                        continue
            else:
                return
        except ValueError:
            continue

def lista_de_pedidos():
    restaurante = carregar("cardapio")

    if restaurante is None:
        print("Nenhum cardápio encontrado.")
        return

    quantidade = random.randint(4, 6)
    pedidos_pend = ArVL()
    itens = Lista_cardapio()

    for atual in restaurante.tabela:
        while atual is not None:
            itens.inserir_fim(atual.chave, atual.numero)
            atual = atual.prox

    if itens.primeiro is None:
        print("Nenhum item cadastrado no cardápio.")
        return

    for _ in range(quantidade):
        item = itens.sortear()
        pedidos_pend.inserir_no(item[1], item[0])

    salvar("pedidos", pedidos_pend)
    return pedidos_pend


def _mostrar_lista_de_pedidos():
    pedidos_pend = carregar("pedidos")

    if pedidos_pend is not None:
        return pedidos_pend.show_in_order(centro)

    print("Nenhum pedido cadastrado.".center(centro))

def dinheiro_i():
    dinheiro = carregar("dinheiro")
    if dinheiro is None:
        dinheiro = 0
        salvar("dinheiro", dinheiro) 
    return dinheiro

def investimento(valor):
    reais = dinheiro_i()
    reais -= valor
    salvar("dinheiro", reais)
    return 

def ganhos(valor):
    reais = dinheiro_i()
    reais += valor
    salvar("dinheiro", reais)
    return

def interface():
        limpar_tela()
        print(borda)
        print("Pedidos".center(centro))
        print(borda)
        print()
        _mostrar_lista_de_pedidos()
        print()
        print(f"Dinheiro atual: R$ {dinheiro_i()}".center(centro))
        print()
        print(borda)
        print()

def menu():
    limpar_tela()
    lista_pedir = carregar("pedidos")
    if lista_pedir is not None and lista_pedir.root is not None:
        ...
    else:
        lista_de_pedidos()
    print(borda)
    print()
    print("PREGO'S BURGER: Delivery simulator".center(centro))
    print()
    print(borda)
    input("Pressione Enter para iniciar o Expediente")
    return atendimento()

def atendimento():
    while True:
        interface()
        lista_pedir = carregar("pedidos")
        if lista_pedir is not None and lista_pedir.root is not None:
            
            print("1 - Vizualizar cardápio")
            print("2 - Preparar pedidos")
            if prontos.head is not None:
                print(f"3 - Enviar pedido: {prontos.head.dado}")
            try:
                opcao = int(input("O que deseja fazer? "))
                if opcao == 1:
                    limpar_tela()
                    mostrar_cardapio()
                    print()
                    input("Pressione Enter para voltar")
                    continue
                elif opcao == 2:
                    return preparar_pedidos()
                
                elif opcao == 3:
                    if prontos is not None and prontos.head is not None:
                        return entregas()
                    else:
                        continue
                else:
                    continue

            except ValueError:
                continue
        else:
            input("Você não tem mais nenhum pedido, aperte Enter para encerrar o Expediente")
            return descanso()

def preparar_pedidos(): #!!!!!!!!!!!!!!!!!!!!!!!
    while True:
        interface()
        mostrar_cardapio()
        print()
        try:
            print("1 - Preparar")
            print("2 - Voltar")
            print()
            opcao = int(input("O que vai fazer? "))
            print()
            if opcao == 1:
                try:
                    opcao = int(input("Digite o numero do pedido a ser preparado: "))
                    escolha = restaurante.buscar_numero(opcao)
                    print(f"Preparando {escolha}")
                    time.sleep(1.6)
                    prontos.inserir_fim(escolha)
                    print(f"{escolha} adicionado ao estoque")
                    print()
                    print("1 - Preparar mais")
                    print("2 - Voltar")
                    print()
                    try:
                        opcao = int(input("O que vai fazer? "))
                        if opcao == 1:
                            return preparar_pedidos()
                        else:
                            return atendimento()
                    except ValueError:
                        return atendimento()
                except ValueError:
                    continue
            else:
                return atendimento()
        except ValueError:
            continue

def entregas():
    if prontos is not None:
        entrega = prontos.head.dado
        ped = carregar("pedidos")
        restaurante = carregar("cardapio")
        entregador = entregar.atual.data
        #entregar.remover_inicio()
        print(f"{entregador} está entregando {entrega}")
        time.sleep(1.6)
        #entregar.inserir_fim(entregador)
        entregar.proximo()
        lucro= restaurante.buscar(entrega)
        ganhos(lucro)
        if ped.buscar_nome(entrega) is not None:
            print(f"{entregador} retornou, você recebeu {lucro}")
        else:
            print(f"Nenhum {entrega} foi pedido, o {entregador} ficou cansado e comeu lanche")
        input("Aperte Enter para voltar ")
        ped.remover_no(entrega)
        prontos.remover_inicial()
        salvar("pedidos", ped)
        return atendimento()
    else:
        print("Nenhum pedido pronto no estoque")
        input("Pressione Enter para voltar")
    return

def descanso():
    while True:
        limpar_tela()
        print(borda)
        print()
        print(f"Você Tem R$ {dinheiro_i()} ".center(centro))
        print()
        print(borda)
        print()
        print("1 - Contratar novo entregador (R$ 300,00)")
        print("2 - Criar novo item para o cardápio (R$ 200,00)") #Adicionar também a opção de remover um item do menu
        print("3 - Dormir")
        try:
            opcao = int(input("O que gostaria de fazer? "))
            if opcao == 1:
                while True:
                    if dinheiro_i() >= 300:
                        try:
                            nome = input("Qual o nome do seu novo entregador? ")
                        except nome == "":
                            continue
                        entregar.inserir_inicio(nome)
                        investimento(300)
                        
                    else:
                        input("Você não tem dinheiro o suficiente, pressione Enter para voltar ")
                    return descanso()

            elif opcao == 2:
                if dinheiro_i() >= 200:
                    criar_item()
                    investimento(200)
                else:
                    input("Você não tem dinheiro o suficiente, pressione Enter para voltar ")
                return descanso()
            else:
                limpar_tela()
                print("Uma boa noite de sono depois...")
                time.sleep(3)
                return menu()

        except ValueError:
            continue
menu()