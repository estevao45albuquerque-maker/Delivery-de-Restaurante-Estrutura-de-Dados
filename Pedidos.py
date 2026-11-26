import random
class No:
    def __init__(self, index, nome, right=None, left=None):
        self.index = index
        self.right = right
        self.left = left
        self.nome = nome
        self.quant = 1
        self.altura = 1

class ArVL:
    def __init__(self):
        self.root = None

    def inserir_no(self, index, nome):
    # AVL: Alterado para receber o nó atualizado (caso a root mude por rotação)
        self.root = self._inserir_recursivo(self.root, index, nome)
    def _inserir_recursivo(self, no_atual, index, nome):
        if no_atual is None:
            return No(index, nome)
        if index < no_atual.index:
            no_atual.left = self._inserir_recursivo(no_atual.left, index, nome)
        elif index > no_atual.index:
            no_atual.right = self._inserir_recursivo(no_atual.right, index, nome)
        else:
            no_atual.quant += 1
            return no_atual # Elementos duplicados ignorados
        # AVL: Retorna o nó após passar pela verificação de balanceamento
        return self._rebalancear(no_atual)

    def show_in_order(self, centro):
        if self.root == None:
            return None
        else:
            self.__show_in_order_rec(self.root, centro)

    def __show_in_order_rec(self, node, centro):
        if node is not None:
            self.__show_in_order_rec(node.left, centro)
            print(f"{node.nome:<25} | Quantidade: {node.quant}".center(centro))
            self.__show_in_order_rec(node.right, centro)

    def search(self, index): #O de logn
        if self.root == None:
            return None
        else:
            return self.__search_rec(self.root, index)

    def __search_rec(self, node, index): #index é o que se procura
        if node == None:
            return None
        if index == node.index:
            return node
        elif index > node.index:
            return self.__search_rec(node.right, index)
        else:
            return self.__search_rec(node.left, index)

    def buscar_nome(self, nome):
        return self.__buscar_nome_rec(self.root, nome)

    def __buscar_nome_rec(self, node, nome):
        if node is None:
            return None
        if node.nome == nome:
            return node
        encontrado = self.__buscar_nome_rec(node.left, nome)
        if encontrado is not None:
            return encontrado
        return self.__buscar_nome_rec(node.right, nome)
    
    def buscar_quant(self, index):
        node = self.search(index)
        if node:
            return node.quant
        return 0


    def remover_no(self, nome):
        self.root = self._remover_recursivo(self.root, nome)


    def _encontrar_minimo(self, no_atual):
        while no_atual.left is not None:
            no_atual = no_atual.left
        return no_atual


    def _remover_recursivo(self, no_atual, nome):
        if no_atual is None:
            return None

        if no_atual.nome == nome:

            if no_atual.quant > 1:
                no_atual.quant -= 1
                return no_atual

            if no_atual.left is None:
                return no_atual.right

            elif no_atual.right is None:
                return no_atual.left

            sucessor = self._encontrar_minimo(no_atual.right)

            no_atual.index = sucessor.index
            no_atual.nome = sucessor.nome
            no_atual.quant = sucessor.quant

            sucessor.quant = 1

            no_atual.right = self._remover_index(
                no_atual.right, sucessor.index
            )

        else:
            no_atual.left, encontrado = self._buscar_remover(
                no_atual.left, nome
            )

            if not encontrado:
                no_atual.right, encontrado = self._buscar_remover(
                    no_atual.right, nome
                )

            if not encontrado:
                return no_atual

        return self._rebalancear(no_atual)


    def _buscar_remover(self, no_atual, nome):
        if no_atual is None:
            return None, False

        if no_atual.nome == nome:
            return self._remover_recursivo(no_atual, nome), True

        no_atual.left, encontrado = self._buscar_remover(
            no_atual.left, nome
        )

        if not encontrado:
            no_atual.right, encontrado = self._buscar_remover(
                no_atual.right, nome
            )

        if encontrado:
            no_atual = self._rebalancear(no_atual)

        return no_atual, encontrado


    def _remover_index(self, no_atual, index):
        if no_atual is None:
            return None

        if index < no_atual.index:
            no_atual.left = self._remover_index(no_atual.left, index)

        elif index > no_atual.index:
            no_atual.right = self._remover_index(no_atual.right, index)

        else:
            if no_atual.left is None:
                return no_atual.right

            elif no_atual.right is None:
                return no_atual.left

            sucessor = self._encontrar_minimo(no_atual.right)

            no_atual.index = sucessor.index
            no_atual.nome = sucessor.nome
            no_atual.quant = sucessor.quant

            sucessor.quant = 1

            no_atual.right = self._remover_index(
                no_atual.right, sucessor.index
            )

        return self._rebalancear(no_atual)

    def altura(self):
        return self.root.altura
    def _get_altura(self, no_atual):
        if no_atual is None:
            return 0
        return no_atual.altura
    def _get_fator_balanceamento(self, no_atual):
        if no_atual is None:
            return 0
        return self._get_altura(no_atual.left) - self._get_altura(no_atual.right)
    def _atualizar_altura(self, no_atual):
        if no_atual is not None:
            no_atual.altura = 1 + max(self._get_altura(no_atual.left), self._get_altura(no_atual.right))

    def _rotar_right(self, alvo):
        nova_root = alvo.left
        tmp = nova_root.right
        # Executa a rotação
        nova_root.right = alvo
        alvo.left = tmp
        # Atualiza as alturas (a ordem importa: a base muda primeiro)
        self._atualizar_altura(alvo)
        self._atualizar_altura(nova_root)
        return nova_root

    def _rotar_left(self, alvo):
        nova_root = alvo.right
        tmp = nova_root.left
        # Executa a rotação
        nova_root.left = alvo
        alvo.right = tmp
        # Atualiza as alturas
        self._atualizar_altura(alvo)
        self._atualizar_altura(nova_root)
        return nova_root

    def _rebalancear(self, no_atual):
        if no_atual is None:
            return no_atual
        # Atualiza a altura do nó atual
        self._atualizar_altura(no_atual)
        fb = self._get_fator_balanceamento(no_atual)
        # Caso LL ou LR (Pesado para a left)
        if fb > 1:
            # Caso LR: Sinais opostos exigem rotação dupla
            if self._get_fator_balanceamento(no_atual.left) < 0:
                no_atual.left = self._rotar_left(no_atual.left)
            return self._rotar_right(no_atual)
        # Caso RR ou RL (Pesado para a right)
        if fb < -1:
            # Caso RL: Sinais opostos exigem rotação dupla
            if self._get_fator_balanceamento(no_atual.right) > 0:
                no_atual.right = self._rotar_right(no_atual.right)
            return self._rotar_left(no_atual)
        return no_atual
