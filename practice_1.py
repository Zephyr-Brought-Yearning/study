# # 一、列表与推导式
# # 1.1 给定 nums = [3, 7, 1, 9, 4, 6, 8, 2, 5]，用列表推导式生成：
# nums = [3, 7, 1, 9, 4, 6, 8, 2, 5]
# # 所有偶数的平方
# double_nums=[num**2 for num in nums if num % 2==0]
# print(double_nums)
# # 所有大于 5 的数字
# up_5_nums=[num for num in nums if num>5]
# print(up_5_nums)
# # 1.2 给定 words = ["python", "ai", "data", "machine", "learning"]，用列表推导式生成：
# words = ["python", "ai", "data", "machine", "learning"]
# # 所有长度大于等于 5 的单词
# len_5_words=[word for word in words if len(word)>=5]
# print(len_5_words)
# # 每个单词的首字母大写
# upper_words=[word.capitalize() for word in words]
# print(upper_words)
# # 1.3 给定 matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]，用嵌套列表推导式：
# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# # 展平成一维列表
# one_matrix=[a for b in matrix for a in b]
# print(one_matrix)
# # 生成一个每个元素都 ×2 的新矩阵
# double_matrix=[[a*2 for a in b ]for b in matrix]
# print(double_matrix)
# # 1.4 给定 names = ["张三", "李四", "王五"] 和 scores = [85, 92, 78]，用一行代码生成 [["张三", 85], ["李四", 92], ["王五", 78]]
# names = ["张三", "李四", "王五"]
# scores = [85, 92, 78]
# names_scores=[[a,b] for a, b in zip(names,scores)]
# print(names_scores)
# # 二、字典操作
# # 2.1 创建字典 person = {"name": "Alice", "age": 25, "city": "NYC"}，请：
# person = {"name": "Alice", "age": 25, "city": "NYC"}
# # 添加 "phone": "123456"
# person['phone']='123456'
# print(person)
# # 将 age 改为 26
# person['age']=26
# print(person)
# # 删除 "city"
# del person['city']
# print(person)
# # 2.2 用字典推导式，将列表 ["apple", "banana", "cherry"] 转换为 {"apple": 5, "banana": 6, "cherry": 6}（键为单词，值为单词长度）
# dict_1={k:len(k) for k in ["apple", "banana", "cherry"]}
# print(dict_1)
# # 2.3 给定字典 scores = {"张三": 85, "李四": 92, "王五": 78, "赵六": 95}，用一行代码找出分数最高的学生姓名
# scores = {"张三": 85, "李四": 92, "王五": 78, "赵六": 95}
# max_student=max(scores, key=scores.get)
# print(max_student)
# # 三、元组与解包
# # 3.1 给定 point = (10, 20, 30)，将三个值分别赋值给变量 x, y, z
# point = (10, 20, 30)
# x,y,z = point
# print(x,y,z)
# # 3.2 给定 data = ["张三", 85, 92, 78]，用 * 解包将姓名和成绩分开
# data = ["张三", 85, 92, 78]
# name,*scores=data
# print(name,scores)
# # 3.3 不用临时变量，交换 a = 5, b = 10 的值
# a = 5
# b = 10
# b,a=a,b
# print(a,b)
# # 四、函数与作用域
# # 4.1 写一个函数 is_even(n)，判断数字是否为偶数，返回 True 或 False
# def is_even(n):
#     if n%2==0:
#         return True
# # 4.2 写一个函数 sum_all(*args)，接收任意多个数字，返回它们的和
# def sum_all(*args):
#     return sum(args)
# # 4.3 写一个函数 greet_user(name, greeting="你好")，当只传姓名时输出 "你好, 张三"，传了问候语时输出 "哈喽, 张三"
# def greet_user(name, greeting="你好"):
#     if greeting!="你好":
#         print("哈喽, 张三")
#     else:
#         print("你好, 张三")
# # 4.4 在函数内部修改全局变量 count，并解释为什么需要 global
# count=0
# def counts():
#     global count
#     count+=1
# #原因：局部变量不会改变全局变量，想要改变全局变量就要加上global
# # 4.5 写一个函数 make_power(n)，返回一个计算 x 的 n 次方 的函数（闭包）
# def make_power(n):
#     def power(x):
#         return x**n
#     return power
# pow_10=make_power(10)
# print(pow_10(2))
# 五、lambda 表达式
# # 5.1 用 lambda + sorted() 对列表 [("张三", 85), ("李四", 92), ("王五", 78)] 按分数从高到低排序
# new_list=sorted([("张三", 85), ("李四", 92), ("王五", 78)],key=lambda x :x[1],reverse=True)
# print(new_list)
# # 5.2 用 lambda + filter() 筛选出 [10, 25, 33, 48, 57, 62, 79] 中大于 50 的数字
# new_list_1=list(filter(lambda x:x>50,[10, 25, 33, 48, 57, 62, 79]))
# print(new_list_1)
# # 5.3 用 lambda + map() 将 [1, 2, 3, 4, 5] 每个元素立方
# new_list_2=list(map(lambda x:x**3,[1, 2, 3, 4, 5]))
# print(new_list_2)
# # 六、文件读写
# # 6.1 将字典 {"name": "张三", "age": 25, "city": "北京"} 写入 data.json，要求中文可读、缩进 2 空格
# import json,csv
# datas= {"name": "张三", "age": 25, "city": "北京"}
# with open(r'D:\文本\JSON文件\data.json','w',encoding='utf-8') as f:
#     json.dump(datas,f,ensure_ascii=False,indent=2)
# # 6.2 从上面保存的 data.json 读取数据并打印 name 字段
# with open(r'D:\文本\JSON文件\data.json','r',encoding='utf-8') as f:
#     loaded_data=json.load(f)
#     print(loaded_data['name'])
# # 6.3 将数据 [["姓名", "年龄"], ["张三", 25], ["李四", 30]] 写入 people.csv（需要表头）
# data = [
#     {"姓名": "张三", "年龄": 25},
#     {"姓名": "李四", "年龄": 30}
# ]
#
# with open(r'D:\文本\CSV文件\people.csv','w',encoding='utf-8-sig',newline='') as f:
#     fieldnames=["姓名","年龄"]
#     writer=csv.DictWriter(f,fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(data)
#
# # 6.4 读取 people.csv 并打印所有内容
# with open(r'D:\文本\CSV文件\people.csv','r',encoding='utf-8-sig') as f:
#     reader=csv.reader(f)
#     for row in reader:
#         print(row)
# # 6.5 json.dumps() 和 json.dump() 有什么区别？json.loads() 和 json.load() 呢？
#         #dump是读，dunps是写；load是写，loads是读
# # 七、异常处理
# # 7.1 写一个函数 safe_divide(a, b)，当 b=0 时捕获 ZeroDivisionError，返回 "不能除以0"
# def safe_divide(a,b):
#     try :
#        result=a/b
#     except ZeroDivisionError:
#         print("不能除以0")
# safe_divide(10,0)
# # 7.2 让用户输入一个数字，如果输入的不是数字则捕获 ValueError 并提示重新输入
# # ✅ 正确写法（循环直到输入正确）
# while True:
#     try:
#         number = int(input("请输入一个数字: "))
#         print(f"你输入了: {number}")
#         break  # 输入正确，退出循环
#     except ValueError:
#         print("❌ 输入无效，请重新输入数字！")
# # 7.3 自定义异常 AgeError，当年龄小于 0 或大于 150 时抛出
# class AgeError(Exception):
#     """年龄无效时抛出的异常"""
#     pass
#
# # 2. 使用自定义异常
# def validate_age(age):
#     if age < 0:
#         raise AgeError(f"年龄 {age} 不能为负数")
#     if age > 150:
#         raise AgeError(f"年龄 {age} 不能超过150")
#     return f"年龄 {age} 有效"
#
# # 3. 测试
# try:
#     print(validate_age(-5))
# except AgeError as e:
#     print(f"❌ 验证失败: {e}")
#
# try:
#     print(validate_age(200))
# except AgeError as e:
#     print(f"❌ 验证失败: {e}")
#
# try:
#     print(validate_age(25))
# except AgeError as e:
#     print(f"❌ 验证失败: {e}")
# 输出：年龄 25 有效
# 7.4 try-except-else-finally 中，else 和 finally 分别在什么时候执行？
#
# 7.5 while-else 中的 else 在什么时候执行？什么时候不执行？
# # 八、闭包
# # 8.1 写一个闭包 make_counter()，每调用一次返回的值 +1（第一次返回 1，第二次返回 2...）
# count=0
# def make_counter():
#     global count
#     count+=1
#     return count
# # 8.2 写一个闭包 make_multiplier(n)，生成一个乘以 n 的函数
# def make_multiplier(n):
#     def multiplier(x):
#         return x*n
#     return multiplier
# times_2=make_multiplier(2)
# print(times_2(5))
# # 8.3 global 和 nonlocal 的区别是什么？分别用在什么场景？
# #global是函数内部使用改变全局变量，nonlocal是在函数外部使用改变局部变量
# 九、综合应用题
# 9.1 给定学生数据 students = [["张三", 85, 92, 78], ["李四", 90, 88, 95], ["王五", 76, 85, 82]]，用 sorted() + lambda 按总分从高到低排序，输出 [["李四", 273], ["张三", 255], ["王五", 243]]
import csv

