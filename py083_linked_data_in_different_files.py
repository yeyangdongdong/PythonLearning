"""
Python入门习题第83练：不同文件的数据关联

需求：编写一个程序，从 course_teacher.txt 和 course_student_grade.txt 两个文本文件中读取信息，
并打印出包含课程名称、教师姓名、学生学号、学生姓名和学生成绩的完整信息。
"""
# 定义字典保存课程和教师之间的映射关系
course_teacher = {}

# 读取文件内容
with open("course_teacher.txt", encoding="utf-8") as f:
    # 遍历文件的每一行
    for line in f.readlines():
        # 去除每行末尾的换行符
        line = line[:-1]
        course, teacher = line.split(",")
        # print(course, teacher)
        # 添加到字典中
        course_teacher[course] = teacher

# # 打印字典
# print(course_teacher)

# 读取文件内容
with open("course_student_grade.txt", encoding="utf-8") as f:
    # 遍历文件中的每一行
    for line in f.readlines():
        # 去除每行末尾的换行符
        line = line[:-1]
        # 每行按照逗号隔开
        course, sid, name, grade = line.split(",")
        # print(course, sid, name, grade)
        # 从字典中获取对应课程的教师姓名
        teacher = course_teacher.get(course)
        # 打印结果
        print(course, teacher, sid, name, grade)