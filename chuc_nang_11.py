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


def removeEdge(graph, u, v):
    for item in graph[u]:
        if item[0] == v:
            graph[u].remove(item)
            break

    for item in graph[v]:
        if item[0] == u:
            graph[v].remove(item)
            break


def addEdge(graph, u, v, w):
    graph[u].append((v, w))
    graph[v].append((u, w))


def dfsCount(graph, startNode, visited):
    visited.add(startNode)
    count = 1

    for nextNode, weight in graph[startNode]:
        if nextNode not in visited:
            count += dfsCount(graph, nextNode, visited)

    return count


def isBridge(graph, u, v, w):
    if len(graph[u]) == 1:
        return False

    visited = set()
    countBefore = dfsCount(graph, u, visited)

    removeEdge(graph, u, v)

    visited = set()
    countAfter = dfsCount(graph, u, visited)

    addEdge(graph, u, v, w)

    return countAfter < countBefore


def getOddVertices(graph):
    oddVertices = []

    for node in graph:
        if len(graph[node]) % 2 != 0:
            oddVertices.append(node)

    return oddVertices


def drawEulerStep(originalEdges, pathEdges, currentEdge, title):
    graphNx = nx.Graph()

    for u, v, w in originalEdges:
        graphNx.add_edge(u, v, weight=w)

    pos = nx.spring_layout(graphNx, seed=42)

    edgeColors = []
    edgeWidths = []

    for edge in graphNx.edges():
        reverseEdge = (edge[1], edge[0])

        if edge == currentEdge or reverseEdge == currentEdge:
            edgeColors.append("red")
            edgeWidths.append(4)
        elif edge in pathEdges or reverseEdge in pathEdges:
            edgeColors.append("green")
            edgeWidths.append(3)
        else:
            edgeColors.append("gray")
            edgeWidths.append(1)

    plt.clf()

    nx.draw(
        graphNx,
        pos,
        with_labels=True,
        node_color="lightblue",
        edge_color=edgeColors,
        width=edgeWidths,
        node_size=1600,
        font_size=12,
        font_weight="bold"
    )

    edgeLabels = nx.get_edge_attributes(graphNx, "weight")
    nx.draw_networkx_edge_labels(graphNx, pos, edge_labels=edgeLabels)

    plt.title(title)
    plt.pause(1)


def thuatToanFleury(filePath):
    graph = readGraph(filePath)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    oddVertices = getOddVertices(graph)

    if len(oddVertices) != 0 and len(oddVertices) != 2:
        print("Đồ thị không có đường đi hoặc chu trình Euler.")
        return

    if len(oddVertices) == 2:
        currentNode = oddVertices[0]
    else:
        currentNode = list(graph.keys())[0]

    originalEdges = []

    for u in graph:
        for v, w in graph[u]:
            if (v, u, w) not in originalEdges:
                originalEdges.append((u, v, w))

    path = [currentNode]
    pathEdges = []

    plt.ion()
    plt.figure(figsize=(8, 6))

    while len(graph[currentNode]) > 0:
        selectedEdge = None

        for nextNode, weight in graph[currentNode]:
            if not isBridge(graph, currentNode, nextNode, weight):
                selectedEdge = (currentNode, nextNode, weight)
                break

        if selectedEdge is None:
            nextNode, weight = graph[currentNode][0]
            selectedEdge = (currentNode, nextNode, weight)

        u, v, w = selectedEdge
        pathEdges.append((u, v))

        drawEulerStep(
            originalEdges,
            pathEdges,
            (u, v),
            "Fleury đang đi cạnh " + u + " - " + v
        )

        removeEdge(graph, u, v)
        currentNode = v
        path.append(currentNode)

    plt.ioff()
    plt.show()

    print("Đường đi Euler theo Fleury:", " -> ".join(path))