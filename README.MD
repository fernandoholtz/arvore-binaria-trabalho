# Árvore Binária de Busca (BST)

**Projeto acadêmico de Estrutura de Dados II · Python · 2025**

Implementação de uma árvore binária de busca para organizar registros de exemplo contendo nome e idade. O projeto demonstra estruturas dinâmicas, recursão, critérios de ordenação e diferentes estratégias de percurso.

## Implementação

- `Nodo`: armazena o registro e as referências aos nós filhos.
- `ArvoreBinaria`: mantém a raiz e insere nós recursivamente.
- Ordenação por idade como critério principal e nome como desempate; registros idênticos seguem para a direita.
- Demonstração com dez registros de exemplo e cinco percursos.

| Percurso | Estratégia |
| --- | --- |
| Em ordem (in-order) | Esquerda → raiz → direita |
| Pré-ordem (pre-order) | Raiz → esquerda → direita |
| Pós-ordem (post-order) | Esquerda → direita → raiz |
| Em ordem invertida | Direita → raiz → esquerda |
| Em largura (BFS) | Visita por nível usando uma fila |

## Executar

Requer Python 3, sem dependências externas.

```bash
git clone https://github.com/fernandoholtz/arvore-binaria-trabalho.git
cd arvore-binaria-trabalho
python app.py
```

O programa exibe os cinco percursos no terminal. A demonstração original foi revisada: os dez registros percorrem a árvore e a ordenação em ordem corresponde aos critérios de idade e nome.

## Escopo e melhorias possíveis

A implementação é didática e não realiza balanceamento automático, remoção ou busca por uma interface independente. Uma próxima evolução pode usar uma fila `collections.deque` no percurso em largura e adicionar casos de teste para árvore vazia, duplicatas e árvores degeneradas.

**Competências demonstradas:** estruturas de dados, orientação a objetos, algoritmos, recursão e BFS/DFS.

## English summary

An academic Python implementation of a binary search tree with recursive insertion, age/name ordering and five tree traversal strategies.

[Perfil e portfólio de Fernando Holtz Ventura](https://github.com/fernandoholtz)
