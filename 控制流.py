# if / elif / else
x = 85
if x >= 90:
    grade = "A"
elif x >= 80:
    grade = "B"
else:
    grade = "C"

# for 循环（AI 中最常用的迭代方式）
for i, item in enumerate(["a", "b", "c"]): #enumerate 给可迭代对象的每个元素配一个序号，让你在 for 循环里同时拿到索引和值。
    print(i, item)                    # 0 a, 1 b, 2 c

for k, v in {"x": 1, "y": 2}.items():
    print(k, v)

# zip 并行迭代
for a, b in zip([1, 2, 3], ["a", "b", "c"]):
    print(a, b)
# 反向操作：解压
pairs = [(1, 'a'), (2, 'b')]
nums, chars = zip(*pairs)
# nums=(1,2)  chars=('a','b')

# while（用得较少）
i = 0
while i < 5:
    i += 1