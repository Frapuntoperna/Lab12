import networkx as nx
from database.dao import DAO
class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        dao = DAO()
        lista_cammino = dao.get_cammino()
        self.G.clear()

        for cammino in lista_cammino:
            if cammino[3] <= year:
                self.G.add_edge(cammino[0], cammino[1], weight=cammino[2])

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        max = float('-inf')
        min = float('inf')
        for u, v in self.G.edges():
            if self.G[u][v]['weight'] > max:
                max = self.G[u][v]['weight']

            elif self.G[u][v]['weight'] < min:
                min = self.G[u][v]['weight']

        return min, max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        min = 0
        max = 0
        for u,v in self.G.edges():
            if self.G[u][v]['weight'] > soglia:
                max +=1

            elif self.G[u][v]['weight'] < soglia:
                min += 1

        return min, max

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def ricerca_rotta_minima(self):
        dao = DAO()
        lista_cammino = dao.get_cammino()
        costo, percorso = nx.single_source_dijkstra(self.G, ...)