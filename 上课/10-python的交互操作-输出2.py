# 1、定义变量
name = 'Tom'
age = 18
salary = 1000.1234

# 2、占位符方式输出
# 我叫Tom
print("-----------占位符方式输出-------------")
print("我叫%s % name")
print("我叫%s,我今年%d岁了，我工资是%f" % (name, age, salary))
print("我叫%s,我今年%d岁了，我工资是%.2f" % (name, age, salary))

# 3、插值表达式输出
print("-----------插值表达式输出------------")
print(f"我叫{name}")
print(f"我叫{name}，我今年{age}岁了，我工资是{salary}")
print(f"我叫{name}，我今年{age}岁了，我工资是{salary:.2f}") # :.2f 保留2位小数
