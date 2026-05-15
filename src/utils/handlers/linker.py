from utils.models.utterance import Utterance
from utils.models.edge import Edge

class Linker():

    def build_edges(self, utterances: list[Utterance]) -> list[Edge]:
        edges = []
        n = len(utterances)
        for i in range(n):
            for j in range(i + 1, n):
                shared = set(utterances[i].tokens) & set(utterances[j].tokens)
                if j == i + 1 and shared:
                    edges.append(Edge(i, j, shared, "both"))
                elif j == i + 1:
                    edges.append(Edge(i, j, set(), "adjacent"))
                elif shared:
                    edges.append(Edge(i, j, shared, "lexical"))
        return edges
