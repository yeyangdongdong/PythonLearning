"""
Python入门习题第68练：定义学生类

需求：定义一个学生类，用于存储学生的基本信息（如姓名、年龄、学号），并提供查询这些信息的方法。
"""
# 定义学生类
class Student:
    """用于存储学生的基本信息"""

    def __init__(self, name, age, sid):
        """初始化学生对象"""
        self.name = name    # 学生姓名
        self.age = age      # 学生年龄
        self.sid = sid      # 学生学号

    def get_name(self):
        """
        作用：获取学生姓名。

        参数：无

        返回值：self.name(学生姓名)
        """
        return self.name

    def get_age(self):
        """
        作用：获取学生年龄。

        参数：无

        返回值：self.age(学生年龄)
        """
        return self.age

    def get_sid(self):
        """
        作用：获取学生学号。

        参数：无

        返回值：self.sid(学生学号)
        """
        return self.sid


# 示例使用
# 实例化对象
student = Student("bingbing", 18, 1)

# 获取学生姓名
print(student.get_name())

# 获取学生年龄
print(student.get_age())

# 获取学生学号
print(student.get_sid())