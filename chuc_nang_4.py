import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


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


def createNxGraph(graph, isDirected=False):
    graphNx = nx.DiGraph() if isDirected else nx.Graph()

    for u in graph:
        for v, w in graph[u]:
            graphNx.add_edge(u, v, weight=w)

    return graphNx


def drawStep(graphNx, pos, visitedNodes, currentNode, currentEdge, resultEdges, title):
    plt.clf()

    nodeColors = []
    for node in graphNx.nodes():
        if node == currentNode:
            nodeColors.append("orange")
        elif node in visitedNodes:
            nodeColors.append("lightgreen")
        else:
            nodeColors.append("lightblue")

    edgeColors = []
    edgeWidths = []

    for edge in graphNx.edges():
        reverseEdge = (edge[1], edge[0])

        if edge == currentEdge or reverseEdge == currentEdge:
            edgeColors.append("red")
            edgeWidths.append(4)
        elif edge in resultEdges or reverseEdge in resultEdges:
            edgeColors.append("green")
            edgeWidths.append(3)
        else:
            edgeColors.append("gray")
            edgeWidths.append(1)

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
        arrows=graphNx.is_directed()
    )

    edgeLabels = nx.get_edge_attributes(graphNx, "weight")
    nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=edgeLabels)

    plt.title(title)
    plt.pause(0.8)


def duyetBfs(filePath):
    isDirected = input("Đồ thị có hướng? (y/n): ").strip().lower() == "y"
    graph = readGraph(filePath, isDirected)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    startNode = input("Nhập đỉnh bắt đầu BFS: ").strip()

    if startNode not in graph:
        print("Đỉnh bắt đầu không tồn tại.")
        return

    graphNx = createNxGraph(graph, isDirected)
    pos = nx.spring_layout(graphNx, seed=42)

    visitedNodes = set()
    queue = deque([startNode])
    result = []
    resultEdges = []

    plt.ion()
    plt.figure(figsize=(8, 6))

    while queue:
        currentNode = queue.popleft()

        if currentNode in visitedNodes:
            continue

        visitedNodes.add(currentNode)
        result.append(currentNode)

        drawStep(graphNx, pos, visitedNodes, currentNode, None, resultEdges, "BFS đang xét đỉnh " + currentNode)

        for nextNode, weight in graph[currentNode]:
            if nextNode not in visitedNodes and nextNode not in queue:
                currentEdge = (currentNode, nextNode)
                resultEdges.append(currentEdge)
                queue.append(nextNode)

                drawStep(graphNx, pos, visitedNodes, currentNode, currentEdge, resultEdges, "BFS đang xét cạnh " + currentNode + " - " + nextNode)

    plt.ioff()
    plt.show()

    print("Thứ tự duyệt BFS:", " -> ".join(result))