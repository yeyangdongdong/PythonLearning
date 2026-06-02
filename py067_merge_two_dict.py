"""
Python入门习题第67练：合并字典

需求：定义一个函数，用于将两个给定字典合并。
"""
import copy    # 导入 copy 模块，用于对象的拷贝操作

# 定义函数
def merge_dicts(dict1, dict2):
    """
    作用：合并两个字典。

    参数：dict1(字典1)、dict2(字典2)

    返回值：合并后的新字典
    """
    # 拷贝 dict1，避免修改原始字典
    merged_dict = copy.copy(dict1)
    # print(merged_dict)

    # 使用 update 方法将 dict2 的键值对合并到 merged_dict 中
    merged_dict.update(dict2)
    return merged_dict


# 给定两个字典
dict1 = {'a': 1, "b": 2}
dict2 = {"b": 5, "c": 3, "d": 4}

# 调用函数并接收返回值
merged_dict = merge_dicts(dict1, dict2)
# 打印结果
print(merged_dict)