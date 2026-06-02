"""
Python入门习题第70练：子类重写父类方法

需求：
    1. 定义一个父类 Vehicle，包含一个方法 describe，用于描述车辆的基本信息。
    2. 定义一个子类 Car，继承自 Vehicle，并重写 describe 方法，以提供关于汽车的特定信息。
"""
# 定义父类
class Vehicle:
    """车辆类"""

    def __init__(self, make, model):
        """初始化车辆对象"""
        self.make = make      # 品牌
        self.model = model    # 型号

    def describe(self):
        """
        作用：描述车辆的基本信息。

        参数：无

        返回值：车辆描述
        """
        return f"这是一辆普通的车。品牌：{self.make}，型号：{self.model}。"


# 定义子类，继承自 Vehicle类
class Car(Vehicle):
    """汽车类，继承自车辆类"""
    def __init__(self, make, model, year):
        super().__init__(make, model)  # 调用父类的构造函数来初始化品牌和型号
        self.year = year    # 年份

    # 重写父类的 describe 方法
    def describe(self):
        """
        作用：描述汽车的基本信息。

        参数：无。

        返回值：汽车描述。
        """
        return f"这是一辆汽车。品牌：{self.make}，型号：{self.model}，年份：{self.year}。"


# 示例使用
# 实例化子类对象
car = Car("Toyota", "Camry", 2025)

# 描述汽车的基本信息
print(car.describe())