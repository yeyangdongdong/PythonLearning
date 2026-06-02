"""
Python入门习题第75练：定义在线聊天室类

需求：定义一个简单的在线聊天室类。这个类允许用户加入聊天室、发送消息、查看聊天记录以及离开聊天室。
"""


# 定义在线聊天室类
class ChatRoom:
    """用于模拟一个简单的在线聊天室，允许用户加入、离开、发送消息以及查看聊天记录"""
    def __init__(self, name):
        """初始化聊天室对象"""
        self.name = name    # 聊天室名称
        self.users = []     # 当前在聊天室中的用户列表
        self.messages = []  # 聊天室中的消息记录

    def join(self, user):
        """
        作用：用户加入聊天室。

        参数：user(要加入的用户)

        返回值：无
        """
        # 判断用户是否存在于用户列表
        if user not in self.users:    # 防止重复加入
            # 将用户添加到用户列表
            self.users.append(user)
            # 添加一条消息记录
            self.messages.append(f"{user} 加入了聊天室。")

    def leave(self, user):
        """
        作用：用户离开聊天室。

        参数：user(要离开的用户)

        返回值：无
        """
        # 判断用户是否存在于用户列表
        if user in self.users:
            # 从用户列表中移除用户
            self.users.remove(user)
            # 添加一条消息记录
            self.messages.append(f"{user} 离开了聊天室。")

    def send_message(self, user, message):
        """
        作用：用户在聊天室中发送消息。

        参数：user(发送消息的用户)、message(要发送的消息内容)

        返回值：无
        """
        # 判断用户是否存在于用户列表
        if user in self.users:
            # 添加一条消息记录
            self.messages.append(f"{user}: {message}")

    def show_messages(self):
        """
        作用：显示聊天室中的所有消息记录

        参数：无

        返回值：无
        """
        # 判断消息列表中是否有消息
        if self.messages:
            # 遍历消息记录列表
            for message in self.messages:
                # 打印每条消息
                print(message)
        else:
            print("聊天室中没有消息记录。")


# 示例使用
# 实例化对象
chat_room = ChatRoom("Python 聊天室")

# 加入聊天室
chat_room.join("bingbing")
chat_room.join("ziyi")

# 发送消息
chat_room.send_message("bingbing", "大家好！")
chat_room.send_message("ziyi", "你好，bingbing！")

# 尝试让不在聊天室的用户发送消息
chat_room.send_message("Bob", "哈哈哈")

# 离开聊天室
chat_room.leave("bingbing")

# 尝试让不在聊天室的用户离开
chat_room.leave("susu")

# 显示聊天室中的所有消息记录
chat_room.show_messages()