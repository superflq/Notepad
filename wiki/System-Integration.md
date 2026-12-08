⚠WARNING: modify system integration requires Administrator privileges. After run Notepad.exe or matepath.exe as Administrator:

For Notepad6, click menu "Settings" -> "Advanced Settings" -> "System Integration...".

For matepath, click context menu "Options...", then click "Locations" (the last tab).

![System Integration](screenshots/SystemIntegration.png)

Following system integration are based on the article [Notepad2 ― Replacing Windows Notepad](https://www.flos-freeware.ch/doc/notepad2-Replacement.html) by Florian. See [Command Line Switches](https://github.com/superflq/Notepad6/wiki/Command-Line-Switches) for how to configure Notepad6 as external tool for other applications.

## Add Notepad6 or matepath to Windows Explorer's Context Menu
For Notepad6, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\*\shell\Notepad6
    (Default)               REG_SZ      Edit with Notepad6
    icon                    REG_SZ      Notepad.exe
    command
        (Default)           REG_SZ      "Notepad.exe" "%1"
```

for matepath, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\Folder\shell\matepath
    (Default)               REG_SZ      Open in matepath
    icon                    REG_SZ      matepath.exe
    command
        (Default)           REG_SZ      "matepath.exe" "%1"
```

where `Edit with Notepad6` or `Open in matepath` is the "Context menu text" field on System Integration dialog; Notepad.exe or matepath.exe is the full path to Notepad.exe or matepath.exe.

💡Note: On Windows XP, app may fail to remove this integration when this option is unchecked, in this case, please run regedit.exe manually, then delete `HKEY_CLASSES_ROOT\*\shell\Notepad6` or `HKEY_CLASSES_ROOT\Folder\shell\matepath`.

## Enable Taskbar Jump List
For Notepad6, when checked, following registries are added:
```text
HKEY_CLASSES_ROOT\Applications\Notepad.exe
    AppUserModelID          REG_SZ      Notepad6 Text Editor
    FriendlyAppName         REG_SZ      Notepad6 Text Editor
    shell\open\command
        (Default)           REG_SZ      "Notepad.exe" "%1"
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

💡Note 1: For Notepad6, enable Jump List will enable using system MRU (the `ShellUseSystemMRU` preference in `Settings2` section, default enabled).

💡Note 2: Taskbar Jump List for matepath currently not work, but this option can be used to change app name for matepath's taskbar icon.

💡Note 3: On Windows XP, app may fail to remove this integration when this option is unchecked, in this case, please run regedit.exe manually, then delete `HKEY_CLASSES_ROOT\Applications\Notepad.exe` or `HKEY_CLASSES_ROOT\Applications\matepath.exe`.

## Replace Windows Notepad via registry
For Notepad6 only, when checked, following registries are added:
```text
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\notepad.exe
    (Default)                               REG_SZ      Notepad.exe
    Debugger                                REG_SZ      "Notepad.exe" /z
    UseFilter                               REG_DWORD   0
```
