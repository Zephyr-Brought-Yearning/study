# 基本类型
a = 42                # int
b = 3.14              # float
c = 3 + 4j            # complex（AI 中偶尔用到）
s = "hello"           # str
flag = True           # bool

# 类型转换
int("42")             # 42
float("3.14")         # 3.14
str(100)              # "100"
bool(0)               # False，只有 0 / 空容器 / None 是 False

# 字符串常用
s.upper()             # "HELLO"
s.lower()             # "hello"
s.split(",")          # 按逗号分割
",".join(["a","b"])   # "a,b" 这个也是用逗号分隔
s.replace("h", "H")   # 替换
f"value={a:.2f}"      # f-string 格式化 → "value=42.00"
# 语法解析：{变量:格式说明符}
#
# a - 要格式化的变量
# : - 格式说明符开始
# .2f - 保留2位小数的浮点数
len(s)                # 字符串长度