students = [["张三", 85, 92, 78], ["李四", 90, 88, 95], ["王五", 76, 85, 82]]
students_scores_sorted=[[s[0],int(sum(s[1:]))]for s in sorted(students, key=lambda x: sum(x[1:]), reverse=True)]
print(students_scores_sorted)
# 9.2 用一行代码提取出所有数学成绩 >= 90 的学生姓名
math_scores=[s[0] for s in students if s[2]>=90]
print(math_scores)
# 9.3 将学生数据写入 students.csv，包含表头：姓名,语文,数学,英语,总分
new_students=list(zip(students, students_scores_sorted))
with open(r"D:\文本\CSV文件\students.csv", 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    # 写入表头
    writer.writerow(['姓名', '语文', '数学', '英语', '总分'])
    # 写入数据
    for s in students:
        total = sum(s[1:])
        writer.writerow([s[0], s[1], s[2], s[3], total])
# 9.4 从 students.csv 读取数据，计算并打印所有学生的平均分
with open(r"D:\文本\CSV文件\students.csv",'r',encoding='utf-8-sig') as f:
    reader=csv.reader(f)
    header = next(reader)
    for row in reader:
        print(round(int(row[4])/3,2))


# 9.5 编写一个函数 grade(score)，根据分数返回等级：>=90 优秀，>=75 良好，>=60 及格，<60 不及格
def grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 75:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"