# 原始数据：每个学生 [姓名, 语文, 数学, 英语]
raw_data = [
    ["张三", 85, 92, 78],
    ["李四", 90, 88, 95],
    ["王五", 76, 85, 82],
    ["赵六", 92, 79, 88],
    ["孙七", 88, 90, 85],
    ["周八", 65, 70, 72],
    ["吴九", 95, 94, 96],
    ["郑十", 78, 82, 80]
]
# #1️数据访问
# name_row=[name[0] for name in raw_data]
# print(name_row)
# math_row=[num[2] for num in raw_data]
# print(math_row)
# print(raw_data[2])
# score_row=[sum(num[1:]) for num in raw_data]
# name_score=list(zip(name_row,score_row))
# print(name_score)
# #2数据修改
# # 2.1 将 "周八" 的英语成绩改为 75（先找到周八，再修改）
# for i in raw_data:
#     if i[0]=="周八":
#         i[3]=75
#         print(i)
# # 2.2 给所有学生的语文成绩加 3 分（平时分）
# # 提示：遍历修改
# for i in raw_data:
#     i[1]+=3
# print(raw_data)
# # 2.3 删除 "王五" 的数据（remove 或 del）
# raw_data=[student for student in raw_data if student[0]!="王五"]
# print(raw_data)
# # 3.1 计算所有学生的平均语文成绩
# # 期望输出：约 83.625
# result=0
# for s in raw_data:
#     result+=s[1]
# average=result/len(raw_data)
# print(average)
# # 3.2 找出数学成绩最高的学生姓名和成绩
# # 期望输出：('吴九', 94)
# math_score_max=max([num[2] for num in raw_data])
# for s in raw_data:
#     if s[2]==math_score_max:
#         r=(s[0],s[2])
#         print(r)
#
# # 3.3 统计有多少个学生总分超过 250 分
# cnt=len([s for s in score_row if s>=250])
# print(cnt)
# # 3.4 按总分从高到低排序，打印所有学生的 [姓名, 总分]
# # 提示：sorted() + lambda
# sorted_score=sorted(name_score,key=lambda x:x[1],reverse=True)
# print(sorted_score)
# # 4.1 生成一个新列表，包含所有及格的语文成绩（>=60）
# # 期望输出：[85, 90, 76, 92, 88, 65, 95, 78]
# chinese_score=[s[1] for s in raw_data if s[1]>=60 ]
# print(chinese_score)
# # 4.2 生成一个新列表，包含所有不及格的学生姓名（数学 < 60）
# # 期望输出：[]（因为都及格了，可以改数据测试）
# math_score=[s[2] for s in raw_data if s[2]<60]
# print(math_score)
# # 4.3 生成一个新列表，包含每个学生的 [姓名, 平均分]（保留1位小数）
# # 期望输出：[['张三', 85.0], ['李四', 91.0], ...]
# name_average=[[s[0],round(sum(s[1:])/3,1)] for s in raw_data]
# print(name_average)
# #5.1 计算每个学生的平均分，添加到每个学生的末尾（变成 [姓名, 语文, 数学, 英语, 平均分]）
# # 期望输出：['张三', 85, 92, 78, 85.0]
# new_raw_data=[s+[round(sum(s[1:])/3,1)] for s in raw_data]
# print(new_raw_data)
# # 5.2 生成一个二维列表：每个学生三门课的成绩（不包含姓名）
# # 期望输出：[[85, 92, 78], [90, 88, 95], ...]
# two_dimensional_list=[s[1:]for s in raw_data]
# print(two_dimensional_list)
# # 5.3 用嵌套列表推导式，将上面的二维列表展平成一维列表
# # 期望输出：[85, 92, 78, 90, 88, 95, ...]
# nested_list=[score for s in two_dimensional_list for score in s]
# print(nested_list)
