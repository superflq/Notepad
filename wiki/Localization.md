## 本地化步骤
* 如果想为新的语言做本地化，请先新建一个 issue，我会为你添加所需文件；你也可以使用 https://github.com/superflq/Notepad6/tree/main/locale/Locale.py 直接添加这些文件，命令为 `python Locale.py new <locale-name>`，其中 `<locale-name>` 是语言的区域名称，例如 `fr`（法语）、`pt-BR`（葡萄牙语-巴西）等。
* 如果你了解 Windows [资源文件](https://docs.microsoft.com/en-us/windows/win32/menurc/about-resource-files)，请在本地克隆本仓库（或直接从 https://github.com/superflq/Notepad6/tree/main/locale 目录下载 Notepad6.rc 和 matepath.rc）。翻译完资源文件中的字符串后，提交 pull request 或将翻译好的文件附在 issue 中。
* 否则，你可以使用 https://github.com/superflq/Notepad6/tree/main/locale/Locale.py 提取资源字符串（命令 `python Locale.py string`），然后翻译提取出的字符串文件（请不要翻译转义序列和格式说明符）。

## 自行构建的本地化步骤
* 阅读[构建 Notepad6 与 matepath](https://github.com/superflq/Notepad6/wiki/Build-Notepad6)。
* 阅读[资源文件](https://docs.microsoft.com/en-us/windows/win32/menurc/about-resource-files)文档。
* 🙏 *[推荐]* 将 config.h 中的 `NP2_ENABLE_APP_LOCALIZATION_DLL` 设为 1，启用外部本地化资源 DLL。
* 将语言 `LANGUAGE LANG_ENGLISH, SUBLANG_ENGLISH_US` 改为[目标语言](https://docs.microsoft.com/en-us/windows/win32/menurc/language-statement)。
* 不要把代码页（`#pragma code_page(65001)`）改成 `#pragma code_page(1252)` 之类的[目标代码页](https://docs.microsoft.com/en-us/windows/win32/menurc/pragma-directives)。文件必须以 UTF-8（无 BOM）保存。注意事项：
  * Visual C++ 的 [rc.exe](https://docs.microsoft.com/en-us/windows/win32/menurc/resource-compiler) 支持 ANSI、UTF-8（无 BOM）、UTF-16LE（带 BOM），而 GCC 的 [windres.exe](https://sourceware.org/binutils/docs/binutils/windres.html) 支持 ANSI、UTF-8（带或不带 BOM）。出于可移植性考虑，不建议以 ANSI 编码保存文件。
  * 使用 MSYS2 的 Clang 且开启 LTO 构建时，资源文件必须由 `windres.exe` 以 `--output-format=res` 参数编译。
* *[可选]* 本地化版本信息资源：Notepad6.ver 与 matepath.ver
  * 本地化 version.h 中的硬编码字符串
  * 将 `VALUE "Translation", 0x409, 1200` 中的 `0x409` 改为目标语言 ID（见 https://docs.microsoft.com/en-us/windows/win32/menurc/versioninfo-resource ）；
  * 将 `BLOCK "040904b0"` 中的 `0409` 改为不带 `0x` 前缀的目标语言 ID。
* *[可选]* 可以启用 config.h 中的 `NP2_ENABLE_CUSTOMIZE_TOOLBAR_LABELS`，但我认为它对本地化程序没什么用。
* 全部字符串翻译完成后，构建并测试每个程序，确保翻译后的字符串没有被截断。你可能需要重新翻译较长的字符串或调整 UI 控件的宽度。
* 修复你发现的问题。发现问题最好提交 issue。

## 词法分析器与样式名称的本地化
* *[可选]* 启用 config.h 中的 `NP2_ENABLE_LOCALIZE_LEXER_NAME` 和/或 `NP2_ENABLE_LOCALIZE_STYLE_NAME`，为词法分析器和样式添加字符串表，资源 ID 对应 `NP2LEX_CPP`（在 EditLexer.h）或 `NP2STYLE_Keyword`（在 EditStyle.h）。EditLexer.h 包含全部词法分析器名称，EditStyleX.h 包含全部样式名称。
```cpp
// Microsoft Visual C++ generated resource script.
//
#include "resource.h"
#include "EditLexer.h"              // 词法分析器资源 ID
#include "EditLexers/EditStyle.h"   // 样式资源 ID

STRINGTABLE
BEGIN
    // 词法分析器字符串表，见 EditLexer.h
    NP2LEX_TEXTFILE             "Text File"
    NP2LEX_CPP                  "C/C++ Source"
    // 其他
    NP2LEX_2NDTEXTFILE          "2nd Text File"
    NP2LEX_ANSI                 "ANSI Art"
    NP2LEX_GLOBAL               "Global Styles"

    // 样式字符串表，见 EditLexers/EditStyleX.h
    NP2STYLE_MarginLineNumber   "Margin and Line Number"
    // 其他
    NP2STYLE_CallTip            "CallTip"

    NP2STYLE_Default            "Default"
    NP2STYLE_Comment            "Comment"
    NP2STYLE_Keyword            "Keyword"
    // 其他
END
```

## 格式说明符
`%d`、`%s` 之类的字符串是[格式说明符](https://docs.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-wsprintfa)，不要翻译它们。交换格式说明符的顺序需要同步修改使用该字符串的相应代码，否则程序可能崩溃或产生错误结果。

## 与区域设置相关
* 阿拉伯语和希伯来语的本地化可能需要重新布局所有对话框。
* 根据目标区域使用的键盘布局调整部分键盘绑定。
* 默认启用某些与区域设置相关的配置。例如：
  * 韩语本地化可能将默认光标样式改为宽度为 2 的竖线，而不是宽度 1。
  * 阿拉伯语和希伯来语本地化需要添加代码以自动启用双向文本或 RTL 布局。

## 现有本地化
在你完成 Notepad6 和/或 matepath 的本地化后，可以新建一个 issue，把你的本地化链接加到这里和 readme.md。

* 中文（简体）位于 https://github.com/superflq/Notepad6/tree/main/locale/zh-Hans
