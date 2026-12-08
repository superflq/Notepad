## Command Line Switches
See *Help* -> *Command Line Help* for a list of switches.

The command switch `/` and `-` is same, i.e. `-g line[,column]` is same as `/g line[,column]`. command switch is case insensitive except for `/g line[,column]`:
* `/G line[,column[,tabwidth]]`: treat tab character as variable columns up to tab width (i.e. tab expansion), other character as single column. when `tabwidth` is zero or omitted use default document tab width.
* `/g line[,column[,type]]`: no tab expansion, treat each character (when `type` is zero or omitted) or byte (when `type` is one) as single column.
* When `column` is negative: no tab expansion, treat each character as single column.

## Configure Notepad4 as External Tool for Other Application
The most useful command line switch for configuring Notepad4 as external tool for other application is `/g line[,column]`.

### Visual Studio
The argument is `/g $(CurLine),$(CurCol) $(ItemPath)`.

![Visual Studio](screenshots/ext-VS2017.png)

### Cppcheck
The parameter is `/g (line) (file)`.

![Cppcheck](screenshots/ext-Cppcheck.png)
