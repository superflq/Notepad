# Build Notepad6 and matepath

## Visual Studio 2019, 2022 and 2026
Open `build/VisualStudio/Notepad6.sln`, select appreciate project, configuration and platform to build. The build output directory is `build/bin/${Configuration}/${Platform}`.

## Visual C++ Command Line Build (MSBuild)
For Visual Studio 2019, 2022 or 2026, `VS_PATH` environment variable may need manually set to the installation path (e.g.: `C:\Program Files\Microsoft Visual Studio\2022\Community`).

| Batch File | Usage |
|----------|-------|
| build_x64.bat | build x64 release |
| build_win32.bat | build Win32 release |
| build_arm64.bat | build ARM64 release |
| build_avx2.bat | build x64 release with AVX2 instructions |
| build_avx512.bat | build x64 release with AVX512 instructions |
| build.bat | build.bat [Action] [Platform] [Configuration] |
| - | - |
| Action | Help, Build (the default), Clean, Rebuild |
| Platform | all (the default), x86, Win32, x64, AVX2, AVX512, ARM64, <br>No32bit (x64, AVX2, AVX512 and ARM64) |
| Configuration | all (Release and Debug), Release (the default), Debug, LLVMDebug, LLVMRelease |

## Visual Studio and LLVM clang-cl
Install LLVM from https://github.com/llvm/llvm-project/releases and install *LLVM for Visual Studio* from https://github.com/zufuliu/llvm-utils. Then select `*LLVM*` configuration to build. The build output directory is `build/bin/LLVM$(Configuration)/$(Platform)`.

If you already installed "C++ Clang-cl for v14* build tools (x64/x86)" (Visual Studio 2019 v142, 2022 v143 or 2026 v145), you can change "Platform Toolset" to `LLVM (clang-cl)` to use it. See the document at https://docs.microsoft.com/en-us/cpp/build/clang-support-msbuild.

## Visual Studio and Intel C++ Compiler
Right-click "Solution 'Notepad6'" in Solution Explorer or click Visual Studio's Project menu, then click Intel Compiler -> Use Intel C++.

