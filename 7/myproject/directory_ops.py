import os

base = "myproject"
subdirs = ["src", "doc"]

# 1）创建项目目录及 src、doc 子目录
os.makedirs(base, exist_ok=True)
for name in subdirs:
    os.makedirs(os.path.join(base, name), exist_ok=True)

# 首次运行时创建 test；已重命名为 tests 后再次运行则不重复创建
old_dir = os.path.join(base, "test")
new_dir = os.path.join(base, "tests")
if not os.path.exists(old_dir) and not os.path.exists(new_dir):
    os.makedirs(old_dir)

# 2）在 src 下创建 main.py 并写入一行注释
main_py = os.path.join(base, "src", "main.py")
with open(main_py, "w", encoding="utf-8") as f:
    f.write("# 主程序入口\n")


# 3）分别输出 myproject 下的目录名和文件名
def list_entries(path):
    dirs, files = [], []
    for name in os.listdir(path):
        full_path = os.path.join(path, name)
        if os.path.isdir(full_path):
            dirs.append(name)
        else:
            files.append(name)
    print("目录：", dirs)
    print("文件：", files)


print("重命名前 myproject 的内容：")
list_entries(base)

# 4）把 test 重命名为 tests，并打印重命名后的目录列表
if os.path.exists(old_dir) and not os.path.exists(new_dir):
    os.rename(old_dir, new_dir)

print("\n重命名后 myproject 的内容：")
list_entries(base)