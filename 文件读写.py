#读文件(| `"r"` | 只读  | ❌ 报错 |)
#① read() — 一口全吞
#前面加 r，表示"原始字符串"
with open(r'D:\文本\text.txt','r',encoding='utf-8')as f:
    text=f.read()
# print(text)
#⚠️ 文件太大会撑爆内存，几百 MB 以上慎用。

#② readline() — 一次读一行
with open(r'D:\文本\text.txt','r',encoding='utf-8')as f:
    line1 = f.readline()  # "第一行内容\n"
    line2 = f.readline()  # "第二行内容\n"
print(line1)
print(line2)
#每次调用读一行，读到末尾返回空字符串 `""`

#③ readlines() — 按行拆成列表
with open(r"D:\文本\text.txt","r",encoding='utf-8')as f:
    lines=f.readlines()
print(lines)

#④ for 循环逐行读 — 最常用 ✅
with open(r"D:\文本\text.txt","r",encoding='utf-8')as f:
    for line in f:
        print(line.strip())

#写文件(| `"w"` | 写入（覆盖原有内容） | ✅ 自动创建 |)
with open(r"D:\文本\output.txt","w",encoding='utf-8')as f:
    f.write("Hello 世界\n")
    f.write("第二行\n")
#| `"a"` | 追加（写在末尾） | ✅ 自动创建 |
with open(r"D:\文本\log.txt", "a", encoding="utf-8") as f:
    f.write("追加在末尾，不删原有内容\n")
#| `"r+"` | 读写  | ❌ 报错 |

#一、用 csv 模块读写（标准库，零依赖）
#1. 逐行读取
import csv
with open(r'D:\文本\scores.csv','r',encoding='utf-8-sig')as f:
    reader = csv.reader(f)
    header =next(reader)
    print(f"列名:{header}")
    for row in reader:
        print(row)
#2. 一次性读完转列表
with open(r'D:\文本\scores.csv','r',encoding='utf-8-sig')as f:
    reader = csv.reader(f)
    data=list(reader)
print(data[0])
print(data[1:])
#3. 写入 CSV
header = ["姓名", "年龄", "分数"]
rows = [
    ["张三", 25, 90.5],
    ["李四", 22, 85.0],
    ["王五", 23, 88.0],
]
with open(r"D:\文本\output.csv","w",encoding='utf-8',newline='')as f:
    writer =csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)
#4. 字典式读写（用列名访问，更直观）
with open(r'D:\文本\scores.csv','r',encoding='utf-8-sig')as f:
    reader =csv.DictReader(f)
    for row in reader:
        print(f"{row['姓名']} 的分数是 {row['分数']}")

#二、Pandas 操作 CSV（AI 项目实际用的
import pandas as pd
df=pd.read_csv(r"D:\文本\scores.csv")
print(df)
print(df["分数"].mean())
print(df['年龄'].max())
print(df[df["分数"] > 86])
df.to_csv(r"D:\文本\result.csv", index=False)

#第二部分：JSON
#一、四大核心操作
import json
data = {
    "name": "张三",
    "age": 25,
    "scores": [90, 85, 88],
    "address": {"city": "上海", "district": "浦东"},
}
json_str=json.dumps(data,ensure_ascii=False,indent=2)
print(json_str)
data_back=json.loads(json_str)
print(data_back['address']['city'])

with open(r"D:\文本\data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
with open(r"D:\文本\data.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["scores"],loaded['age'])

import json

# 场景1：读取模型训练配置
config = {
    "model": "resnet50",
    "epochs": 100,
    "learning_rate": 0.001,
    "classes": ["cat", "dog", "bird"],
}

with open(r"D:\文本\config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

# 训练脚本中读配置
with open(r"D:\文本\config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

learning_rate = cfg["learning_rate"]  # 0.001
num_classes = len(cfg["classes"])     # 3


# 场景2：处理标准 JSON 数据
label_json = '''
[
    {"image": "001.jpg", "label": [0, 1, 0]},
    {"image": "002.jpg", "label": [1, 0, 0]}
]
'''
annotations = json.loads(label_json)
for ann in annotations:
    print(f"图片 {ann['image']}  标签 {ann['label']}")