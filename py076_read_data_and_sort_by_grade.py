"""
Python入门习题第76练：读取学生数据并按成绩排序

需求：从 students_grade_file.txt 文件中读取学生数据(学号、姓名、成绩)，并根据成绩进行排序。
"""
# 定义函数
def read_file():
    """
    作用：从文件中读取学生成绩数据。

    参数：无

    返回值：学生数据列表，每一个元素是一个包含学号、姓名、成绩的列表
    """
    # 定义列表保存读取的数据
    result = []
    # 读取文件内容
    with open("students_grade_file.txt", 'r', encoding="utf-8") as f:
        # 遍历文件的每一行
        for line in f.readlines():
            # 去除每行末尾的换行符
            line = line[:-1]
            # 每行按照,分割，并将结果作为子列表保存到列表 result 中
            result.append(line.split(","))
    # 返回包含所有学生数据的列表
    return result

def sort_grades(data):
    """
    作用：对学生数据列表根据成绩进行排序。

    参数：data(包含学生数据的列表)

    返回值：排序后的学生数据列表
    """
    return sorted(data, key=lambda x: int(x[2]), reverse=True)   # 按照成绩降序排列


def write_file(data):
    """
    作用：将排序后的学生数据写入文件。

    参数：data(排序后的学生数据列表)

    返回值：无
    """
    with open("students_grade_sort_file.txt", "w", encoding="utf-8") as f:
        # 遍历排序后的学生数据列表
        for d in data:
            # print(d)
            # str.join(序列)：将序列中的元素以指定的字符串连接生成一个新的字符串
            # print(".".join(["123", "456", "789"]))
            # 将子列表转换为逗号分隔的字符串，并写入文件
            f.write(",".join(d) + "\n")

# 读取文件内容
data = read_file()
# print("读取文件内容：", data)

# 对数据进行排序
data = sort_grades(data)
# print("成绩排序后内容：", data)

# 将排序后的数据写入新文件
write_file(data)
