import heapq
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


def dijkstra(graph, startNode, endNode):
    distances = {}
    previous = {}

    for node in graph:
        distances[node] = float("inf")
        previous[node] = None

    distances[startNode] = 0
    priorityQueue = [(0, startNode)]

    while priorityQueue:
        currentDistance, currentNode = heapq.heappop(priorityQueue)

        if currentDistance > distances[currentNode]:
            continue

        if currentNode == endNode:
            break

        for nextNode, weight in graph[currentNode]:
            newDistance = currentDistance + weight

            if newDistance < distances[nextNode]:
                distances[nextNode] = newDistance
                previous[nextNode] = currentNode
                heapq.heappush(priorityQueue, (newDistance, nextNode))

    if distances[endNode] == float("inf"):
        return None, float("inf")

    shortestPath = []
    currentNode = endNode

    while currentNode is not None:
        shortestPath.append(currentNode)
        currentNode = previous[currentNode]

    shortestPath.reverse()

    return shortestPath, distances[endNode]


def drawShortestPath(graph, shortestPath, totalDistance, isDirected):
    graphNx = nx.DiGraph() if isDirected else nx.Graph()

    for u in graph:
        for v, w in graph[u]:
            graphNx.add_edge(u, v, weight=w)

    pos = nx.spring_layout(graphNx, seed=42)

    pathEdges = []

    for i in range(len(shortestPath) - 1):
        pathEdges.append((shortestPath[i], shortestPath[i + 1]))

    nodeColors = []

    for node in graphNx.nodes():
        if node in shortestPath:
            nodeColors.append("orange")
        else:
            nodeColors.append("lightblue")

    edgeColors = []
    edgeWidths = []

    for edge in graphNx.edges():
        reverseEdge = (edge[1], edge[0])

        if isDirected:
            isPathEdge = edge in pathEdges
        else:
            isPathEdge = edge in pathEdges or reverseEdge in pathEdges

        if isPathEdge:
            edgeColors.append("red")
            edgeWidths.append(4)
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
        arrows=isDirected,
        arrowsize=20
    )

    edgeLabels = nx.get_edge_attributes(graphNx, "weight")
    nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=edgeLabels)

    title = "Đường đi ngắn nhất: " + " -> ".join(shortestPath)
    title += "\nTổng trọng số: " + str(totalDistance)

    plt.title(title)
    plt.show()


def timDuongDiNganNhat(filePath):
    isDirected = input("Đồ thị có hướng? (y/n): ").strip().lower() == "y"
    graph = readGraph(filePath, isDirected)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    startNode = input("Nhập đỉnh bắt đầu: ").strip()
    endNode = input("Nhập đỉnh kết thúc: ").strip()

    if startNode not in graph:
        print("Đỉnh bắt đầu không tồn tại.")
        return

    if endNode not in graph:
        print("Đỉnh kết thúc không tồn tại.")
        return

    shortestPath, totalDistance = dijkstra(graph, startNode, endNode)

    if shortestPath is None:
        print("Không tìm thấy đường đi từ", startNode, "đến", endNode)
        return

    print("Đường đi ngắn nhất:", " -> ".join(shortestPath))
    print("Tổng trọng số:", totalDistance)

    drawShortestPath(graph, shortestPath, totalDistance, isDirected)