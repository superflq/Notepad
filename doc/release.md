> [!Note]
> [v25.07r5738](https://github.com/superflq/Notepad6/releases/tag/v25.07r5738) 及之后版本不再支持 Windows XP、Windows Server 2003（见 issue #974）以及 ARM32 版 Windows 8/8.1（Windows RT）（见 issue #1023），请改用 [v25.06r5696](https://github.com/superflq/Notepad6/releases/tag/v25.06r5696)。

## 更新内容
* Scintilla 升级到 5，变更详情见 https://www.scintilla.org/ScintillaHistory.html 。
* 词法分析器与 API 更新。
* 其他错误修复与改进。

## 行为变化

## 破坏性变化

## 文件列表
本仓库只发布 **HD（高 DPI）+ 简体中文（zh-Hans）** 版本。

| 语言 | 架构 | 最低系统要求 |
|--|--|--|
| 中文（简体） | AVX512🧪 | 🟢64 位 Windows 10、Server 2019 |
| 中文（简体） | AVX2 | 🟢64 位 Windows 7、Server 2008 R2<sup>[1]</sup> |
| 中文（简体） | x64 | 🟡旧版 64 位 Windows Vista、Server 2008 |
| 中文（简体） | ARM64 | 🟢Windows 10 on ARM |

1. AVX2 版本在 Windows 7 和 Server 2008 R2 上使用 Direct2D 需要[ Platform Update for Windows 7 ](https://www.microsoft.com/en-us/download/details.aspx?id=36805)。

最新的开发版构建（每种编译器和平台的 Release 配置产物）可在 https://github.com/superflq/Notepad6/actions 获取。

[FindInFiles](https://github.com/zufuliu/FindInFiles)（见 issue #259）是 [ripgrep](https://github.com/BurntSushi/ripgrep/releases) 的简易图形界面，最新构建可在 https://github.com/zufuliu/FindInFiles/actions 获取。
| 文件 | 系统要求 |
| - | - |
| FindInFiles-net4.8 | [.NET Framework 4.8](https://dotnet.microsoft.com/en-us/download/dotnet-framework)（Windows 10 之前的系统） |
