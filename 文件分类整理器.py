import os
folder=input("输入需要整理文件夹的路径：").strip()
if not os.path.isdir(folder):
    print("该路径不存在")
    exit()
rules = {
    "csv":  "CSV文件",
    "json": "JSON文件",
    "txt":  "文本文件",
    "md":   "Markdown文件",
    "py": "python文件"
}
files=os.listdir(folder)
for f in files:
    full_path=os.path.join(folder,f)
    if not os.path.isfile(full_path):
        continue
    name,ext=os.path.splitext(f)
    key=ext.lstrip(".")
    if key in rules:
        target_folder=rules[key]
    else:
        target_folder="其他"
    target_path=os.path.join(folder,target_folder)
    if not os.path.isdir(target_path):
        os.mkdir(target_path)
    final_path=os.path.join(target_path,f)
    try:
        os.rename(full_path, final_path)
        print(f"  已移动: {f} -> {target_folder}/")
    except OSError:
        print(f"  跳过: {f}（文件被占用）")
