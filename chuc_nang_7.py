def readEdgeList(filePath, isDirected=False):
    edges = []
    vertices = set()

    with open(filePath, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split()

            if len(data) != 3:
                continue

            u, v, w = data
            w = int(w)

            edges.append((u, v, w))
            vertices.add(u)
            vertices.add(v)

            if not isDirected:
                edges.append((v, u, w))

    return edges, sorted(vertices)


def edgeListToAdjacencyList(edges, vertices):
    adjacencyList = {}

    for vertex in vertices:
        adjacencyList[vertex] = []

    for u, v, w in edges:
        adjacencyList[u].append((v, w))

    return adjacencyList


def adjacencyListToMatrix(adjacencyList, vertices):
    index = {}

    for i in range(len(vertices)):
        index[vertices[i]] = i

    matrix = []

    for i in range(len(vertices)):
        row = []
        for j in range(len(vertices)):
            row.append(0)
        matrix.append(row)

    for u in adjacencyList:
        for v, w in adjacencyList[u]:
            matrix[index[u]][index[v]] = w

    return matrix


def matrixToAdjacencyList(matrix, vertices):
    adjacencyList = {}

    for i in range(len(vertices)):
        adjacencyList[vertices[i]] = []

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] != 0:
                adjacencyList[vertices[i]].append((vertices[j], matrix[i][j]))

    return adjacencyList


def adjacencyListToEdgeList(adjacencyList, isDirected=False):
    edges = []
    existedEdges = set()

    for u in adjacencyList:
        for v, w in adjacencyList[u]:
            if isDirected:
                edges.append((u, v, w))
            else:
                edgeKey = tuple(sorted([u, v]))

                if edgeKey not in existedEdges:
                    existedEdges.add(edgeKey)
                    edges.append((u, v, w))

    return edges


def printAdjacencyList(adjacencyList):
    print("\nDanh sách kề:")
    for u in adjacencyList:
        print(u + ":", adjacencyList[u])


def printMatrix(matrix, vertices):
    print("\nMa trận kề:")
    print("   ", end="")
    for vertex in vertices:
        print(vertex, end="  ")
    print()

    for i in range(len(matrix)):
        print(vertices[i], matrix[i])


def printEdgeList(edges):
    print("\nDanh sách cạnh:")
    for u, v, w in edges:
        print(u, v, w)


def chuyenDoiBieuDien(filePath):
    isDirected = input("Đồ thị có hướng? (y/n): ").strip().lower() == "y"

    edges, vertices = readEdgeList(filePath, isDirected)

    if len(vertices) == 0:
        print("Đồ thị rỗng.")
        return

    adjacencyList = edgeListToAdjacencyList(edges, vertices)
    matrix = adjacencyListToMatrix(adjacencyList, vertices)
    newAdjacencyList = matrixToAdjacencyList(matrix, vertices)
    newEdgeList = adjacencyListToEdgeList(newAdjacencyList, isDirected)

    printEdgeList(adjacencyListToEdgeList(adjacencyList, isDirected))
    printAdjacencyList(adjacencyList)
    printMatrix(matrix, vertices)
    printAdjacencyList(newAdjacencyList)
    printEdgeList(newEdgeList)