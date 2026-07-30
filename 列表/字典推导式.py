# 列表推导
squares = [x**2 for x in range(10)]
print(squares)
evens   = [x for x in range(20) if x % 2 == 0]
print(evens)
# 字典推导
word_len = {w: len(w) for w in ["hello", "world", "AI"]}
print(word_len)
# 集合推导
unique_lens = {len(w) for w in ["a", "aa", "aaa", "aa"]}  # {1,2,3}

# ⚠️ 生成器表达式（省内存）
gen = (x**2 for x in range(10**6))  # 惰性求值，不占内存
# 关键要点
# 惰性求值: 只在需要时才计算下一个值
# 内存友好: 不存储所有结果，只保存当前状态
# 一次性: 生成器只能遍历一次，用完就没了
# 适用场景: 处理大数据流、文件读取、无限序列等
# 这就是为什么说生成器表达式"省内存"——它不是一次性创建100万个数字的平方，而是按需逐个生成。