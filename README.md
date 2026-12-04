# pairwise-wordpaste-clean

## 领域

应用开发

## 主题

Word 粘贴样式清理

## 说明

样式按白名单清理、编号按上下文续排、撤销按单次操作。

## 目录

- `web/__init__.py`
- `web/wordpaste.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_wordpaste.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
