"""
Python入门习题第84练：批量合并文本文件

需求：编写一个程序，用于将指定目录下所有 .txt 文件的内容合并到一个新的文件中，每个文件的内容之间使用换行符分隔。
"""
import os    # 导入 os 模块，用于文件和目录操作

# 目标目录路径
data_dir = "datas/many_texts"

# 定义列表保存文件内容
contents = []

# 遍历目标目录下的所有文件和目录
for file in os.listdir((data_dir)):
    # 构建文件的完整路径
    file_path = f"{data_dir}/{file}"
    # print(file_path)
    # 检查是否是一个普通文件且为.txt文件
    if os.path.isfile(file_path) and file.endswith(".txt"):
        # print(file_path)
        # 读取文件内容
        with open(file_path, encoding="utf-8") as f:
            # 将读取到的内容添加到列表 contents 中
            contents.append(f.read())

print(contents)
# 将列表中的所有内容合并为一个字符串，每个文件内容之间使用换行符\n分隔
final_content = "\n\n".join(contents)

# 将合并后的字符串写入到新文件中
with open("datas/many_texts.txt", "w", encoding="utf-8") as f:
    f.write(final_content)