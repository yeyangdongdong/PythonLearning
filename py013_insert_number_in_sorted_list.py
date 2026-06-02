"""
Python入门习题第13练：按序插入列表

需求：给定一个已排序的整数列表，要求输入一个数，并根据列表原有的排序规律将其插入到正确的位置上。
"""
# 定义一个已排序的整数列表
li = [21, 33, 57, 88, 95]
li.sort(reverse=True)

# 获取用户输入数据并将其转换为整型 ==> 类型转换：int()
num = int(input("请输入一个数："))

# 遍历列表，查找插入位置
for i in range(len(li)):
    # 如果当前元素大于要插入的数，说明找到了插入位置
    if li[i] > num:
        # 在位置 i 插入 num ==> insert(位置, 要插入的数据)
        li.insert(i, num)
        # 退出循环
        break
# 如果循环正常结束（没有通过 break 跳出，即未找到插入点），说明 num 应该放在列表末尾 ==> 循环中的 else 语句
else:
    # 将 num 追加到列表末尾 ==> append(元素)
    li.append(num)

# 打印结果
print(li)
