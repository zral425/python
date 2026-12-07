from pathlib import Path
import shutil

poem_file = Path("poem.txt")
backup_file = Path("poem_bak.txt")

first_three_lines = [
    '（1）掌握文件的打开、读取、写入与关闭，理解文本文件与二进制文件的差别；'
    '（2）熟练掌握 os 模块的目录操作：获取与切换工作目录、创建与删除目录、列出目录内容、重命名；'
]
last_two_lines = [
    '（3）熟练掌握 os.path 模块的路径拼接、拆分与存在性判断方法：'
    '（4）能够综合运用上述方法编写批量处理文件的小程序'
]

with poem_file.open("w", encoding="utf-8", newline="\n") as f:
    for line in first_three_lines:
        f.write(line + "\n")

with poem_file.open("a", encoding="utf-8", newline="\n") as f:
    for line in last_two_lines:
        f.write(line + "\n")

with poem_file.open("r", encoding="utf-8") as f:
    content = f.read()

text_lines = content.splitlines()
line_count = len(text_lines)
char_count = sum(len(line) for line in text_lines)

print(f"行数：{line_count}")
print(f"字符数（不含换行符）：{char_count}")
print("完整内容：")
print(content, end="" if content.endswith("\n") else "\n")

shutil.copyfile(poem_file, backup_file)
original_size = poem_file.stat().st_size
backup_size = backup_file.stat().st_size

print(f"poem.txt 字节数：{original_size}")
print(f"poem_bak.txt 字节数：{backup_size}")
print(f"两个文件的字节数是否相同：{'是' if original_size == backup_size else '否'}")