# Delivery-de-Restaurante-Estrutura-de-Dados
Integrantes: Estêvão Albuquerque dos Santos e Lucas Eduardo de Alcântara Monteiro

Instruções: Para executar o programa, basta seguir os seguintes passos:
1. Baixar ou clonar o repositório
2. Certificar-se que o python está instalado no computador
3. Abrir o projeto no VS Code
4. Executar o arquivo principal main.py
obs.: Os arquivos de armazenamentos são criados automaticamente caso ainda não existam.

Descrição:

1. Arquivos.py

Utiliza a biblioteca pickle para salvar e carregar os dados do projeto, permitindo que as informações continuem disponíveis mesmo depois que o programa é encerrado.
Possui duas funções: salvar(), que recebe o nome do arquivo e o objeto que será armazenado, e carregar(), que recebe o nome do arquivo e retorna os dados salvos. É utilizada principalmente para manter o cardápio, os pedidos e o dinheiro do restaurante.

salvar() — O(n)
carregar() — O(n)

2. Itens1.py — Tabela Hash

Implementa uma tabela hash para armazenar os produtos do cardápio, relacionando o nome ao preço e a um número identificador, que é atribuído automaticamente a cada novo item.
Possui funções para inserir, buscar e remover produtos, tanto pelo nome quanto pelo número. Também realiza o redimensionamento da tabela quando ela começa a ficar muito cheia.
Foi escolhida por facilitar a procura de produtos, evitando que seja necessário percorrer todo o cardápio para encontrar um item. Isso torna as consultas muito rápidas na maioria das situações.

_hash() — O(1) ou O do tamanho do texto.
inserir() — O(1) médio / O(n) pior caso.
buscar() — O(1) médio / O(n) pior caso.
buscar_numero() — O(1) médio / O(n) pior caso.
remover() — O(1) médio / O(n) pior caso.
_redimensionar() — O(n) normalmente / O(n²) no pior caso.

3. Pedidos.py — Árvore AVL

Utiliza uma árvore AVL para armazenar os produtos que foram pedidos, organizados pelos seus números identificadores. Quando um mesmo produto aparece mais de uma vez, sua quantidade é simplesmente aumentada, evitando criar vários registros iguais.
Possui funções para inserir, buscar, remover e mostrar os pedidos, além das operações responsáveis por manter o balanceamento da árvore.
A escolha da AVL aconteceu principalmente pela eficiência nas buscas e inserções. Como ela mantém sua organização automaticamente, evita que a árvore fique muito inclinada para um dos lados e garante um bom desempenho mesmo com uma quantidade maior de pedidos.

inserir_no() — O(log n).
_inserir_recursivo() — O(log n).
show_in_order() — O(n).
__show_in_order_rec() — O(n).
search() — O(log n).
__search_rec() — O(log n).
buscar_nome() — O(n).
__buscar_nome_rec() — O(n).
buscar_quant() — O(log n).
remover_no() — O(n).
_remover_recursivo() — O(n).
_encontrar_minimo() — O(log n).
_buscar_remover() — O(n).
_remover_index() — O(log n).
_get_altura() — O(1).
_get_fator_balanceamento() — O(1).
_atualizar_altura() — O(1).
_rotar_right() — O(1).
_rotar_left() — O(1).
_rebalancear() — O(1).

4. Prontos.py — Lista Duplamente Encadeada

Armazena os produtos que já foram preparados e estão aguardando entrega.
Os novos itens são adicionados ao final da lista, enquanto o primeiro é removido quando uma entrega é realizada. Também possui funções para inserir e remover elementos pelas duas extremidades.
Foi escolhida por facilitar a criação de uma fila, seguindo a ideia de que o primeiro produto preparado deve ser o primeiro a sair para entrega.

mostrar_lista() — O(n).
inserir_inicio() — O(1).
inserir_fim() — O(1).
remover_inicial() — O(1).
remover_fim() — O(1).

5. Entregadores.py — Lista Duplamente Encadeada Circular

Armazena os entregadores do restaurante e controla quem será responsável pela próxima entrega.
Possui funções para adicionar e remover entregadores, além de uma função para avançar para o próximo da lista.
A estrutura circular permite que, ao chegar ao último entregador, o próximo seja automaticamente o primeiro novamente. Foi escolhida para facilitar esse rodízio, distribuindo as entregas entre os entregadores sem precisar reiniciar manualmente a lista.

mostrar_lista() — O(n).
inserir_inicio() — O(1).
inserir_fim() — O(1).
remover_inicio() — O(1).
remover_fim() — O(1).
proximo() — O(1).

6. Lista_cardapio.py — Lista Simplesmente Encadeada

Implementa uma lista simplesmente encadeada utilizada como apoio na organização dos produtos do cardápio.
Possui uma função para inserir os produtos mantendo seus números em ordem crescente e outra para sortear aleatoriamente um item da lista.
Foi utilizada principalmente como alternativa às listas convencionais do Python, permitindo organizar e percorrer os produtos utilizando a estrutura encadeada.

inserir_fim() — O(1) melhor caso / O(n) pior caso.
sortear() — O(n).

7. Main.py — Integração do projeto

É o arquivo principal do programa, responsável por conectar todas as estruturas e controlar o funcionamento do restaurante.
Nele estão as funções para mostrar e cadastrar produtos, gerar pedidos aleatórios, preparar os itens, realizar as entregas e controlar o dinheiro do restaurante.
Também é responsável pelas telas e menus apresentados ao usuário. Assim, cada estrutura fica responsável por sua própria função, enquanto o `Main.py` organiza a comunicação entre todas elas.

Divisão de trabalho: 

Estêvão- Desenvolvimento e ajustes das estruturas de dados: responsável pela implementação, modificação e aprimoramento das estruturas utilizadas no projeto, incluindo suas principais funções e operações.

Lucas - Integração e funcionamento do sistema: responsável pelo desenvolvimento do Main.py, conectando as estruturas de dados e implementando as principais funcionalidades do restaurante, como cadastro de produtos, geração de pedidos, preparação e entrega.

Teste de carga:
Foi realizado um teste de carga com 100000 inserções de elementos aleatórios na AVL. A árvore apresentou uma altura de 19, mostrando que ela consegue manter uma estrutura estável mesmo que com uma alta quantidade de elementos inseridos.
