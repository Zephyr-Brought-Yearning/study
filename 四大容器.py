# ---- list（有序、可变）----
lst = [1, 2, 3]
lst.append(4)         # [1,2,3,4]
lst.pop()             # 弹出尾部 → 4
lst[0]                # 索引 → 1
lst[-1]               # 倒数第一 → 3
lst[1:3]              # 切片 → [2,3]
lst.sort()            # 原地排序
sorted(lst)           # 返回新列表
len(lst)

# ---- tuple（有序、不可变）----
t = (1, 2, 3)
a, b, c = t           # 解包
x, *rest = [1,2,3,4]  # x=1, rest=[2,3,4]

# ---- set（无序、不重复）----
s = {1, 2, 3}
s.add(4)
s.remove(2)
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)                 # 交集 → {2,3}
print(a | b)                 # 并集 → {1,2,3,4}
print(a - b)                 # 差集 → {1}

# ---- dict（键值对）----
d = {"name": "Alice", "age": 25}
print(d["name"])             # "Alice"
d.get("x", 0)         # 安全取值 → 0 如果不存在'x'返回安全值0
d.keys()              # 所有键
d.values()            # 所有值
d.items()             # 键值对元组