class Nodo:
    def __init__(self, nome, idade):
        # Aqui guardamos os dados da pessoa
        self.nome = nome
        self.idade = idade
        # Aqui ficam os ponteiros para os filhos da esquerda e direita
        # Começam vazios (None) porque quando criamos um nó, ele ainda não tem filhos
        self.esquerda = None
        self.direita = None

    # Função auxiliar para mostrar os dados do nó de forma bonita
    # Ex: Nome: João - Idade: 20
    def __str__(self):
        return f"Nome: {self.nome} \t- Idade: {self.idade}"

class ArvoreBinaria:
    def __init__(self):
        self.raiz = None  # A árvore começa vazia

    def inserir(self, nome, idade):
        novo_nodo = Nodo(nome, idade) # Cria a "caixa" com os dados
        
        # Se a árvore estiver vazia, este nó vira a raiz
        if self.raiz is None:
            self.raiz = novo_nodo
        else:
            # Se não estiver vazia, precisamos encontrar o lugar certo
            # Usamos uma função auxiliar recursiva para isso
            self._inserir_recursivo(self.raiz, novo_nodo)

    def _inserir_recursivo(self, atual, novo_nodo):
        # Regra 1: Comparar Idade (Fator Primário) 
        if novo_nodo.idade < atual.idade:
            # Vai para a esquerda
            if atual.esquerda is None:
                atual.esquerda = novo_nodo
            else:
                self._inserir_recursivo(atual.esquerda, novo_nodo)
        
        elif novo_nodo.idade > atual.idade:
            # Vai para a direita
            if atual.direita is None:
                atual.direita = novo_nodo
            else:
                self._inserir_recursivo(atual.direita, novo_nodo)
        
        else:
            # Regra 2: Idades iguais, comparar Nome (Fator Secundário) 
            if novo_nodo.nome < atual.nome:
                # Nome menor, vai para esquerda
                if atual.esquerda is None:
                    atual.esquerda = novo_nodo
                else:
                    self._inserir_recursivo(atual.esquerda, novo_nodo)
            
            elif novo_nodo.nome > atual.nome:
                # Nome maior, vai para direita
                if atual.direita is None:
                    atual.direita = novo_nodo
                else:
                    self._inserir_recursivo(atual.direita, novo_nodo)
            
            else:
                # Regra 3: Tudo igual, insere na direita 
                if atual.direita is None:
                    atual.direita = novo_nodo
                else:
                    self._inserir_recursivo(atual.direita, novo_nodo)
# --- Percursos Padrão ---
    
    # EM ORDEM (InOrder): Esquerda -> Raiz -> Direita
    # Imprime os dados em ordem crescente de idade
    def em_ordem(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
        
        # Se tiver filho na esquerda, visita primeiro
        if nodo.esquerda:
            self.em_ordem(nodo.esquerda)
        
        # Visita (imprime) o nó atual
        print(nodo)
        
        # Se tiver filho na direita, visita depois
        if nodo.direita:
            self.em_ordem(nodo.direita)

    # PRÉ ORDEM (PreOrder): Raiz -> Esquerda -> Direita
    def pre_ordem(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
            
        print(nodo) # Imprime primeiro a raiz/atual
        
        if nodo.esquerda:
            self.pre_ordem(nodo.esquerda)
            
        if nodo.direita:
            self.pre_ordem(nodo.direita)

    # PÓS ORDEM (PostOrder): Esquerda -> Direita -> Raiz
    def pos_ordem(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
            
        if nodo.esquerda:
            self.pos_ordem(nodo.esquerda)
            
        if nodo.direita:
            self.pos_ordem(nodo.direita)
            
        print(nodo) # Imprime o atual por último

# --- Percursos Especiais ---

    # EM ORDEM INVERTIDO (DecOrder): Direita -> Raiz -> Esquerda
    # Mostra do maior para o menor 
    def em_ordem_invertida(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
            
        # Começa pela direita (maiores valores)
        if nodo.direita:
            self.em_ordem_invertida(nodo.direita)
            
        print(nodo)
        
        if nodo.esquerda:
            self.em_ordem_invertida(nodo.esquerda)

    # EM LARGURA (Breadth First): Nível por nível
    # Usa uma lista como fila para guardar quem deve ser visitado a seguir 
    def em_largura(self):
        if self.raiz is None:
            return
        
        # Fila começa com a raiz
        fila = [self.raiz]
        
        while len(fila) > 0:
            # Pega o primeiro da fila
            atual = fila.pop(0)
            
            # Imprime
            print(atual)
            
            # Se tiver filhos, coloca na fila para visitar depois
            if atual.esquerda:
                fila.append(atual.esquerda)
            if atual.direita:
                fila.append(atual.direita)
# --- Bloco Principal de Execução ---

# 1. Cria a árvore
arvore = ArvoreBinaria()

# 2. Popula com 10 pessoas (Dados baseados no exemplo da Figura 1 e 2) 
# Nota: A ordem de inserção afeta o formato da árvore, mas a ordem de impressão corrige isso.
print("--- Inserindo Pessoas na Árvore ---")
arvore.inserir("Maria", 50)  # Raiz provável pelo exemplo
arvore.inserir("Pedro", 40)
arvore.inserir("Luiz", 60)
arvore.inserir("João", 20)
arvore.inserir("Túlio", 40)  # Mesma idade que Pedro, teste de empate
arvore.inserir("Lucas", 55)
arvore.inserir("Marcos", 70)
arvore.inserir("Bruno", 33)
# Adicionando mais 2 para garantir o mínimo de 10 pessoas exigido
arvore.inserir("Ana", 25)
arvore.inserir("Zeca", 65) 

print("Inserção concluída.\n")

# 3. Realiza as impressões solicitadas [cite: 49, 50, 51]

print("In Order (Crescente):")
arvore.em_ordem()
print("\n" + "-"*30 + "\n")

print("Pre Order:")
arvore.pre_ordem()
print("\n" + "-"*30 + "\n")

print("Pos Order:")
arvore.pos_ordem()
print("\n" + "-"*30 + "\n")

# [cite: 52]
print("Dec Order (Decrescente/Invertido):")
arvore.em_ordem_invertida()
print("\n" + "-"*30 + "\n")

# [cite: 54]
print("Largura (Nível por Nível):")
arvore.em_largura()
print("\n" + "-"*30 + "\n")