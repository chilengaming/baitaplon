import heapq
import networkx as nx
import matplotlib.pyplot as plt


def readGraph(filePath):
    graph = {}

    with open(filePath, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split()

            if len(data) != 3:
                continue

            u, v, w = data
            w = int(w)

            graph.setdefault(u, []).append((v, w))
            graph.setdefault(v, []).append((u, w))

    return graph


def thuatToanPrim(filePath):
    graph = readGraph(filePath)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    startNode = list(graph.keys())[0]

    visited = set([startNode])
    edges = []
    heap = []

    for v, w in graph[startNode]:
        heapq.heappush(heap, (w, startNode, v))

    graphNx = nx.Graph()

    for u in graph:
        for v, w in graph[u]:
            graphNx.add_edge(u, v, weight=w)

    pos = nx.spring_layout(graphNx, seed=42)

    plt.ion()
    plt.figure(figsize=(8, 6))

    mstEdges = []

    while heap:
        w, u, v = heapq.heappop(heap)

        if v in visited:
            continue

        visited.add(v)
        mstEdges.append((u, v))

        for nextNode, weight in graph[v]:
            if nextNode not in visited:
                heapq.heappush(heap, (weight, v, nextNode))

        plt.clf()

        edgeColors = []
        edgeWidths = []

        for edge in graphNx.edges():
            reverseEdge = (edge[1], edge[0])

            if edge in mstEdges or reverseEdge in mstEdges:
                edgeColors.append("green")
                edgeWidths.append(3)
            elif edge == (u, v) or reverseEdge == (u, v):
                edgeColors.append("red")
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

        plt.title(f"Prim: chọn cạnh {u} - {v} (w={w})")
        plt.pause(1)

    plt.ioff()
    plt.show()

    print("Cây khung nhỏ nhất:", mstEdges)