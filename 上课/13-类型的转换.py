# 一、类型转换的引入
price = float(input("请输入商品单价："))
count = float(input("请输入商品数量："))
total_price = price * count    # "10" * "3"
print(f"商品的总价格是：{total_price:.2f}")


# 二、类型转换：int()
# 将其他类型转为 整数类型
a = "123"
print(int(" 123 ") + 1 )  # 把整数字符串转为int类型， 可以忽略数字两边的空格
print(int(3.14)+1)  # 把浮点数转为int类型，就是把小数点去掉
print(int(False) + 1 )  # 把bool类型转为int类型， True就是1， False就是0


# 三、类型转换float()
# 将其他类型转换为浮点数
print(float(" 3.14 ") + 1)      # 把浮点数字符串转换为float类型，可以忽略数字两边的空格
print(float(123) + 1)      # 整数类型转换为float类型，在整数后边加.0
print(float(False))      # 把bool转换为float类型，True就是1， False就是0.0

# 四、类型转换：str()
# 将其他类型转换为 字符串类型
print("老铁" + str(666))   # 把整数类型转换为字符串
print("Π值是：" + str(3.14))   # 把浮点类型型转换为字符串
print("真就是：" + str(True))   # 把浮点类型型转换为字符串


# 五、类型转换：bool()
# 将其他类型转换为 bool类型
print(bool("hello"))   # 将字符串转为bool类型 字符串有内容就真
print(bool(""))   # 将字符串转为bool类型 空串就是假
print(bool("123"))   # 将整数转为bool类型  非零就是真
print(bool("0"))   # 将整数转为bool类型  零就是假