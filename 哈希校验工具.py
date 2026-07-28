import hashlib
import os,time
def calculate_sha256(file):
    if not os.path.exists(file):
        print("路径不存在")
        return
    hash_obj = hashlib.sha256()
    with open(file,"rb") as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            hash_obj.update(chunk)
    hash_value=hash_obj.hexdigest()
    print(f'哈希值（sha256)：{hash_value}')
def main():
    file = input("请输入想要校验的路径：")
    start_time = time.time()
    calculate_sha256(file)
    end_time = time.time()
    print(f'运行时间是:{end_time-start_time:.4f}秒')
    print(f'文件：{file}的大小是：{os.path.getsize(file)}字节')
if __name__ == "__main__":
    main()