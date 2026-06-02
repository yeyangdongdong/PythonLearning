"""
Python入门习题第89练：CSV 文件备份

需求：从 人员信息.csv 文件中读取内容，并将其完整复制到另一个 CSV 文件中。
"""
import csv    # 导入 csv 模块，用于处理 CSV 文件

# 读取文件内容
with open("人员信息.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    # 将每一行保存到 data 列表中
    data = [row for row in reader]


# 往文件中写入内容
with open("人员信息[备份].csv", "w", newline="", encoding="utf-8") as f:    # newline：控制换行符的处理。
    writer = csv.writer(f)
    # 将 data 列表中的所有行写入文件
    writer.writerows(data)
