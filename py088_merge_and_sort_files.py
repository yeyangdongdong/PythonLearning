"""
Python入门习题第88练：合并并排序文件内容

需求：有两个磁盘文件 test1.txt 和 test2.txt，各自存储着一行字母。要求将这两个文件中的字母合并，并按字母顺序进行排序，然后将排序后的结果写入到一个新的文件 test3.txt 中。
"""
# 定义函数
def read_file(file_path):
    """
    作用：读取指定文件的内容并返回。

    参数：file_path(要读取的文件路径)

    返回值：文件内容
    """
    # 读取文件内容
    with open(file_path, encoding="utf-8") as f:
        content = f.read()

    # 返回读取到的内容
    return content

# 调用函数并接收返回值
content1 = read_file("test1.txt")
content2 = read_file("test2.txt")

# 合并内容
combined_content = content1 + content2
sorted_content = "".join(sorted(combined_content))

# 写入新文件
with open("test3.txt", "w", encoding="utf-8") as f:
    f.write(sorted_content)
