⚠WARNING: modify system integration requires Administrator privileges. After run Notepad4.exe or matepath.exe as Administrator:

For Notepad4, click menu "Settings" -> "Advanced Settings" -> "System Integration...".

For matepath, click context menu "Options...", then click "Locations" (the last tab).

![System Integration](screenshots/SystemIntegration.png)

Following system integration are based on the article [Notepad2 ― Replacing Windows Notepad](https://www.flos-freeware.ch/doc/notepad2-Replacement.html) by Florian. See [Command Line Switches](https://github.com/zufuliu/notepad4/wiki/Command-Line-Switches) for how to configure Notepad4 as external tool for other applications.

## Add Notepad4 or matepath to Windows Explorer's Context Menu
For Notepad4, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\*\shell\Notepad4
    (Default)               REG_SZ      Edit with Notepad4
    icon                    REG_SZ      Notepad4.exe
    command
        (Default)           REG_SZ      "Notepad4.exe" "%1"
```

for matepath, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\Folder\shell\matepath
    (Default)               REG_SZ      Open in matepath
    icon                    REG_SZ      matepath.exe
    command
        (Default)           REG_SZ      "matepath.exe" "%1"
```

where `Edit with Notepad4` or `Open in matepath` is the "Context menu text" field on System Integration dialog; Notepad4.exe or matepath.exe is the full path to Notepad4.exe or matepath.exe.

💡Note: On Windows XP, app may fail to remove this integration when this option is unchecked, in this case, please run regedit.exe manually, then delete `HKEY_CLASSES_ROOT\*\shell\Notepad4` or `HKEY_CLASSES_ROOT\Folder\shell\matepath`.

## Enable Taskbar Jump List
For Notepad4, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\Applications\Notepad4.exe
    AppUserModelID          REG_SZ      Notepad4 Text Editor
    FriendlyAppName         REG_SZ      Notepad4 Text Editor
    shell\open\command
        (Default)           REG_SZ      "Notepad4.exe" "%1"
```

for matepath, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\Applications\matepath.exe
    AppUserModelID          REG_SZ      matepath File Browser
    FriendlyAppName         REG_SZ      matepath File Browser
    shell\open\command
        (Default)           REG_SZ      "matepath.exe" "%1"
```

where `AppUserModelID` is the `ShellAppUserModelID` preference (in `Settings2` section), see https://docs.microsoft.com/en-us/windows/win32/shell/appids for the usage. `FriendlyAppName` is the "Application name" field on System Integration dialog.

💡Note 1: For Notepad4, enable Jump List will enable using system MRU (the `ShellUseSystemMRU` preference in `Settings2` section, default enabled).

💡Note 2: Taskbar Jump List for matepath currently not work, but this option can be used to change app name for matepath's taskbar icon.

💡Note 3: On Windows XP, app may fail to remove this integration when this option is unchecked, in this case, please run regedit.exe manually, then delete `HKEY_CLASSES_ROOT\Applications\Notepad4.exe` or `HKEY_CLASSES_ROOT\Applications\matepath.exe`.

## Replace Windows Notepad via registry
For Notepad4 only, when checked, following registries are added:
```text
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\notepad.exe
    (Default)                               REG_SZ      Notepad4.exe
    Debugger                                REG_SZ      "Notepad4.exe" /z
    UseFilter                               REG_DWORD   0
```