## GCC and Clang
Suggest using latest mingw-w64 GCC `x86_64-posix-seh` for x64 build and `i686-posix-dwarf` for Win32 build. They can be installed inside MSYS2 using [pacman](https://github.com/msys2/msys2/wiki/Using-packages):

```shell
pacman -Syuu
# modern ucrt x64, AVX2, AVX512 build
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-make mingw-w64-ucrt-x86_64-tools-git
# modern ucrt x64, AVX2, AVX512 build with Clang
pacman -S mingw-w64-ucrt-x86_64-clang mingw-w64-ucrt-x86_64-lld mingw-w64-ucrt-x86_64-llvm-tools

# traditional msvcrt x64, AVX2, AVX512 build
pacman -S mingw-w64-x86_64-gcc mingw-w64-x86_64-make mingw-w64-x86_64-tools-git
# traditional msvcrt x64, AVX2, AVX512 build with Clang
pacman -S mingw-w64-x86_64-clang mingw-w64-x86_64-lld mingw-w64-x86_64-llvm-tools

# traditional msvcrt Win32 build
pacman -S mingw-w64-i686-gcc mingw-w64-i686-make mingw-w64-i686-tools-git
# traditional msvcrt Win32 build with Clang
pacman -S mingw-w64-i686-clang mingw-w64-i686-lld mingw-w64-i686-llvm-tools
```

You can also use other ready for use standalone GCC/Clang packages, such as https://github.com/mstorsjo/llvm-mingw, https://github.com/brechtsanders/winlibs_mingw, etc.

[llvm-mingw](https://github.com/mstorsjo/llvm-mingw) is required to build for ARM64.

Following table are options (all are optional) for Makefile (in `build\mingw\` folder). The build output directory is `build\bin\Debug_<ARCH>`, `build\bin\Release_<ARCH>` (or `build\bin\ClangDebug_<ARCH>`, `build\bin\ClangRelease_<ARCH>` when Clang is used).

| Option | Description |
|----------|-------|
| DEBUG | Debug build, default is release build |
| TRIPLET | Cross compiling target triplet (x86_64-w64-mingw32, i686-w64-mingw32, aarch64-w64-mingw32) |
| ARCH | Cross compiling target architecture (x64, AVX2, AVX512, Win32, ARM64), default auto detection |
| CLANG | Use clang and clang++ instead of gcc and g++ |
| LLD | Use lld as the linker |
| LTO | Enable LTO for release build |
| WIN7 | Set x64 or Win32 build to target Windows 7 instead of Windows Vista |

## CodeLite
Download and install [CodeLite](https://github.com/eranif/codelite) from https://codelite.org/. Add GCC (and/or Clang) to build settings (`Menu -> Settings -> Build Settings`).

Open `build/CodeLite/Notepad6.workspace`, in Workspace panel, select appreciate project and configuration to build. The build output directory is `build/bin/$(Configuration)_$(Platform)` or `build/CodeLite/build_$(Configuration)_$(Platform)/bin`, depends on CodeLite version. You can change project settings by right-click project folder in Workspace panel, then click "Settings...". More document for CodeLite can be found at https://wiki.codelite.org/.

Note: C++ language standard is not specified in `C++ Compiler Options`, if you GCC's default C++ standard is not gnu++20 or later, please add language standard (such as `-std=gnu++20` for C++) to compiler options in `Project Settings`.

## Other Systems
Currently compiler support for C++20 is required.

## SSE2, AVX2 and AVX512
Some functions (encoding validating, line endings detection, etc.) in Notepad6 are optimized for [SSE2](https://en.wikipedia.org/wiki/SSE2), [AVX2](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions) and AVX512, they can be enabled by editing `scintilla\include\VectorISA.h`, and set `NP2_USE_SSE2`, `NP2_USE_AVX2` or `NP2_USE_AVX512` to 1.

The AVX2 build requires 64-bit Windows 7 SP1 (or Windows Server 2008 R2 SP1) and later, requires target CPU additional support for [POPCNT](https://en.wikipedia.org/wiki/Bit_Manipulation_Instruction_Sets) (included in [SSE4.2](https://en.wikipedia.org/wiki/SSE4)), e.g. CPU sold since 2013, such as Intel Core i3, i5, i7, i9 or AMD Excavator, Zen, and more.

The AVX512 build requires 64-bit Windows 10 (or Windows Server 2019) and later.

Clang and GCC need using `-march=x86-64-v3` (see https://gcc.gnu.org/onlinedocs/gcc/x86-Options.html) compiler options to enable full AVX2 build, and `-march=x86-64-v4` for AVX512 build.

MSVC need to enable `/arch:AVX2` (in project *Property Pages*, C/C++ -> Code Generation -> Enable Enhanced Instruction Set) when build for AVX2, and `/arch:AVX512` for AVX512 build.

## Old CPU without SSE2
[SSE2](https://en.wikipedia.org/wiki/SSE2) is introduced since Pentium 4 in 2000, [SSE](https://en.wikipedia.org/wiki/SSE) is introduced since Pentium III in 1999. If you need to use Notepad6 and matepath on system with old CPUs that do not support them, you need to build Notepad6 and matepath manually by set `NP2_USE_SSE2` to 0 and change project files before build.

### Visual Studio Solution
Open project *Property Pages* for *Release* configuration for *Win32* platform, click "C/C++", then "Code Generation", Change "Enable Enhanced Instruction Set" to "Not Set" or "Streaming SIMD Extensions (/arch:SSE)".

Or you can open *Notepad6.vcxproj* and *matepath.vcxproj* using some text editor, remove the line `<EnableEnhancedInstructionSet>StreamingSIMDExtensions2</EnableEnhancedInstructionSet>` directly from the project file.

### CodeLite Workspace
Open the *Project Settings* dialog for Notepad6 and matepath, select "Release_Win32", click "Compiler", In "C++ Compiler Options" and "C Compiler Options" fields, remove `-msse2;-mfpmath=sse;`.

Or you can open *Notepad6.project* and *matepath.project* using some text editor, remove `-msse2;-mfpmath=sse;` directly from the project file.

## Windows XP and Windows RT
`winxp` branch contains latest code for Windows XP and Windows RT, compiler support for C++17 is required to build the code, "Windows XP support for C++" component is required when building with Visual Studio.

## Windows 2000
Code before [Cleanup LoadLibrary() and GetModuleHandle() for Windows 2000](https://github.com/superflq/Notepad6/commit/69fe4435b0bc42910e63fa15d83e6fec4e6cb060) support build for Window 2000 (may require some tweaks). Legacy code for Windows 2000 is completely removed by commit [626becd](https://github.com/superflq/Notepad6/commit/626becdbc1362709fa3e539954ef1a630f485289).

Tweak current code for Windows 2000 needs more work and test, though used Windows XP and above only function is very small.

Other broken changes for Windows 2000:
* *uxtheme.dll* (not available on Windows 2000) is directly linked instead of dynamic loaded at runtime since commit [c951b0b](https://github.com/superflq/Notepad6/commit/c951b0b7fffc8c6137955dced69c754880e1517c).
* [GdiAlphaBlend()](https://docs.microsoft.com/en-us/windows/desktop/api/wingdi/nf-wingdi-gdialphablend) is used other than [AlphaBlend()](https://docs.microsoft.com/en-us/windows/desktop/api/wingdi/nf-wingdi-alphablend), some old compiler (such as originally [MinGW](https://osdn.net/projects/mingw/), see https://sourceforge.net/p/scintilla/bugs/1923/) may not have this function in SDK headers.

