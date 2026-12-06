# pairwise-tts-export-audio

## 领域

应用开发

## 主题

语音合成导出音频

## 说明

导出按拼接、格式按编码、取消按清理。

## 目录

- `ai/__init__.py`
- `ai/ttsexport.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_ttsexport.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
