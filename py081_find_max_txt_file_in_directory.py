"""
Python入门习题第81练：递归搜索目录找出最大文本文件

需求：编写一个程序，搜索指定目录（含其子目录）内的所有 .txt 文件，并找出其中最大的文件及其大小。
"""
import os    # 导入 os 模块，用于文件和目录操作

# 设置要搜索的目录路径
search_dir = r"D:\tools\Python"

# 定义列表保存找到的文件及其大小
result_files = []

# 遍历指定目录及其所有子目录(递归搜索目录)
for root, dirs, files in os.walk(search_dir):
    # print(root, dirs, files)

    # 遍历当前目录下的所有文件
    for file in files:
        # 判断文件是否以 .txt 结尾
        if file.endswith(".txt"):
            # 构造文件的完整路径
            file_path = f"{root}/{file}"
            # 获取文件大小（以字节为单位），然后除以 1024 转换为 KB（千字节）
            file_size_kb = os.path.getsize(file_path) / 1024
            # 将文件路径和大小作为一个元组添加到列表中
            result_files.append((file_path, file_size_kb))


# 根据文件大小（以KB为单位）对列表进行排序
sorted_files = sorted(result_files, key=lambda x: x[1], reverse=True)

# 打印排序后的第一个元素（即最大文件）
print(sorted_files[0])