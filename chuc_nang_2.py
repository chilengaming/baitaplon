def luuDoThi(filePath):
    print("Nhập đồ thị theo dạng: a b w")
    print("Ví dụ: A B 5")
    print("Nhấn Enter ở dòng trống để kết thúc.\n")

    edges = []

    while True:
        line = input("Nhập cạnh: ").strip()

        if line == "":
            break

        data = line.split()

        if len(data) != 3:
            print("Sai định dạng. Vui lòng nhập theo dạng: a b w")
            continue

        u, v, w = data

        try:
            int(w)
        except ValueError:
            print("Trọng số w phải là số nguyên.")
            continue

        edges.append(f"{u} {v} {w}")

    if len(edges) == 0:
        print("Không có dữ liệu nào được lưu.")
        return

    with open(filePath, "w", encoding="utf-8") as file:
        for edge in edges:
            file.write(edge + "\n")

    print("Đã lưu đồ thị vào", filePath)