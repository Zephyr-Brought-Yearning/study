# 基础定义
def add(a, b):
    return a + b

# 默认参数 & 关键字参数
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

# *args（位置参数打包）、**kwargs（关键字参数打包）
def fn(*args, **kwargs):
    print(args)       # 元组
    print(kwargs)     # 字典

fn(1, 2, x=3, y=4)    # args=(1,2)  kwargs={"x":3,"y":4}

# lambda（简单一行函数）
square = lambda x: x ** 2
sorted([(1, 3), (2, 1)], key=lambda x: x[1])  # 按第二个元素排序

# map / filter / reduce
#map — 对每个元素执行同一个操作
#filter — 按条件筛元素
#reduce — 把列表"滚雪球"归约成一个值
list(map(str, [1, 2, 3]))            # ["1","2","3"]
list(filter(lambda x: x > 0, [-1, 0, 2, 3]))  # [2,3]

from functools import reduce
reduce(lambda a, b: a + b, [1, 2, 3, 4])      # 10