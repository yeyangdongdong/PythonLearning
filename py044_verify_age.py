"""
Python入门习题第44练：验证年龄

需求：定义一个函数，该函数接收一个人的年龄作为参数。如果年龄不在合法范围内（比如小于 0 或大于 120），则抛出异常。
"""
# 定义函数
def verify_age(age):
    """
    作用：验证年龄是否在合法范围内（0到120岁）。

    参数：age(要验证的年龄)

    返回值：年龄(年龄合法)
    """
    # 如果年龄不在合法范围内
    if age < 0 or age > 120:
        # 抛出自定义异常 ==> raise 异常类型(异常具体描述信息)
        raise Exception("年龄必须在0到120岁之间~")
    return age


# 调用函数并接收返回值
print(verify_age(19))
# 异常处理
try:
    print(verify_age(190))
except Exception as e:
    # 输出异常具体描述信息
    print(e)
print(1223)