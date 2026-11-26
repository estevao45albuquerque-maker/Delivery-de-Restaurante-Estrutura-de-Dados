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

2. Itens1.py — Tabela Hash

Implementa uma tabela hash para armazenar os produtos do cardápio, relacionando o nome ao preço e a um número identificador, que é atribuído automaticamente a cada novo item.
Possui funções para inserir, buscar e remover produtos, tanto pelo nome quanto pelo número. Também realiza o redimensionamento da tabela quando ela começa a ficar muito cheia.
Foi escolhida por facilitar a procura de produtos, evitando que seja necessário percorrer todo o cardápio para encontrar um item. Isso torna as consultas muito rápidas na maioria das situações.

3. Pedidos.py — Árvore AVL

Utiliza uma árvore AVL para armazenar os produtos que foram pedidos, organizados pelos seus números identificadores. Quando um mesmo produto aparece mais de uma vez, sua quantidade é simplesmente aumentada, evitando criar vários registros iguais.
Possui funções para inserir, buscar, remover e mostrar os pedidos, além das operações responsáveis por manter o balanceamento da árvore.
A escolha da AVL aconteceu principalmente pela eficiência nas buscas e inserções. Como ela mantém sua organização automaticamente, evita que a árvore fique muito inclinada para um dos lados e garante um bom desempenho mesmo com uma quantidade maior de pedidos.

4. Prontos.py — Lista Duplamente Encadeada

Armazena os produtos que já foram preparados e estão aguardando entrega.
Os novos itens são adicionados ao final da lista, enquanto o primeiro é removido quando uma entrega é realizada. Também possui funções para inserir e remover elementos pelas duas extremidades.
Foi escolhida por facilitar a criação de uma fila, seguindo a ideia de que o primeiro produto preparado deve ser o primeiro a sair para entrega.

5. Entregadores.py — Lista Duplamente Encadeada Circular

Armazena os entregadores do restaurante e controla quem será responsável pela próxima entrega.
Possui funções para adicionar e remover entregadores, além de uma função para avançar para o próximo da lista.
A estrutura circular permite que, ao chegar ao último entregador, o próximo seja automaticamente o primeiro novamente. Foi escolhida para facilitar esse rodízio, distribuindo as entregas entre os entregadores sem precisar reiniciar manualmente a lista.

6. Lista_cardapio.py — Lista Simplesmente Encadeada

Implementa uma lista simplesmente encadeada utilizada como apoio na organização dos produtos do cardápio.
Possui uma função para inserir os produtos mantendo seus números em ordem crescente e outra para sortear aleatoriamente um item da lista.
Foi utilizada principalmente como alternativa às listas convencionais do Python, permitindo organizar e percorrer os produtos utilizando a estrutura encadeada.

7. Main.py — Integração do projeto

É o arquivo principal do programa, responsável por conectar todas as estruturas e controlar o funcionamento do restaurante.
Nele estão as funções para mostrar e cadastrar produtos, gerar pedidos aleatórios, preparar os itens, realizar as entregas e controlar o dinheiro do restaurante.
Também é responsável pelas telas e menus apresentados ao usuário. Assim, cada estrutura fica responsável por sua própria função, enquanto o `Main.py` organiza a comunicação entre todas elas.
