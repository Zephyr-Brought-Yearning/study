import os,csv
from tabulate import tabulate
# ============================================================
# 数据存储
# ============================================================
data_file=r'D:\Python-AI-学习\student.csv'
students=[]
# ============================================================
# 1. 数据加载与保存
# ============================================================
def load_data():
    global students
    if not os.path.exists(data_file):
        students=[]
        return
    with open(data_file,'r',encoding='utf-8-sig')as f:
        reader=csv.reader(f)
        header=next(reader,None)
        students=[]
        for row in reader:
            if(len(row)>=4):
                students.append([row[0],int(row[1]),int(row[2]),int(row[3])])

def save():
    with open(data_file,'w',encoding='utf-8-sig')as f:
        writer = csv.writer(f)
        writer.writerow(['name','chinese','math','english'])
        writer.writerows(students)
# ============================================================
# 2. 核心功能
# ============================================================
def add_student():
    name=input("请输入名字：")
    if not name:
        print('名字不能为空')
        return
    for student in students:
        if student[0]==name:
            print('名字已存在')
            return
    try:
        chinese_score=int(input("请输入语文成绩："))
        math_score=int(input("请输入数学成绩："))
        english_score=int(input("请输入英语成绩："))
    except ValueError:
        print('输入类型必须为数字')
        return
    if 0<=chinese_score<=100 and 0<=math_score<=100 and 0<=english_score<=100:
        students.append([name,chinese_score,math_score,english_score])
    else:
        print("成绩范围是在0-100之间")
        return
    save()
    print(f'已添加学生{name}')
def list_students():
    sorted_students = sorted(students,key=lambda x:sum(x[1:]),reverse=True)
    data=[]
    for index,student in enumerate(sorted_students,start=1):
        total_score=sum(student[1:])
        avg_score=round(total_score/3,1)
        data.append([index,student[0],student[1],student[2],student[3],total_score,avg_score])
    headers = ["Index","Name", "CN", "Math", "Eng", 'total', 'avg']
    print(tabulate(data, headers=headers, tablefmt="grid", stralign="center"))
def get_stats():
    if not students:
        print("📭 暂无学生数据")
        return
    print('-'*50)
    chinese_total=[student[1]for student in students]
    math_total=[student[2]for student in students]
    english_total=[student[3]for student in students]
    print(f"语文最高分：{max(chinese_total)}   ,最低分：{min(chinese_total)}  ,平均分：{round(sum(chinese_total)/len(students),1)}")
    print(f"数学最高分：{max(math_total)}   ,最低分：{min(math_total)}  ,平均分：{round(sum(math_total)/len(students),1)}")
    print(f"英语最高分：{max(english_total)}   ,最低分：{min(english_total)}  ,平均分：{round(sum(english_total)/len(students),1)}")
    print("-"*50)

def search_student():
    choice_name=input("请输入需要查询的名字：")
    flag=False
    for student in students:
        if student[0]==choice_name:
            print(student)
            flag=True
            return
    if not flag:
        print("该名称不在系统中")

def delete_student():
    choice_name = input("请输入需要删除的名字：")
    flag = False
    for student in students:
        if student[0]==choice_name:
            students.remove(student)
            save()
            flag=True
            return
    if not flag:
        print("该名称不在系统中")
def show_menu():
    """显示菜单"""
    print("\n" + "=" * 40)
    print("📚 学生成绩管理系统")
    print("=" * 40)
    print("1. 📝 添加学生")
    print("2. 📋 查看所有学生")
    print("3. 📊 统计信息")
    print("4. 🔍 查找学生")
    print("5. 🗑️ 删除学生")
    print("6. 🚪 退出")
    print("-" * 40)

def main():
    """主程序"""
    # 加载数据
    load_data()
    print(f"📂 已加载 {len(students)} 名学生数据")

    while True:
        show_menu()
        choice = input("请选择 (1-7): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            list_students()
        elif choice == '3':
            get_stats()
        elif choice == '4':
            search_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("\n👋 再见！")
            break
        else:
            print("❌ 无效选择，请输入 1-7")


# ============================================================
# 程序入口
# ============================================================

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"错误: {e}")
    finally:
        input("按回车键退出...")  # ← 不管有没有异常，都暂停