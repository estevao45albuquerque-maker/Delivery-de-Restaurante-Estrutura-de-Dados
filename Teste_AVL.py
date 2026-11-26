import random
from Pedidos import ArVL


arvore = ArVL()


for i in range(100000):
    rand = random.randint(1,100000)
    num = random.randint(1,100)
    arvore.inserir_no(rand, num)

print("Altura:",arvore.altura())