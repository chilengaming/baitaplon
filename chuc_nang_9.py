import networkx as nx
import matplotlib.pyplot as plt


def readGraph(filePath):
    edges = []
    vertices = set()

    with open(filePath, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split()

            if len(data) != 3:
                continue

            u, v, w = data
            w = int(w)

            edges.append((w, u, v))
            vertices.add(u)
            vertices.add(v)

    return edges, list(vertices)


class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return False

        self.parent[rootY] = rootX
        return True


def thuatToanKruskal(filePath):
    edges, vertices = readGraph(filePath)

    if len(vertices) == 0:
        print("Đồ thị rỗng.")
        return

    edges.sort()

    uf = UnionFind(vertices)
    mstEdges = []

    graphNx = nx.Graph()

    for w, u, v in edges:
        graphNx.add_edge(u, v, weight=w)

    pos = nx.spring_layout(graphNx, seed=42)

    plt.ion()
    plt.figure(figsize=(8, 6))

    for w, u, v in edges:
        plt.clf()

        if uf.union(u, v):
            mstEdges.append((u, v))
            color = "green"
        else:
            color = "red"

        edgeColors = []
        edgeWidths = []

        for edge in graphNx.edges():
            reverseEdge = (edge[1], edge[0])

            if edge in mstEdges or reverseEdge in mstEdges:
                edgeColors.append("green")
                edgeWidths.append(3)
            elif edge == (u, v) or reverseEdge == (u, v):
                edgeColors.append(color)
                edgeWidths.append(4)
            else:
                edgeColors.append("gray")
                edgeWidths.append(1)

        nx.draw(graphNx, pos, with_labels=True,
                edge_color=edgeColors,
                width=edgeWidths,
                node_color="lightblue",
                node_size=1500)

        labels = nx.get_edge_attributes(graphNx, "weight")
        nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=labels)

        plt.title(f"Kruskal xét cạnh {u} - {v} (w={w})")
        plt.pause(1)

    plt.ioff()
    plt.show()

    print("Cây khung nhỏ nhất:", mstEdges)