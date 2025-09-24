import heapq

# definindo uma aresta como tupla (custo, partida, destino)
class Aresta:
    def __init__(self, custo, vPartida, vDestino):
        self.custo = custo
        self.vPartida = vPartida
        self.vDestino = vDestino
    
    def __lt__(self, other):
        return self.custo < other.custo  # comparação para o heap

# grafo (lista de adjacência)
adj = {
    "Areias":       [Aresta(2,"Areias","Ipsep"), Aresta(3,"Areias","Ibura")],
    "Boa Viagem":   [Aresta(4,"Boa Viagem","Pina"), Aresta(4,"Boa Viagem","Imbiribeira")],
    "Ibura":        [Aresta(3,"Ibura","Areias"), Aresta(1,"Ibura","Ipsep")],
    "Imbiribeira":  [Aresta(4,"Imbiribeira","Boa Viagem"), Aresta(4,"Imbiribeira","Ipsep"), Aresta(6,"Imbiribeira","Pina")],
    "Ipsep":        [Aresta(1,"Ipsep","Ibura"), Aresta(4,"Ipsep","Imbiribeira"), Aresta(2,"Ipsep","Areias")],
    "Pina":         [Aresta(6,"Pina","Imbiribeira"), Aresta(4,"Pina","Boa Viagem")]
}

# marcar todos como não visitados
visitados = {v: False for v in adj.keys()}

# escolher vértice inicial
inicio = input("Escolha o bairro inicial (Areias, Boa Viagem, Ibura, Imbiribeira, Ipsep): ")
visitados[inicio] = True
print(f"\nBairros visitados: [{inicio}]\n")

# fila de prioridades (heapq em Python)
pq = []
for aresta in adj[inicio]:
    heapq.heappush(pq, aresta)

listaDeArestas = []
custoTotal = 0

# Algoritmo de Prim
while pq:
    a = heapq.heappop(pq)  # pega a aresta mais barata
    
    if visitados[a.vDestino]:
        continue
    
    listaDeArestas.append(a)
    visitados[a.vDestino] = True
    custoTotal += a.custo
    
    for aresta in adj[a.vDestino]:
        if not visitados[aresta.vDestino]:
            heapq.heappush(pq, aresta)
    
    # imprimir status atual
    print("-----------------------------------------")
    print("Bairros conectados:")
    for e in listaDeArestas:
        print(f"{e.vPartida} - {e.vDestino} (custo: R${e.custo*5}.000)")
    print()
    
    print("Bairros visitados:", [v for v in visitados if visitados[v]])
    print(f"Custo total: R${custoTotal*5}.000\n")
