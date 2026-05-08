import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


def readCapacityGraph(filePath):
    graph = {}

    with open(filePath, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split()

            if len(data) != 3:
                continue

            u, v, w = data
            w = int(w)

            graph.setdefault(u, {})
            graph.setdefault(v, {})
            graph[u][v] = graph[u].get(v, 0) + w
            graph[v].setdefault(u, 0)

    return graph


def bfsFindPath(residualGraph, source, sink, parent):
    visited = set()
    queue = deque([source])
    visited.add(source)

    while queue:
        currentNode = queue.popleft()

        for nextNode in residualGraph[currentNode]:
            if nextNode not in visited and residualGraph[currentNode][nextNode] > 0:
                visited.add(nextNode)
                parent[nextNode] = currentNode
                queue.append(nextNode)

                if nextNode == sink:
                    return True

    return False


def drawFlowGraph(originalGraph, currentPath, title):
    graphNx = nx.DiGraph()

    for u in originalGraph:
        for v in originalGraph[u]:
            if originalGraph[u][v] > 0:
                graphNx.add_edge(u, v, weight=originalGraph[u][v])

    pos = nx.spring_layout(graphNx, seed=42)

    pathEdges = []
    for i in range(len(currentPath) - 1):
        pathEdges.append((currentPath[i], currentPath[i + 1]))

    edgeColors = []
    edgeWidths = []

    for edge in graphNx.edges():
        if edge in pathEdges:
            edgeColors.append("red")
            edgeWidths.append(4)
        else:
            edgeColors.append("gray")
            edgeWidths.append(1)

    nodeColors = []
    for node in graphNx.nodes():
        if node in currentPath:
            nodeColors.append("orange")
        else:
            nodeColors.append("lightblue")

    plt.clf()

    nx.draw(
        graphNx,
        pos,
        with_labels=True,
        node_color=nodeColors,
        edge_color=edgeColors,
        width=edgeWidths,
        node_size=1600,
        font_size=12,
        font_weight="bold",
        arrows=True,
        arrowsize=20
    )

    edgeLabels = nx.get_edge_attributes(graphNx, "weight")
    nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=edgeLabels)

    plt.title(title)
    plt.pause(1)


def thuatToanFordFulkerson(filePath):
    originalGraph = readCapacityGraph(filePath)

    if len(originalGraph) == 0:
        print("Đồ thị rỗng.")
        return

    source = input("Nhập đỉnh nguồn: ").strip()
    sink = input("Nhập đỉnh đích: ").strip()

    if source not in originalGraph:
        print("Đỉnh nguồn không tồn tại.")
        return

    if sink not in originalGraph:
        print("Đỉnh đích không tồn tại.")
        return

    residualGraph = {}

    for u in originalGraph:
        residualGraph[u] = {}
        for v in originalGraph[u]:
            residualGraph[u][v] = originalGraph[u][v]

    maxFlow = 0
    parent = {}

    plt.ion()
    plt.figure(figsize=(8, 6))

    while bfsFindPath(residualGraph, source, sink, parent):
        pathFlow = float("inf")
        currentNode = sink
        path = []

        while currentNode != source:
            path.append(currentNode)
            previousNode = parent[currentNode]
            pathFlow = min(pathFlow, residualGraph[previousNode][currentNode])
            currentNode = previousNode

        path.append(source)
        path.reverse()

        drawFlowGraph(
            originalGraph,
            path,
            "Ford-Fulkerson: đường tăng luồng " + " -> ".join(path)
        )

        maxFlow += pathFlow

        currentNode = sink
        while currentNode != source:
            previousNode = parent[currentNode]
            residualGraph[previousNode][currentNode] -= pathFlow
            residualGraph[currentNode][previousNode] += pathFlow
            currentNode = previousNode

        print("Đường tăng luồng:", " -> ".join(path), "| Luồng tăng:", pathFlow)

        parent = {}

    plt.ioff()
    plt.show()

    print("Luồng cực đại từ", source, "đến", sink, "là:", maxFlow)