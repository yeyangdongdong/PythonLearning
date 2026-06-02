"""
Python入门习题第82练：统计课程最高分最低分平均分

需求：从 course_student_grade.txt 文件中读取课程和学生成绩信息，计算并打印出每门课程的最高分、最低分和平均分。
"""
# 定义字典保存课程和学生成绩列表之间的映射关系
course_grades = {}

# 读取文件内容
with open("course_student_grade.txt", encoding="utf-8") as f:
    # 遍历文件的每一行
    for line in f.readlines():
        # 去除每行末尾的换行符
        line = line[:-1]
        # 每行按照逗号分割
        course, sid, name, grade = line.split(",")
        # 判断课程是否不存在于字典中
        if course not in course_grades:
            # 添加到字典，并初始化为空列表
            course_grades[course] = []
        # 将学生成绩添加到对应课程分数列表中
        course_grades[course].append(float(grade))


# 打印字典
# print(course_grades)

# 遍历字典的键值对
for course, grades in course_grades.items():
    # 打印结果
    print(course, max(grades), min(grades), sum(grades) / len(grades))