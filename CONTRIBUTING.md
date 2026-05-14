# Contributing to {{PROJECT_NAME}}

## 开发流程

### 1. Fork & Clone
```bash
git clone https://github.com/<your-handle>/{{PROJECT_NAME}}.git
cd {{PROJECT_NAME}}
pip install -e ".[dev]"
pre-commit install
```

### 2. 开发分支
```
feature/<功能名>    # 新功能
fix/<问题名>        # Bug修复
```
禁止直接在 master/main 上开发。

### 3. Commit 规范
遵循 [Conventional Commits](https://www.conventionalcommits.org/)：
```
feat:     新功能
fix:      Bug修复
refactor: 重构（无功能变化）
test:     测试相关
docs:     文档更新
chore:    构建/工具变动
```

### 4. Push & PR
```bash
git push origin feature/<name>
# 然后在 GitHub 上提 Pull Request
```
PR 需要满足：
- CI 全绿
- 无新增 ruff 报错
- 测试覆盖不下降

### 5. Pre-commit
```bash
make check   # py_compile
make test    # 运行测试
make lint    # ruff check + format
```
三检全过才能提 PR。