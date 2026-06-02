"""
Python入门习题第42练：交换字典键与值

需求：定义一个函数，用于交换指定字典的 key 和 value。

示例：给定字典 {'a': 1, 'b': 2, 'c': 3}，调用函数后，返回 {1: 'a', 2: 'b', 3:'c'}
"""
# 定义函数
def swap_dict_keys_values(dct):
    """
    作用：交换字典的键和值。

    参数：dct(要交换的字典)

    返回值：交换后的新字典
    """
    # 定义字典保存交换后的键值对
    swapped_dict = {}

    # 遍历原字典的键
    for key in dct:
        # print(key)        # 键
        # print(dct[key])   # 值
        # 添加键值对：字典[键名] = 值
        swapped_dict[dct[key]] = key

    # 返回交换后的新字典
    return swapped_dict



# 给定字典
original_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# 调用函数并接收返回值
print(swap_dict_keys_values(original_dict))