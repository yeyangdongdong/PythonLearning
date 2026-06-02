"""
Python入门习题第10练：学生成绩排序

需求：给定一个学生信息列表，根据学生的成绩进行排序。
"""
# 原始列表
students = [
    {'sno': 101, 'sname': "小张", 'sgrade': 88},
    {'sno': 102, 'sname': "小王", 'sgrade': 77},
    {'sno': 103, 'sname': "小李", 'sgrade': 99},
    {'sno': 104, 'sname': "小赵", 'sgrade': 66}
]

# 结合匿名函数简化代码：lambda 形参: 返回值
# 根据学生成绩排序
# students_sort = sorted(students, key=lambda x: x["sgrade"])                # 升序排列
students_sort = sorted(students, key=lambda x: x["sgrade"], reverse=True)    # 降序排列
# 注意：匿名函数只能实现简单的逻辑。如果一个函数有一个返回值，并且只有一句代码，可以使用lambda简化。
# 一般而言，匿名函数调用次数很少，基本上就只调用依次。

# 打印结果
print(f"原列表：{students}")
print(f"排序后列表：{students_sort}")




