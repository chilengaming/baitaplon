import networkx as nx
import matplotlib.pyplot as plt


def readGraph(filePath, isDirected=False):
    graph = {}

    with open(filePath, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split()

            if len(data) != 3:
                continue

            u, v, w = data
            w = int(w)

            graph.setdefault(u, []).append((v, w))
            graph.setdefault(v, [])

            if not isDirected:
                graph[v].append((u, w))

    return graph


def veDoThi(filePath):
    isDirected = input("Đồ thị có hướng? (y/n): ").strip().lower() == "y"
    graph = readGraph(filePath, isDirected)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    graphNx = nx.DiGraph() if isDirected else nx.Graph()

    for u in graph:
        for v, w in graph[u]:
            graphNx.add_edge(u, v, weight=w)

    pos = nx.spring_layout(graphNx, seed=42)

    nx.draw(
        graphNx,
        pos,
        with_labels=True,
        node_color="lightblue",
        edge_color="gray",
        node_size=1600,
        font_size=12,
        font_weight="bold",
        arrows=isDirected,
        arrowsize=20
    )

    edgeLabels = nx.get_edge_attributes(graphNx, "weight")
    nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=edgeLabels)

    if isDirected:
        plt.title("Đồ thị có hướng từ file data.txt")
    else:
        plt.title("Đồ thị vô hướng từ file data.txt")

    plt.show()