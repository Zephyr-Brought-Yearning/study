# Python 基础学习与实用脚本

这个仓库记录 Python 基础语法练习，并收录几个可直接运行的命令行小工具。内容适合用于复习数据类型、控制流、函数、容器、文件读写与简单的数据管理。

## 内容导航

| 文件 | 内容 |
| --- | --- |
| `practice_1.py` | Python 基础综合练习 |
| `LIst_practice.py` | 列表相关练习 |
| `函数.py` | 函数与高阶函数示例 |
| `四大容器.py` | 列表、元组、集合和字典 |
| `控制流.py` | 条件判断与循环 |
| `数据类型速查.py` | 常见数据类型速查 |
| `文件读写.py` | CSV、JSON 等文件读写示例 |
| `列表/字典推导式.py` | 推导式练习 |
| `student_manager.py` | 支持增删改查、统计与数据持久化的学生成绩管理器 |
| `文件分类整理器.py` | 按扩展名整理目录中的文件 |
| `哈希校验工具.py` | 计算文件 SHA-256，用于完整性校验 |

## 环境要求

- Python 3.10 或更高版本
- 第三方依赖见 `requirements.txt`

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## 运行示例

```bash
python student_manager.py
python 哈希校验工具.py
python 文件分类整理器.py
```

部分脚本是交互式练习，运行前建议先阅读源码。涉及文件移动或写入的脚本，请先在测试目录中运行并备份重要文件。

## 自检

```bash
python -m compileall -q .
```

GitHub Actions 会在每次推送和 Pull Request 时执行同样的语法检查。

## 维护方式

- 一个脚本只保留一个明确主题，文件名应能说明用途。
- 新增第三方库时同步更新 `requirements.txt`。
- 缓存、虚拟环境、编辑器配置和运行时数据不要提交，规则见 `.gitignore`。
- 较大修改从新分支提交，并通过 Pull Request 合并。
- 详细协作流程见 `CONTRIBUTING.md`。

## 许可证

当前仓库尚未声明开源许可证。除非仓库所有者另行授权，否则默认保留全部权利；如果希望他人自由学习、修改或分发，请选择并添加合适的 `LICENSE`。
