from pathlib import Path
import os

DEFAULT_DIR = Path("myproject")

raw_path = input("请输入要检查的路径：").strip().strip('"').strip("'")

print()
if not raw_path:
    print("未输入路径。")
else:
    path = Path(raw_path).expanduser()
    print(f"检查路径：{path}")

    if not path.exists():
        print("该路径不存在。")
    elif path.is_file():
        print("该路径存在，并且是一个文件。")
    elif path.is_dir():
        print("该路径存在，并且是一个目录。")
    else:
        print("该路径存在，但不是普通文件或目录。")

raw_dir = input(
    "\n请输入要统计的目录（直接回车使用 myproject）："
).strip().strip('"').strip("'")
target = Path(raw_dir).expanduser() if raw_dir else DEFAULT_DIR

print(f"\n统计目录：{target}")
if not target.is_dir():
    print("该目录不存在或不是目录，无法统计。")
    raise SystemExit(1)

py_files = []
for root, dirs, files in os.walk(target):
    for filename in files:
        if filename.lower().endswith(".py"):
            full_path = Path(root) / filename
            relative_path = full_path.relative_to(target).as_posix()
            py_files.append((relative_path, full_path.stat().st_size))

print(f"共找到 {len(py_files)} 个 .py 文件：")
for relative_path, size in py_files:
    print(f"  {relative_path}  {size} 字节")

py_files.sort(key=lambda item: (-item[1], item[0].lower()))

print("\n按文件大小从大到小排序：")
for relative_path, size in py_files:
    print(f"  {relative_path}  {size} 字节")

total_size = sum(size for _, size in py_files)
print(f"总字节数：{total_size}")
