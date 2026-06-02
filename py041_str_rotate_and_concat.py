"""
Python入门习题第41练：翻转头尾并拼接字符串

需求：定义一个函数，该函数接收一个字符串和一个整数作为参数。完成以下操作：
   1. 从字符串头部截取指定数量的字符并翻转。
   2. 从字符串尾部截取相同数量的字符并翻转。
   3. 分别打印出头部和尾部翻转后与剩余部分拼接后的新字符串。
"""
# 定义函数
def rotate_and_concat(s, d):
    """
    作用：从字符串头部和尾部截取指定数量的字符进行翻转，然后分别与剩余部分拼接并打印。

    参数：s(字符串)  d(要截取的字符数量)

    返回值：无
    """
    # 判断截取数量是否超出字符串长度
    if d > len(s):
        print("截取数量不能大于字符串的长度~")
        return     # 结束函数运行

    # 从字符串头部截取指定数量的字符并翻转
    head_flipped = s[:d][::-1]   # uR
    # 头部剩余部分
    head_remaining = s[d:]       # noob
    # 头部翻转后与剩余部分拼接
    head_result = head_flipped + head_remaining

    # 从字符串尾部截取相同数量的字符并翻转
    tail_flipped = s[-d:][::-1]   # bo
    # 尾部剩余部分(除了尾部 d 个字符)
    tail_remaining = s[:-d]       # Runo
    # 尾部翻转后与剩余部分拼接
    tail_result = tail_flipped + tail_remaining

    # 打印结果
    print("头部切片翻转后拼接：", head_result)
    print("尾部切片翻转后拼接：", tail_result)


# 给定字符串和指定截取数量
input_string = "Runoob"
num_chars = 2

# 调用函数
rotate_and_concat(input_string, num_chars)