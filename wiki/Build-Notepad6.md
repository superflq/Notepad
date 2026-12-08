# 构建 Notepad6 与 matepath

## Visual Studio 2019、2022 与 2026
打开 `build/VisualStudio/Notepad6.sln`，选择合适的工程、配置与平台进行构建。构建输出目录为 `build/bin/${Configuration}/${Platform}`。

## Visual C++ 命令行构建（MSBuild）
对于 Visual Studio 2019、2022 或 2026，可能需要手动将 `VS_PATH` 环境变量设置为安装路径（例如：`C:\Program Files\Microsoft Visual Studio\2022\Community`）。

| 批处理文件 | 用途 |
|----------|-------|
| build_x64.bat | 构建 x64 release |
| build_win32.bat | 构建 Win32 release |
| build_arm64.bat | 构建 ARM64 release |
| build_avx2.bat | 使用 AVX2 指令构建 x64 release |
| build_avx512.bat | 使用 AVX512 指令构建 x64 release |
| build.bat | build.bat [操作] [平台] [配置] |
| - | - |
| 操作 | Help、Build（默认）、Clean、Rebuild |
| 平台 | all（默认）、x86、Win32、x64、AVX2、AVX512、ARM64、<br>No32bit（x64、AVX2、AVX512 与 ARM64） |
| 配置 | all（Release 与 Debug）、Release（默认）、Debug、LLVMDebug、LLVMRelease |

## Visual Studio 与 LLVM clang-cl
从 https://github.com/llvm/llvm-project/releases 安装 LLVM，并从 https://github.com/zufuliu/llvm-utils 安装 *LLVM for Visual Studio*。然后选择 `*LLVM*` 配置进行构建。构建输出目录为 `build/bin/LLVM$(Configuration)/$(Platform)`。

如果你已安装 "C++ Clang-cl for v14* build tools (x64/x86)"（Visual Studio 2019 v142、2022 v143 或 2026 v145），可以把"平台工具集"改为 `LLVM (clang-cl)` 来使用它。参见文档 https://docs.microsoft.com/en-us/cpp/build/clang-support-msbuild 。

## Visual Studio 与 Intel C++ 编译器
在解决方案资源管理器中右键"解决方案 'Notepad6'"，或点击 Visual Studio 的"项目"菜单，然后点击 Intel Compiler -> Use Intel C++。

