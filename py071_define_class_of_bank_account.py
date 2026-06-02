"""
Python入门习题第71练：定义银行账户类

需求：定义一个简单的银行账户类，这个类支持存款和取款操作。
"""


# 定义银行账户类
class BankAccount:
    """用于模拟一个简单的银行账户，支持存款和取款操作"""

    def __init__(self, owner, balance=0):
        self.owner = owner      # 账户持有者
        self.balance = balance  # 账户余额，初始化为 0

    def deposit(self, amount):
        """
        作用：执行存款操作。

        参数：amount(要存入的金额)

        返回值：无
        """
        # 判断要存入的金额是否为正数
        if amount > 0:
            # 累加到当前账户余额
            self.balance += amount
        else:
            print("存款失败：存款金额必须是正数！")

    def withdraw(self, amount):
        """
        作用：执行取款操作。

        参数：amount(要取出的金额)

        返回值：无
        """
        # 判断要取出的金额是否为正数 且 小于当前账户余额
        if amount > 0 and amount <= self.balance:
            # 从当前账户余额中减去取款金额
            self.balance -= amount
        else:
            print("取款失败：取款金额必须是正数且不能超过当前账户余额！")

    def get_balance(self):
        """
        作用：获取当前账户余额。

        参数：无

        返回值：self.balance(当前账户余额)
        """
        return self.balance


# 示例使用
# 实例化对象
account = BankAccount("bingbing", 100)

# 获取当前账户余额
print(f"当前余额：{account.get_balance()}")

# 存款
account.deposit(500)
print(f"当前余额：{account.get_balance()}")

# 取款
account.withdraw(200)
print(f"当前余额：{account.get_balance()}")

# 尝试取款超过余额的金额
account.withdraw(1000)
print(f"当前余额：{account.get_balance()}")

# 尝试存入负数金额
account.deposit(-10)
print(f"当前余额：{account.get_balance()}")