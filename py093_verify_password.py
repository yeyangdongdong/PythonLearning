"""
Python入门习题第93练：验证密码

需求：定义一个函数，验证密码是否符合规范：
            1. 长度位于 6 - 20 之间
            2. 必须包含至少 1 个小写字母
            3. 必须包含至少 1 个大写字母
            4. 必须包含至少 1 个数字
            5. 必须包含至少 1 个特殊字符
"""
import re    # 导入 re 模块，用于正则表达式相关的操作


# 定义函数
def verify_password(password):
    """
    作用：验证密码是否符合规范。

    参数：password(要验证的密码)

    返回值：包含两个元素的元组，第一个元素是布尔值(True表示密码规范，False表示不规范)，第二个元素是字符串(若密码不规范，则提供具体原因；若规范，则为None)
    """
    # 1. 长度位于 6 - 20 之间
    if not 6 <= len(password) <= 20:
        return False, "密码长度必须在 6 - 20 之间"
    # 2. 必须包含至少 1 个小写字母
    if not re.findall(r"[a-z]", password):
        return False, "密码必须包含至少 1 个小写字母~"
    # 3. 必须包含至少 1 个大写字母
    if not re.findall(r"[A-Z]", password):
        return False, "密码必须包含至少 1 个大写字母~"
    # 4. 必须包含至少 1 个数字
    if not re.findall(r"\d", password):
        return False, "密码必须包含至少 1 个数字~"
    # 5. 必须包含至少 1 个特殊字符
    if not re.findall(r"\W", password):
        return False, "密码必须包含至少 1 个特殊字符~"
    return True, None


# 调用函数，并接收返回值
print("Helloworld#666", verify_password("Helloworld#666"))
print("Helloworld#", verify_password("Helloworld#"))
print("helloworld#", verify_password("helloworld#"))
print("Helloworld666", verify_password("Helloworld666"))
print("Helloworld66644T4TT4444444444444", verify_password("Helloworld66644T4TT4444444444444",))