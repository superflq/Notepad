## 命令行开关
开关列表见 *帮助* -> *命令行帮助*。

命令开关 `/` 与 `-` 等价，即 `-g line[,column]` 与 `/g line[,column]` 相同。命令开关不区分大小写，`/g line[,column]` 除外：
* `/G line[,column[,tabwidth]]`：将制表符按制表宽度视为可变列数（即制表符展开），其他字符按单列计算。`tabwidth` 为零或缺省时使用文档默认制表宽度。
* `/g line[,column[,type]]`：不做制表符展开，每个字符（`type` 为零或缺省时）或字节（`type` 为一时）按单列计算。
* `column` 为负数时：不做制表符展开，每个字符按单列计算。

## 将 Notepad6 配置为其他应用的外部工具
将 Notepad6 配置为其他应用的外部工具时，最有用的命令行开关是 `/g line[,column]`。

### Visual Studio
参数为 `/g $(CurLine),$(CurCol) $(ItemPath)`。

![Visual Studio](screenshots/ext-VS2017.png)

### Cppcheck
参数为 `/g (line) (file)`。

![Cppcheck](screenshots/ext-Cppcheck.png)
