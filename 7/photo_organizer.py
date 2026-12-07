import os

PREFIX = "20261205_"
PHOTOS_DIR = "photos"
BACKUP_DIR = "backup"

def count_files(directory):
    """统计目录中的普通文件个数。"""
    if not os.path.isdir(directory):
        return 0
    return sum(
        1
        for name in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, name))
    )


def split_name(filename):
    """用 splitext 拆出主文件名和扩展名，并提取序号。"""
    stem, ext = os.path.splitext(filename)
    if stem.startswith(PREFIX) and stem[len(PREFIX):].isdigit():
        serial = stem[len(PREFIX):]
    else:
        serial = "".join(char for char in stem if char.isdigit())
    return stem, ext, serial


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    print(f"工作目录：{os.getcwd()}")

    print("\n[1] 创建 photos 目录并生成测试文件")
    if not os.path.exists(PHOTOS_DIR):
        os.mkdir(PHOTOS_DIR)
        print(f"已创建目录：{PHOTOS_DIR}")
    else:
        print(f"目录已存在：{PHOTOS_DIR}")

    existing = os.listdir(PHOTOS_DIR)
    already_renamed = any(
        name.lower().endswith(".jpg") and name.startswith(PREFIX)
        for name in existing
    )

    if already_renamed:
        print("检测到已重命名的照片，跳过测试文件生成。")
    else:
        for i in range(1, 9):
            file_path = os.path.join(PHOTOS_DIR, f"img{i}.jpg")
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(f"这是第 {i} 张测试照片。\n")
            print(f"已生成：{file_path}")

    photos_before = count_files(PHOTOS_DIR)

    print("\n[2] 批量重命名 photos 中的 .jpg 文件")
    for filename in sorted(os.listdir(PHOTOS_DIR)):
        stem, ext, serial = split_name(filename)
        if ext.lower() != ".jpg":
            continue

        old_path = os.path.join(PHOTOS_DIR, filename)
        if not os.path.isfile(old_path):
            continue
        if not serial:
            print(f"跳过（未找到序号）：{filename}")
            continue

        new_name = f"{PREFIX}{serial}{ext.lower()}"
        new_path = os.path.join(PHOTOS_DIR, new_name)

        if filename == new_name:
            print(f"无需重命名：{filename}")
            continue
        if os.path.exists(new_path):
            print(f"跳过（目标已存在）：{filename} -> {new_name}")
            continue

        os.rename(old_path, new_path)
        print(f"已重命名：{filename} -> {new_name}")

    backup_before = count_files(BACKUP_DIR)

    print("\n[3] 创建 backup 目录并备份 photos 中的文件")
    if not os.path.exists(BACKUP_DIR):
        os.mkdir(BACKUP_DIR)
        print(f"已使用 os.mkdir 创建目录：{BACKUP_DIR}")
    else:
        print(f"目录已存在：{BACKUP_DIR}，将覆盖同名文件。")

    for filename in sorted(os.listdir(PHOTOS_DIR)):
        source_path = os.path.join(PHOTOS_DIR, filename)
        if not os.path.isfile(source_path):
            continue

        with open(source_path, "r", encoding="utf-8") as source:
            content = source.read()

        target_path = os.path.join(BACKUP_DIR, filename)
        with open(target_path, "w", encoding="utf-8") as target:
            target.write(content)

        print(f"已备份：{filename}")

    backup_after_copy = count_files(BACKUP_DIR)

    print("\n[4] 删除 backup 中序号为奇数的文件")
    for filename in sorted(os.listdir(BACKUP_DIR)):
        stem, ext, serial = split_name(filename)
        if ext.lower() != ".jpg" or not serial.isdigit():
            continue

        if int(serial) % 2 == 1:
            file_path = os.path.join(BACKUP_DIR, filename)
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"已删除：{file_path}")
            else:
                print(f"文件不存在，跳过：{file_path}")

    remaining = sorted(
        name
        for name in os.listdir(BACKUP_DIR)
        if os.path.isfile(os.path.join(BACKUP_DIR, name))
    )
    print(f"backup 剩余文件列表：{remaining}")

    photos_after = count_files(PHOTOS_DIR)
    backup_after = count_files(BACKUP_DIR)

    print("\n[5] 文件个数统计")
    print(
        f"处理前：photos = {photos_before} 个文件，"
        f"backup = {backup_before} 个文件"
    )
    print(
        f"备份完成时：photos = {photos_after} 个文件，"
        f"backup = {backup_after_copy} 个文件"
    )
    print(
        f"处理后：photos = {photos_after} 个文件，"
        f"backup = {backup_after} 个文件"
    )

if __name__ == "__main__":
    main()