## GCC 与 Clang
x64 构建建议使用最新的 mingw-w64 GCC `x86_64-posix-seh`，Win32 构建建议使用 `i686-posix-dwarf`。可以在 MSYS2 中用 [pacman](https://github.com/msys2/msys2/wiki/Using-packages) 安装：

```shell
pacman -Syuu
# 现代 ucrt x64、AVX2、AVX512 构建
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-make mingw-w64-ucrt-x86_64-tools-git
# 现代 ucrt x64、AVX2、AVX512 构建（Clang）
pacman -S mingw-w64-ucrt-x86_64-clang mingw-w64-ucrt-x86_64-lld mingw-w64-ucrt-x86_64-llvm-tools

# 传统 msvcrt x64、AVX2、AVX512 构建
pacman -S mingw-w64-x86_64-gcc mingw-w64-x86_64-make mingw-w64-x86_64-tools-git
# 传统 msvcrt x64、AVX2、AVX512 构建（Clang）
pacman -S mingw-w64-x86_64-clang mingw-w64-x86_64-lld mingw-w64-x86_64-llvm-tools

# 传统 msvcrt Win32 构建
pacman -S mingw-w64-i686-gcc mingw-w64-i686-make mingw-w64-i686-tools-git
# 传统 msvcrt Win32 构建（Clang）
pacman -S mingw-w64-i686-clang mingw-w64-i686-lld mingw-w64-i686-llvm-tools
```

也可以使用其他开箱即用的独立 GCC/Clang 包，例如 https://github.com/mstorsjo/llvm-mingw 、https://github.com/brechtsanders/winlibs_mingw 等。

ARM64 构建需要 [llvm-mingw](https://github.com/mstorsjo/llvm-mingw)。

下表是 Makefile（位于 `build\mingw\` 目录）的选项（全部可选）。构建输出目录为 `build\bin\Debug_<ARCH>`、`build\bin\Release_<ARCH>`（使用 Clang 时为 `build\bin\ClangDebug_<ARCH>`、`build\bin\ClangRelease_<ARCH>`）。

| 选项 | 说明 |
|----------|-------|
| DEBUG | Debug 构建，默认为 release 构建 |
| TRIPLET | 交叉编译目标三元组（x86_64-w64-mingw32、i686-w64-mingw32、aarch64-w64-mingw32） |
| ARCH | 交叉编译目标架构（x64、AVX2、AVX512、Win32、ARM64），默认自动检测 |
| CLANG | 使用 clang 与 clang++ 代替 gcc 与 g++ |
| LLD | 使用 lld 作为链接器 |
| LTO | 为 release 构建启用 LTO |
| WIN7 | 将 x64 或 Win32 构建目标设为 Windows 7 而非 Windows Vista |

## CodeLite
从 https://codelite.org/ 下载并安装 [CodeLite](https://github.com/eranif/codelite)。将 GCC（和/或 Clang）加入构建设置（`菜单 -> Settings -> Build Settings`）。

打开 `build/CodeLite/Notepad6.workspace`，在工作区面板中选择合适的工程与配置进行构建。构建输出目录为 `build/bin/$(Configuration)_$(Platform)` 或 `build/CodeLite/build_$(Configuration)_$(Platform)/bin`，取决于 CodeLite 版本。可以在工作区面板中右键工程文件夹，点击"Settings..."修改工程设置。更多 CodeLite 文档见 https://wiki.codelite.org/ 。

注意：`C++ Compiler Options` 中未指定 C++ 语言标准，如果你的 GCC 默认 C++ 标准低于 gnu++20，请在 `Project Settings` 的编译器选项中添加语言标准（例如 C++ 使用 `-std=gnu++20`）。

## 其他系统
目前要求编译器支持 C++20。

## SSE2、AVX2 与 AVX512
Notepad6 中的部分函数（编码校验、行尾检测等）针对 [SSE2](https://en.wikipedia.org/wiki/SSE2)、[AVX2](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions) 与 AVX512 做了优化，可以通过编辑 `scintilla\include\VectorISA.h`，将 `NP2_USE_SSE2`、`NP2_USE_AVX2` 或 `NP2_USE_AVX512` 设为 1 来启用。

AVX2 构建要求 64 位 Windows 7 SP1（或 Windows Server 2008 R2 SP1）及更高版本，并要求目标 CPU 额外支持 [POPCNT](https://en.wikipedia.org/wiki/Bit_Manipulation_Instruction_Sets)（包含在 [SSE4.2](https://en.wikipedia.org/wiki/SSE4) 中），例如 2013 年之后销售的 CPU，如 Intel Core i3、i5、i7、i9 或 AMD Excavator、Zen 等。

AVX512 构建要求 64 位 Windows 10（或 Windows Server 2019）及更高版本。

Clang 与 GCC 需要使用 `-march=x86-64-v3` 编译选项（见 https://gcc.gnu.org/onlinedocs/gcc/x86-Options.html ）启用完整的 AVX2 构建，AVX512 构建使用 `-march=x86-64-v4`。

MSVC 在 AVX2 构建时需要启用 `/arch:AVX2`（项目*属性页*，C/C++ -> 代码生成 -> 启用增强指令集），AVX512 构建使用 `/arch:AVX512`。

## 不支持 SSE2 的老 CPU
[SSE2](https://en.wikipedia.org/wiki/SSE2) 自 2000 年的 Pentium 4 开始引入，[SSE](https://en.wikipedia.org/wiki/SSE) 自 1999 年的 Pentium III 开始引入。如果需要在不支持它们的旧 CPU 系统上使用 Notepad6 与 matepath，需要手动构建：将 `NP2_USE_SSE2` 设为 0，并在构建前修改工程文件。

### Visual Studio 解决方案
打开 *Win32* 平台 *Release* 配置的项目*属性页*，点击"C/C++"，再点击"代码生成"，将"启用增强指令集"改为"未设置"或"Streaming SIMD Extensions (/arch:SSE)"。

或者用文本编辑器打开 *Notepad6.vcxproj* 与 *matepath.vcxproj*，直接从工程文件中删除 `<EnableEnhancedInstructionSet>StreamingSIMDExtensions2</EnableEnhancedInstructionSet>` 一行。

### CodeLite 工作区
打开 Notepad6 与 matepath 的*项目设置*对话框，选择 "Release_Win32"，点击 "Compiler"，在 "C++ Compiler Options" 与 "C Compiler Options" 输入框中删除 `-msse2;-mfpmath=sse;`。

或者用文本编辑器打开 *Notepad6.project* 与 *matepath.project*，直接从工程文件中删除 `-msse2;-mfpmath=sse;`。

## Windows XP 与 Windows RT
`winxp` 分支包含支持 Windows XP 与 Windows RT 的最新代码，构建需要编译器支持 C++17，使用 Visual Studio 构建时需要 "Windows XP support for C++" 组件。

## Windows 2000
[Cleanup LoadLibrary() and GetModuleHandle() for Windows 2000](https://github.com/superflq/Notepad6/commit/69fe4435b0bc42910e63fa15d83e6fec4e6cb060) 之前的代码支持构建 Windows 2000 版本（可能需要一些调整）。Windows 2000 的旧代码已由提交 [626becd](https://github.com/superflq/Notepad6/commit/626becdbc1362709fa3e539954ef1a630f485289) 完全移除。

为 Windows 2000 调整当前代码需要更多工作和测试，不过仅限 Windows XP 及以上系统使用的函数非常少。

其他破坏 Windows 2000 兼容的改动：
* 自提交 [c951b0b](https://github.com/superflq/Notepad6/commit/c951b0b7fffc8c6137955dced69c754880e1517c) 起，*uxtheme.dll*（Windows 2000 上不可用）改为直接链接而不是运行时动态加载。
* 使用了 [GdiAlphaBlend()](https://docs.microsoft.com/en-us/windows/desktop/api/wingdi/nf-wingdi-gdialphablend) 而非 [AlphaBlend()](https://docs.microsoft.com/en-us/windows/desktop/api/wingdi/nf-wingdi-alphablend)，一些老编译器（如最初的 [MinGW](https://osdn.net/projects/mingw/)，见 https://sourceforge.net/p/scintilla/bugs/1923/ ）的 SDK 头文件可能没有这个函数。
