"""
Python入门习题第72练：实现简单版学生成绩管理系统

需求：实现一个简单的学生成绩管理系统。这个系统允许我们添加学生、记录学生成绩，并计算每个学生的平均成绩。
"""


# 定义学生类
class Student:
    """用于表示一个学生及其成绩列表"""
    def __init__(self, name):
        self.name = name    # 学生姓名
        self.grades = []    # 学生成绩列表，初始化为空

    def add_grade(self, grade):
        """
        作用：添加成绩到学生成绩列表。

        参数：grade(要添加的成绩)

        返回值：无
        """
        self.grades.append(grade)

    def average_grade(self):
        """
        作用：计算学生的平均成绩。

        参数：无

        返回值：平均成绩 或 0(没有成绩)
        """
        # 判断是否没有成绩
        if not self.grades:
            # 返回 0 并结束方法运行
            return 0
        # 返回平均成绩
        return sum(self.grades) / len(self.grades)

# 定义学生成绩管理类
class StudentGradeManager:
    """用于管理学生及其成绩"""
    def __init__(self):
        """初始化学生成绩管理对象"""
        self.students = {}    # 学生列表，初始化为空字典，键为学生姓名

    def add_student(self, name):
        """
        作用：添加学生。

        参数：name(要添加的学生名称)

        返回值：无
        """
        # 判断学生是否不存在
        if name not in self.students:
            # 添加到学生列表
            self.students[name] = Student(name)
        else:
            print(f"学生 {name} 已存在！")

    def get_student(self, name):
        """
        作用：通过名称查找学生。

        参数：name(要查找的学生姓名)

        返回值：student(学生对象) 或 None(没有找到)
        """
        return self.students.get(name)

    def add_grade_to_student(self, name, grade):
        """
        作用：给学生添加成绩。

        参数：name(要添加的学生名称)、grade(要添加的成绩)

        返回值：无
        """
        # 通过姓名查找学生
        student = self.get_student(name)
        # 判断学生是否存在
        if student:
            # 给学生添加成绩
            student.add_grade(grade)
        else:
            print(f"学生 {name} 不存在！")

    def show_average_grades(self):
        """
        作用：查看所有学生的平均成绩。

        参数：无

        返回值：无
        """
        # 遍历学生列表
        for name, student in self.students.items():
            print(f"{name} 的平均成绩为：{student.average_grade():.2f}")


# 示例使用
# 实例化对象
manager = StudentGradeManager()

# 添加学生
manager.add_student("bingbing")
manager.add_student("susu")
manager.add_student("ziyi")

# 给学生添加成绩
manager.add_grade_to_student("bingbing", 90)
manager.add_grade_to_student("bingbing", 85)
manager.add_grade_to_student("susu", 78)
manager.add_grade_to_student("susu", 88)
manager.add_grade_to_student("susu", 69)

# 查看平均成绩
manager.show_average_grades()