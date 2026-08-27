# 贡献与维护指南

## 开始修改

1. 从默认分支拉取最新代码。
2. 创建短期分支，例如 `docs/readme`、`fix/student-manager`。
3. 一次提交只处理一个主题，提交信息可使用 `docs:`、`fix:`、`feat:`、`refactor:` 等前缀。

## 提交前检查

```bash
python -m pip install -r requirements.txt
python -m compileall -q .
```

如果修改了交互式脚本，还应手动走一遍主要流程；如果修改文件整理脚本，只能使用测试目录验证。

## Pull Request

说明修改目的、主要变化和验证方式。不要提交个人数据、访问令牌、虚拟环境、缓存或编辑器配置。

## 日常维护

- 每月检查一次依赖更新和安全公告。
- 每次新增或删除脚本时同步更新 README 的内容导航。
- 用 Issue 记录待办和缺陷，不在 README 中堆积临时任务。
- 稳定版本使用语义化标签，例如 `v1.0.0`。
