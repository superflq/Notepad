## 选择方案
点击菜单"方案" -> "选择方案..."或工具栏"选择方案"按钮。

![Select Scheme](screenshots/SelectScheme.png)

## 收藏方案
点击菜单"方案" -> "收藏方案..."。

![Favorite Schemes](screenshots/FavoriteSchemes.png)

启用"按文件扩展名自动选择"后，文件扩展名按以下顺序匹配：
1. 文本文件（Text File）
2. 第二文本文件（2nd Text File）
3. 收藏方案，按本对话框中配置的顺序
4. 其他通用方案，按字母顺序（不区分大小写）

由于 Notepad6 支持大量方案，其中一些你可能永远用不到，最好选择自己的收藏方案（最多 31 个）。点击每个方案前的复选框即可将其加入或移出收藏方案。

方案树支持拖放，可以把方案拖入收藏方案，也可以通过拖放调整现有收藏方案的顺序。

![Drag & Drop for Favorite Schemes](screenshots/FavoriteSchemes_DragDrop.gif)

## 自定义方案
点击菜单"方案" -> "自定义方案..."或工具栏"自定义方案"按钮。

![Customize Schemes](screenshots/CustomizeSchemes.png)

方案树支持拖放，可以通过拖放把样式设置复制到其他样式。要使用自定义主题文件，可以修改 [Notepad.ini](https://github.com/superflq/Notepad6/blob/main/doc/Notepad.ini) 中的以下设置：
```ini
[Notepad6]
;Notepad.ini=%LOCALAPPDATA%\Notepad6\Notepad.ini
;DarkTheme.ini=%LOCALAPPDATA%\Notepad6\Notepad DarkTheme.ini
```

## 方案样式格式
"自定义方案"对话框上的"样式格式"文本可以复制。
```
样式格式：
	font:名称; size:[+|-]nn.mm; weight:nnn; bold; italic;
	underline; strike; overline; charset:dd; locale:名称;
	fore:#RRGGBB; back:#RRGGBB; alpha:aa; outline:aa; eolfilled;
```

| 属性 | 说明 |
| --- | -- |
| font<sup>[1]</sup> | 不区分大小写的字体/字型名称，如 `Source Code Pro Semibold` 或 `DejaVu Serif Condensed`。`$(Code)` 与 `$(Text)` 可引用"默认代码样式"与"默认文本样式"中设置的全局默认字体。 |
| size<sup>[1]</sup> | 磅值字号，如 11.5（部分系统需要手动输入小数字号）。带加号或减号前缀时，值相对于方案默认样式的字号。全局样式中的其他用法见下文。 |
| weight<sup>[1]</sup> | 字体粗细，典型值见 https://docs.microsoft.com/en-us/windows/win32/api/wingdi/ns-wingdi-logfonta 的 `lfWeight`（部分值不适用于中日韩字体）。 |
| bold<sup>[1]</sup> | 粗体，等同于 `weight:700`。 |
| italic<sup>[1]</sup> | 斜体。 |
| underline<sup>[1]</sup> | 下划线。 |
| strike<sup>[1]</sup> | 删除线。设置了 `underline` 时删除线被忽略。 |
| overline<sup>[1]</sup> | 上划线。设置了 `underline` 或 `strike` 时上划线被忽略。 |
| charset<sup>[1]</sup> | [字体字符集](https://docs.microsoft.com/en-us/windows/win32/api/wingdi/ns-wingdi-logfonta)，默认 `DEFAULT_CHARSET`。⚠*警告：将 `charset` 设为 `DEFAULT_CHARSET` 以外的字符集，在文档编码为 ANSI 时可能导致异常行为或数据丢失。* |
| locale | 不区分大小写的[区域名称](https://docs.microsoft.com/en-us/windows/win32/intl/locale-names)，如 `zh-CN`、`zh-TW`、`ja-JP`、`ko-KR` 等。在 Direct2D 模式下用于[语言相关字形](https://linguistics.stackexchange.com/questions/12251/language-dependent-glyphs-other-than-cjk)，默认为当前用户区域。显著用途是以特定区域（非当前区域）的适当字形查看包含[中日韩统一表意文字](https://en.wikipedia.org/wiki/Han_unification)的文档。 |
| fore<sup>[2]</sup> | 文本前景色。全局样式中的其他用法见下文。 |
| back<sup>[2]</sup> | 文本背景色。全局样式中的其他用法见下文。 |
| alpha<sup>[3]</sup> | 颜色透明度，范围 [0, 256]。全局样式中的其他用法见下文。 |
| outline<sup>[3]</sup> | 指示器轮廓透明度，范围 [0, 256]。全局样式中的其他用法见下文。 |
| eolfilled | 背景色填充到编辑器窗口右边缘（滚动条附近）。仅少数样式支持该属性。 |

* [1] 这些基础字体属性的值在选择字体后自动设置。
* [2] 颜色值为十六进制格式 `#RRGGBB`，在取色后自动设置。
* [3] 透明度介于 0（完全透明）与 255（不透明）之间；256 表示不透明。
* [4] 属性名区分大小写，必须小写；属性值（字体名、区域名、大小写等）不区分大小写。

### 样式分组
1. 字体样式：`font`、`size`、`weight`、`bold`、`italic`、`underline`、`strike`、`overline`、`charset` 与 `locale`。
字体质量通过"设置 -> 高级设置 -> 字体质量"设置，默认 ClearType。
2. 指示器样式：`fore`、`alpha` 与 `outline`。
指示器绘制在文本之上或之下，`fore` 与 `alpha` 设置前景色与透明度；`outline` 设置轮廓（边框）的透明度。

## 全局样式
样式按继承顺序应用：
1. `全局样式`中的`默认代码样式`与`默认文本样式`之一。
2. 当前方案的默认样式，
3. 当前方案中的其他单项样式。

下表列出全局样式，单项样式由对应的词法分析器定义。

| 样式 | 说明 |
| --- | -- |
| 默认代码样式 | 勾选"方案 -> 使用默认代码样式"时作为全局样式使用。 |
| 默认文本样式 | 未勾选"方案 -> 使用默认代码样式"时作为全局样式使用。该字体也用于打印页眉和页脚。 |
| 边距与行号 | 行号边距的样式（字体样式、前景色与背景色）。 |
| 匹配括号 | 成对花括号、方括号或尖括号的指示器样式。 |
| 匹配括号错误 | 未配对花括号、方括号或尖括号的指示器样式。 |
| 控制字符 | 设置控制字符的字体样式（以反转的文字与背景色绘制，例如主题下白底黑字或黑底白字）。`fore` 设置行尾符号（`CR`、`LF`）的*背景*色，`back` 设置控制字符的背景色。 |
| 缩进参考线 | 设置缩进参考线虚线的前景色与背景色。 |
| 选中文本 | `back` 与 `alpha` 设置主选区的背景色与透明度；`fore` 与 `outline` 设置多选中附加选区的背景色与透明度。该样式支持 `eolfilled`。禁用 `eolfilled` 时，`size`（以平均字符宽度的百分比表示，默认 100，即一个字符宽度）设置行尾被选中时额外的填充宽度。 |
| 空白 | 设置空格（绘制为圆点）与制表符（绘制为右箭头）的尺寸（像素）、前景色与背景色。前景色也用于绘制折行符号。 |
| 当前行 | 勾选"查看 -> 高亮行 -> 背景色"时，`back` 与 `alpha` 设置当前行背景色与透明度；勾选"查看 -> 高亮行 -> 轮廓框"时，`size`、`fore` 与 `outline` 设置轮廓框尺寸、颜色与透明度。 |
| 光标 | `fore` 设置主光标的前景色。`back` 设置多选中附加光标的前景色。光标样式通过"查看 -> 光标样式"设置。光标闪烁周期可通过 *Notepad.ini* 中 `Settings` 段的 `CaretBlinkPeriod` 属性（毫秒）配置；值为负时使用系统默认闪烁时间；为零时光标不闪烁；为正时以此值为周期闪烁。💡提示：可以在系统设置中调整光标宽度，见微软文档 https://support.microsoft.com/en-us/help/27928/windows-10-make-windows-easier-to-see |
| 长行标记 | 启用长行设置对话框中的"显示边界线"时，`fore` 设置前景色。启用"更改背景色"时，`back` 设置背景色。 |
| 额外行间距 | size 以像素为单位，额外上升量设为 `size - size/2`，额外下降量设为 `size/2`。 |
| 代码折叠 | `fore` 设置折叠边距上当前块高亮的线条颜色，默认红色。`back` 设置折叠边距的背景色，默认为文本窗口背景色。`size` 设置折叠边距的宽度调整（像素）。 |
| 折叠标记 | `fore` 设置线条颜色，`back` 设置加减号方框的填充色。 |
| 折叠省略号 | 折叠文本后省略号的绘制样式。 |
| 标记出现 | 指示器样式。 |
| 输入法指示器 | 设置行内输入法（IME）指示器的前景色。 |
| 书签 | `fore` 设置书签边距上的书签符号颜色；书签边距隐藏时，`back` 与 `alpha` 设置书签行的背景色与透明度。 |
| 更改历史标记 | `fore` 为已保存更改的颜色，`back` 为未保存更改的颜色。 |
| CallTip | CallTip 的样式。CallTip（函数、变量等）尚未实现，当前用于通知，例如误打开二进制文件时的提示。 |

## 如何添加新方案
待定。

参见添加 Nim 脚本的变更（issue [#371](https://github.com/superflq/Notepad6/issues/371)、[995eb3](https://github.com/superflq/Notepad6/commit/995eb35b6c6cba02197eeb6ae16cf17be87149d7)）。
