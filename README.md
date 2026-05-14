# {{PROJECT_NAME}}

{{PROJECT_DESCRIPTION}}

## Quick Start

```bash
# Clone from template
gh repo create my-new-project --template 111rftgfdg/python-project-template

cd my-new-project
pip install -e ".[dev]"
pre-commit install
make test
```

## 项目结构

```
.
├── pyproject.toml          # 项目元数据 + 工具配置
├── Makefile                # 构建命令
├── requirements.txt        # 依赖版本锁定
├── .pre-commit-config.yaml # pre-commit 钩子
├── .github/
│   ├── workflows/ci.yml     # GitHub Actions CI
│   └── ISSUE_TEMPLATE/     # Bug/Feature 模板
├── tests/
│   ├── conftest.py         # pytest fixtures
│   └── test_*.py           # 测试用例
├── CONTRIBUTING.md         # 开发规范
├── CHANGELOG.md            # 变更日志
└── README.md
```

## 开发命令

```bash
make check   # py_compile 语法检查
make test    # pytest 测试
make lint    # ruff check + format
make clean   # 清理缓存
```

## 环境要求

- Python 3.12+
- Windows / Linux / macOS