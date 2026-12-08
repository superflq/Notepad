# Notepad6 中的自动补全

## 设置
打开菜单"设置" -> "自动补全设置"。

![Auto Completion Settings](screenshots/AutoCompletion.png)

## 自动缩进文本
1. 按 <kbd>Enter</kbd> 后自动将光标移动到下一行并保持相同缩进。如果当前行以 `{`、`[`、`(` 或 `:` 结尾，或以开启代码块的关键字开头（如多种语言中的 `if` 与 `function`），下一行的缩进比当前行多一级；在后一种情况下，用于结束代码块的关键字可能会在第三行自动补出。
2. 对以 `/**` 或 `/*!` 开头的文档注释块自动续行。

## 自动插入文本

1. 输入开始标签的 `>` 后自动闭合非空标签的结束标签。例如在 body 标签（`<body>`）中输入 <kbd>&gt;</kbd> 后，`</body>` 会自动添加在 `>` 之后。在某些语言中，这仅在注释和字符串内生效。
2. 在合适时机输入 <kbd>,</kbd> 后自动插入空格。*此项需要改进，见下方 TODO。*

### 自动补全括号与引号

1. 圆括号：在合适时机输入 <kbd>(</kbd> 后自动插入 `)`。
2. 花括号：在合适时机输入 <kbd>{</kbd> 后自动插入 `}`。
3. 方括号：在合适时机输入 <kbd>[</kbd> 后自动插入 `]`。
4. 尖括号：输入 <kbd>&lt;</kbd> 后自动插入 `>`，主要出现在 C++、C#、Java 等语言的泛型/模板中 `<` 与 `>` 的用法。
5. 双引号：当 `"` 与 `"` 用于引用字符串、字节等时，输入 <kbd>"</kbd> 后自动插入 `"`。
6. 单引号：当 `'` 与 `'` 用于引用字符串、字节等时，输入 <kbd>'</kbd> 后自动插入 `'`。*此项需要改进，见下方 TODO。*
7. 反引号：在合适时机输入 <kbd>&grave;</kbd> 后自动插入 <code>&grave;</code>。
8. 输入对应标点即可包裹当前选区，见下表。

| 按键 | 结果 | 按键 | 结果 | 按键 | 结果 |
|--|--|--|--|--|--|
| <kbd>(</kbd> | `(selection)` | <kbd>{</kbd> | `{selection}` |<kbd>[</kbd> | `[selection]` |
| <kbd>'</kbd> | `'selection'` | <kbd>"</kbd> | `"selection"` | <kbd>\`</kbd> | <code>\`selection\`</code> |
| <kbd>Ctrl + 3</kbd> | `'''selection'''` | <kbd>Ctrl + 6</kbd> | `"""selection"""` | <kbd>Ctrl + 9</kbd> | <code>\`\`\`selection\`\`\`</code> |

## 自动补全单词与函数
自动显示与当前输入匹配的单词列表，并非当前方案（关键字、类型、函数等）自带的所有单词都会显示；C/C++ 与 D 中的汇编指令和寄存器会被忽略。

"数字最小长度"为零时，忽略数字。

勾选"扫描当前文档中的单词"后，会扫描当前文档中的单词以查找匹配项。默认扫描超时为 500ms。

如果单词 `foo` 后跟左圆括号，且 `foo` 不是类型，也不在预处理行内，则自动补全列表中会显示 `foo()` 而非 `foo`。

### 仅在英文输入法模式下自动补全单词
现代输入法（中文、日文、韩文等）的原生模式可能允许用户选择英文单词；启用该选项后，选中的英文单词不会触发自动补全。

### 不区分大小写的自动补全
勾选"设置" -> "自动补全忽略大小写"。

### 基于上下文的自动补全
仅在以下字符后列出相关单词：
* <kbd>#</kbd>：`#preprocessor`、`#directive`、`#macro` 等。
* <kbd>\$</kbd> 或 <kbd>\$^</kbd>：`$variable`、`$task`、`$^variable` 等。
* <kbd>@</kbd>：`@annotation`、`@attribute`、`@directive`、`@decorator`、`@command`、`@tag`、`@macro`、`@metadata`、`@variable` 等。
* <kbd>&lt;</kbd> 或 <kbd>&lt;/</kbd>：`<tag>` 与 `</tag>`。
* <kbd>\\</kbd>、<kbd>\\^</kbd>、<kbd>\\:</kbd>：`\tag`、`\command`、`\^command`、`\:emoji` 等。
* 在当前语言中其后单词有特殊含义的其他标点。

### LaTeX 输入法
按 <kbd>Tab</kbd> 时将类 LaTeX 缩写转换为 Unicode 字符，例如 `\sum` 转为 ∑；当 Notepad6 以 `NP2_ENABLE_LATEX_LIKE_EMOJI_INPUT` 设为 1 构建时，`\:smile:` 转为 😄。

全部支持的 LaTeX 与 emoji 序列见 https://docs.julialang.org/en/v1/manual/unicode-input/ 与 https://github.com/iamcal/emoji-data 。

## TODO
1. 改进逗号用作数字分组符时逗号后的空格自动插入。
2. 改进单引号用作撇号（右单引号）时的自动插入。
3. 使用包含匹配而非前缀匹配输入，该特性常见于许多现代 IDE。
4. 像 SciTE 与许多其他编辑器一样支持外部 API 文件。
5. 使用近似字符串匹配，该特性常见于许多现代强大的 IDE。
