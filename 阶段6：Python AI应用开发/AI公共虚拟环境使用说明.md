# AI 公共虚拟环境使用说明

本阶段统一使用下面这个公共虚拟环境：

```text
/home/moon/.venvs/ai
```

当前环境已经安装：

- Python 3.12.3
- NumPy 2.5.2

## 一、每次打开新终端后的操作

### 1. 进入阶段 6 根目录

```bash
cd "/home/moon/桌面/E盘/05.python学习文件/阶段6：Python AI应用开发"
```

### 2. 激活公共 AI 虚拟环境

```bash
source ~/.venvs/ai/bin/activate
```

激活成功后，终端提示符前面通常会出现：

```text
(ai)
```

### 3. 检查当前使用的 Python

```bash
which python
```

正确结果应当是：

```text
/home/moon/.venvs/ai/bin/python
```

## 二、平时运行 Python 文件的格式

先进入阶段 6 根目录并激活环境，然后使用：

```bash
python "Python文件的相对路径"
```

例如，运行当前的 NumPy 练习：

```bash
python "04.实操项目/01.项目/ndarray_notice.py"
```

如果已经进入 Python 文件所在的目录，可以直接运行：

```bash
python ndarray_notice.py
```

也可以不激活环境，直接指定公共环境的 Python：

```bash
~/.venvs/ai/bin/python "04.实操项目/01.项目/ndarray_notice.py"
```

## 三、安装新的 AI 相关库

激活公共环境后，使用下面的格式：

```bash
python -m pip install 库名
```

例如：

```bash
python -m pip install pandas
```

查看已经安装的库：

```bash
python -m pip list
```

安装 PyTorch、TensorFlow 等大型库之前，需要先确认电脑硬件和课程要求，不要直接盲目安装。

## 四、退出虚拟环境

```bash
deactivate
```

退出后，终端提示符前面的 `(ai)` 会消失。

## 五、最常用的完整流程

```bash
cd "/home/moon/桌面/E盘/05.python学习文件/阶段6：Python AI应用开发"
source ~/.venvs/ai/bin/activate
python "04.实操项目/01.项目/ndarray_notice.py"
deactivate
```

## 注意

- 每次打开新的终端，都需要重新执行激活命令。
- 激活后使用 `python`，不要再使用 `/usr/bin/python3`，否则会绕过公共虚拟环境。
- `deactivate` 只是退出环境，不会删除环境或其中已经安装的库。
