class Book:
    def __init__(self, title, author, price, is_borrowed=False):
        self.title = title
        self.author = author
        self.price = price
        self.is_borrowed = is_borrowed

    def __str__(self):
        status = "已借出" if self.is_borrowed else "未借出"
        return f"《{self.title}》 | 作者：{self.author} | 价格：¥{self.price:.2f} | 状态：{status}"

    def borrow(self):
        if self.is_borrowed:
            print(f"借书失败：《{self.title}》已借出，不能重复借出。")
            return False
        self.is_borrowed = True
        print(f"借书成功：《{self.title}》")
        return True

    def return_book(self):
        if not self.is_borrowed:
            print(f"还书失败：《{self.title}》未被借出，不能重复归还。")
            return False
        self.is_borrowed = False
        print(f"还书成功：《{self.title}》")
        return True

class Library:

    total_books = 0 

    def __init__(self, name="图书馆"):
        self.name = name
        self.books = [] 

    def add_book(self, book):
        self.books.append(book)
        Library.total_books += 1
        print(f"入库：《{book.title}》")

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def show_all(self):
        print(f"\n--- {self.name}全部图书（共 {len(self.books)} 本）---")
        if not self.books:
            print("（暂无图书）")
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book}")  

def main():
    lib = Library("主馆")

    print("--- 添加图书 ---")
    for book in [
        Book("Python程序设计", "张三", 59.80),
        Book("数据结构", "李四", 45.00),
        Book("计算机网络", "王五", 68.50),
        Book("线性代数", "赵六", 32.00),
        Book("人工智能导论", "钱七", 79.90),
    ]:
        lib.add_book(book)

    lib.show_all()

    print("\n--- 借书演示 ---")
    b1 = lib.find_book("数据结构")
    b1.borrow()
    b1.borrow()
    lib.find_book("计算机网络").borrow()

    print("\n--- 还书演示 ---")
    b1.return_book()
    b1.return_book()

    print("\n--- 查找演示 ---")
    found = lib.find_book("线性代数")
    print("查找《线性代数》：", "成功 → " + str(found) if found else "失败")
    missing = lib.find_book("编译原理")
    print("查找《编译原理》：", "成功 → " + str(missing) if missing else "失败 → 返回 None")

    borrowed = [b for b in lib.books if b.is_borrowed]
    print("\n--- 统计 ---")
    print(f"当前已借出：{len(borrowed)} 本")
    for b in borrowed:
        print("  " + str(b))
    print(f"未借出：{len(lib.books) - len(borrowed)} 本")
    print(f"Library.total_books（类属性统计图书总数）：{Library.total_books}")

if __name__ == "__main__":
    main()