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


def getOddVertices(graph):
    oddVertices = []

    for node in graph:
        if len(graph[node]) % 2 != 0:
            oddVertices.append(node)

    return oddVertices


def removeEdge(graph, u, v):
    for item in graph[u]:
        if item[0] == v:
            graph[u].remove(item)
            break

    for item in graph[v]:
        if item[0] == u:
            graph[v].remove(item)
            break


def drawStep(originalEdges, usedEdges, currentEdge, title):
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
        elif edge in usedEdges or reverseEdge in usedEdges:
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


def thuatToanHierholzer(filePath):
    graph = readGraph(filePath)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    oddVertices = getOddVertices(graph)

    if len(oddVertices) != 0 and len(oddVertices) != 2:
        print("Đồ thị không có đường đi hoặc chu trình Euler.")
        return

    if len(oddVertices) == 2:
        startNode = oddVertices[0]
    else:
        startNode = list(graph.keys())[0]

    originalEdges = []

    for u in graph:
        for v, w in graph[u]:
            if (v, u, w) not in originalEdges:
                originalEdges.append((u, v, w))

    stack = [startNode]
    path = []
    usedEdges = []

    plt.ion()
    plt.figure(figsize=(8, 6))

    while stack:
        currentNode = stack[-1]

        if len(graph[currentNode]) > 0:
            nextNode, weight = graph[currentNode][0]
            usedEdges.append((currentNode, nextNode))

            drawStep(
                originalEdges,
                usedEdges,
                (currentNode, nextNode),
                "Hierholzer đang đi cạnh " + currentNode + " - " + nextNode
            )

            removeEdge(graph, currentNode, nextNode)
            stack.append(nextNode)
        else:
            path.append(stack.pop())

    path.reverse()

    plt.ioff()
    plt.show()

    print("Đường đi Euler theo Hierholzer:", " -> ".join(path))