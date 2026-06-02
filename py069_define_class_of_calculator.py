"""
Python入门习题第69练：定义计算器类

需求：定义一个简单的计算器类，这个类支持加、减、乘、除四种基本运算。
"""
# 定义计算器类
class Calculator:
    """用于模拟一个简单的计算器，支持加、减、乘、除操作"""
    def add(self, a, b):
        """
        作用：执行加法运算。

        参数：a(加数1)、b(加数2)

        返回值：加法运算的结果
        """
        return a+b

    def subtract(self, a, b):
        """
        作用：执行减法运算。

        参数：a(被减数)、b(减数)

        返回值：减法运算的结果
        """
        return a - b

    def multiply(self, a, b):
        """
        作用：执行乘法运算。

        参数：a(乘数1)、b(乘数2)

        返回值：乘法运算的结果
        """
        return a * b

    def divide(self, a, b):
        """
        作用：执行除法运算。

        参数：a(被除数)、b(除数)

        返回值：除法运算的结果
        """
        # 判断除数是否为 0
        if b == 0:
            # 抛出异常
            raise ValueError("除数不能为 0！")
        return a / b


# 示例使用
# 实例化对象
calculator = Calculator()

# 执行加法运算
print(calculator.add(10, 5))

# 执行减法运算
print(calculator.subtract(10, 5))

# 执行乘法运算
print(calculator.multiply(10, 5))

# 执行除法运算
print(calculator.divide(10, 5))
print(calculator.divide(10, 0))