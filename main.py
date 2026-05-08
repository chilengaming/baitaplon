try:
    import networkx as nx
except ImportError:
    print("Chưa có networkx, đang tiến hành cài đặt...")
    import subprocess
    import sys

    subprocess.check_call([sys.executable, "-m", "pip", "install", "networkx"])

    import networkx as nx
    print("Đã cài đặt xong networkx")

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("Chưa có matplotlib, đang cài...")
    import subprocess
    import sys

    subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib"])

    import matplotlib.pyplot as plt
    print("Đã cài đặt xong matplotlib")

import os
from chuc_nang_1 import veDoThi
from chuc_nang_2 import luuDoThi
from chuc_nang_3 import timDuongDiNganNhat
from chuc_nang_4 import duyetBfs
from chuc_nang_5 import duyetDfs
from chuc_nang_6 import kiemTraDoThiHaiPhia
from chuc_nang_7 import chuyenDoiBieuDien
from chuc_nang_8 import thuatToanPrim
from chuc_nang_9 import thuatToanKruskal
from chuc_nang_10 import thuatToanFordFulkerson
from chuc_nang_11 import thuatToanFleury
from chuc_nang_12 import thuatToanHierholzer

def clearScreen():
    os.system("cls" if os.name == "nt" else "clear")


def pauseScreen():
    input("\nNhấn Enter để quay lại menu...")


def showMenu():
    clearScreen()
    print("========== ỨNG DỤNG XỬ LÝ ĐỒ THỊ ==========")
    print("1. Vẽ đồ thị trực quan")
    print("2. Lưu đồ thị")
    print("3. Tìm đường đi ngắn nhất")
    print("4. Duyệt đồ thị BFS")
    print("5. Duyệt đồ thị DFS")
    print("6. Kiểm tra đồ thị 2 phía")
    print("7. Chuyển đổi biểu diễn đồ thị")
    print("8. Thuật toán Prim")
    print("9. Thuật toán Kruskal")
    print("10. Thuật toán Ford-Fulkerson")
    print("11. Thuật toán Fleury")
    print("12. Thuật toán Hierholzer")
    print("0. Thoát")
    print("===========================================")


def runFunction(choice):
    try:
        if choice == "1":
            from chuc_nang_1 import veDoThi
            veDoThi("data.txt")

        elif choice == "2":
            from chuc_nang_2 import luuDoThi
            luuDoThi("data.txt")

        elif choice == "3":
            from chuc_nang_3 import timDuongDiNganNhat
            timDuongDiNganNhat("data.txt")

        elif choice == "4":
            from chuc_nang_4 import duyetBfs
            duyetBfs("data.txt")

        elif choice == "5":
            from chuc_nang_5 import duyetDfs
            duyetDfs("data.txt")

        elif choice == "6":
            from chuc_nang_6 import kiemTraDoThiHaiPhia
            kiemTraDoThiHaiPhia("data.txt")

        elif choice == "7":
            from chuc_nang_7 import chuyenDoiBieuDien
            chuyenDoiBieuDien("data.txt")

        elif choice == "8":
            from chuc_nang_8 import thuatToanPrim
            thuatToanPrim("data.txt")

        elif choice == "9":
            from chuc_nang_9 import thuatToanKruskal
            thuatToanKruskal("data.txt")

        elif choice == "10":
            from chuc_nang_10 import thuatToanFordFulkerson
            thuatToanFordFulkerson("data.txt")

        elif choice == "11":
            from chuc_nang_11 import thuatToanFleury
            thuatToanFleury("data.txt")

        elif choice == "12":
            from chuc_nang_12 import thuatToanHierholzer
            thuatToanHierholzer("data.txt")

        else:
            print("Lựa chọn không hợp lệ.")

    except ModuleNotFoundError:
        print("Chức năng này chưa có file code.")
    except ImportError:
        print("Tên hàm trong file chức năng chưa đúng.")
    except FileNotFoundError:
        print("Không tìm thấy file data.txt.")
    except Exception as error:
        print(f"Đã xảy ra lỗi: {error}")


def main():
    while True:
        showMenu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "0":
            print("Đã thoát chương trình.")
            break

        runFunction(choice)
        pauseScreen()


if __name__ == "__main__":
    main()