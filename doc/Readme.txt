
=======================================================================
=                                                                     =
=                                                                     =
=   Notepad6 - 基于 Scintilla 的 Windows 轻量级文本编辑器             =
=                                                                     =
=                                                                     =
=                                                   Notepad2 4.2.25   =
=                                      (c) Florian Balmer 2004-2011   =
=                                       https://www.flos-freeware.ch   =
=                                                                     =
=                                                                     =
=======================================================================


Notepad2 源代码

  本压缩包包含 Notepad2 4.2.25 for Windows 的完整源代码，内含
  Visual C++ 7.0 工程文件。Notepad2 应该也能用其他开发工具重新
  构建，包括免费的 Visual C++ Express 版，但未经测试。


从源代码重新构建

  Notepad2 4.2.25 基于 Scintilla 2.24 [1]。

  [1] https://www.scintilla.org

  要重新构建 Notepad2，需要将 Scintilla 编辑组件的源代码解压到
  Notepad2 源代码目录下的 "scintilla" 子目录中。

  Scintilla 的许多词法分析模块并未被 Notepad2 使用。请运行
  LexGen.py 来调整列表（位于 "scintilla/lexlib/LexerModule.cxx"），
  以便链接正常工作。


生成体积紧凑的可执行程序

  链接到系统 CRT 可以略微改善磁盘占用、内存使用和启动速度，因为
  系统 CRT 的页面已经加载并在内存中共享。为此，Notepad2.exe 的
  发行版本使用 Windows Driver Kit (WDK) 7.1.0 工具构建，该工具可
  从 Microsoft 免费下载。相应的构建脚本位于 "wdkbuild" 子目录。
  请将 %WDKBASEDIR% 设置为你系统中 WDK 工具所在的目录。


如何添加或修改语法方案

  Scintilla 文档对语法高亮以及如何编写自己的词法分析模块有总体
  介绍，适用于 Scintilla 暂不支持你想添加的语言的情况。

  将你自己的词法分析器数据结构添加到全局 pLexArray（Styles.c），
  然后调整 NUMLEXERS（Styles.h）为新的语法方案总数。将你的语言
  所需的 "scintilla/lexers/Lex*.cxx" 文件加入工程。确保新模块被
  初始化（位于 "scintilla/lexlib/LexerModule.cxx"）：可以手动取消
  对应 LINK_LEXER() 宏调用的注释，或者更新并重新运行 LexGen.py。


版权

  分发与修改的详细信息参见 License.txt。

  如有任何意见或问题，欢迎来信：
  florian.balmer@gmail.com

  (c) Florian Balmer 2004-2011
  https://www.flos-freeware.ch

###
