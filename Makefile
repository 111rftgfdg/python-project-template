.PHONY: check test lint clean run help

PYTEST := python -m pytest
PYROFMT := python -m py_compile
RUFF := python -m ruff
PY := *.py

help:
	@echo "可用命令:"
	@echo "  make check   运行 py_compile 检查所有核心模块"
	@echo "  make test    运行 pytest"
	@echo "  make lint    运行 ruff check + format check"
	@echo "  make clean   清理缓存文件"
	@echo "  make run     运行主程序"

check:
	@echo "=== py_compile check ==="
	$(PYROFMT) $(wildcard generator/*.py)
	$(PYROFMT) $(wildcard rag/*.py)

test:
	$(PYTEST) tests/ -v --tb=short

lint:
	$(RUFF) check .
	$(RUFF) format --check .

clean:
	@powershell -Command "Remove-Item -Recurse -Force __pycache__,.pytest_cache,.ruff_cache,*.pyc,*.pyo -ErrorAction SilentlyContinue; Get-ChildItem -Recurse -Directory -Filter __pycache__ | Remove-Item -Recurse -Force"
	@powershell -Command "Get-ChildItem -Recurse -File -Filter .coverage | Remove-Item -Force"

run:
	@echo "请在 config.py 中配置后运行主模块"