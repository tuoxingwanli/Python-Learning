# Workflow Lab

一个用于练习 Python 测试、调试和 Git 工作流的小项目。

## 功能

`parse_scores()` 将字符串列表转换为合法分数列表。

处理规则：

- 去除每行两侧的空白；
- 跳过空行；
- 将有效内容转换成整数；
- 分数必须在 0～100 之间；
- 非法输入抛出 `ValueError`；
- 错误消息包含输入行号。

## 运行测试

```bash
python3 -m pytest -q