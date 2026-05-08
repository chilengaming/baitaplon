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


def isBipartite(graph):
    color = {}

    for startNode in graph:
        if startNode not in color:
            queue = deque([startNode])
            color[startNode] = 0

            while queue:
                currentNode = queue.popleft()

                for nextNode, weight in graph[currentNode]:
                    if nextNode not in color:
                        color[nextNode] = 1 - color[currentNode]
                        queue.append(nextNode)
                    elif color[nextNode] == color[currentNode]:
                        return False, color

    return True, color


def kiemTraDoThiHaiPhia(filePath):
    isDirected = input("Đồ thị có hướng? (y/n): ").strip().lower() == "y"
    graph = readGraph(filePath, isDirected)

    if len(graph) == 0:
        print("Đồ thị rỗng.")
        return

    result, color = isBipartite(graph)

    if result:
        groupOne = []
        groupTwo = []

        for node in color:
            if color[node] == 0:
                groupOne.append(node)
            else:
                groupTwo.append(node)

        print("Đồ thị là đồ thị 2 phía.")
        print("Tập đỉnh 1:", groupOne)
        print("Tập đỉnh 2:", groupTwo)
    else:
        print("Đồ thị không phải là đồ thị 2 phía.")