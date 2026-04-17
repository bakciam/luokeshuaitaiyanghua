# CV Template Match Lab

本项目用于学习合法的本地图像识别（模板匹配）技术，不接入任何网游自动化。

## 目录结构

- `input/`：放你的测试图片
- `output/`：输出识别结果图片
- `template_match.py`：模板匹配脚本

## 使用方法

1. 把两张图放到 `input/`：
   - 一张大图（比如截图）：`input/screen.png`
   - 一张模板小图：`input/template.png`

2. 运行：

```bash
py template_match.py --screen input/screen.png --template input/template.png --threshold 0.85
```

3. 查看输出：

- 终端会打印：
  - `best_score`
  - `best_location`
  - `status`
- 结果图默认输出到：`output/match_result.png`

## 参数说明

- `--screen`：大图路径（必填）
- `--template`：模板图路径（必填）
- `--threshold`：匹配阈值（默认 `0.85`）
- `--out`：输出文件路径（默认 `output/match_result.png`）

## 示例

```bash
py template_match.py --screen input/screen.png --template input/template.png --threshold 0.9 --out output/result_01.png
```
