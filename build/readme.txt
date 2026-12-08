构建 Notepad6 与 matepath
	https://github.com/superflq/Notepad6/wiki/Build-Notepad6
	https://github.com/superflq/Notepad6/wiki/Localization

echo | clang -dM -E -
echo | clang-cl -Xclang -dM -E -
echo | gcc -dM -E -

echo | clang -dM -E -xc++ -
echo | clang-cl -Xclang -dM -E -Xclang -xc++ -
echo | gcc -dM -E -xc++ -

lexlib, src
cl /utf-8 /W4 /c /EHsc /std:c++20 /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /I../include
lexers
cl /utf-8 /W4 /c /EHsc /std:c++20 /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /I../include /I../lexlib
lexilla
cl /utf-8 /W4 /c /EHsc /std:c++20 /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /I../include /I../lexlib /I../../scintilla/include
win32
cl /utf-8 /W4 /c /EHsc /std:c++20 /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /I../include /I../src
src
cl /utf-8 /W4 /wd4996 /c /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /DSTRICT_TYPED_ITEMIDS /I../scintilla/include
cl /utf-8 /W4 /wd4996 /c /EHsc /std:c++20 /O2 /GS- /GR- /Gv /FAcs /DNDEBUG /DUNICODE /DNOMINMAX /DSTRICT_TYPED_ITEMIDS /I../scintilla/include

https://clang.llvm.org/docs/AddressSanitizer.html
https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html
https://github.com/google/sanitizers/wiki/AddressSanitizer
https://learn.microsoft.com/en-us/cpp/sanitizers/asan
	1. 在 链接器 -> 常规 -> 附加库目录 中添加 <LLVM Dir>\lib\clang\<version>\lib\windows
	2. 在 LLVM -> 附加编译器选项 或 C/C++ -> 命令行 中添加 -fsanitize=address,undefined,integer
	3. 将 C/C++ -> 代码生成 -> 运行库 改为 多线程 DLL (/MD)
	4. 在 C/C++ -> 预处理器 -> 预处理器定义 中添加 _DISABLE_STL_ANNOTATION 以修复缺失的 stl_asan.lib
	5. 将 C/C++ -> 优化 -> 省略帧指针 改为 否 (/Oy-)
	6. 链接器 -> 输入 -> 附加依赖项，针对 -fsanitize=address 需要：
		clang_rt.asan_dynamic-x86_64.lib
		clang_rt.asan_dynamic_runtime_thunk-x86_64.lib
		将 clang_rt.asan_dynamic-x86_64.dll 复制到 exe 目录

https://github.com/google/sanitizers/wiki/AddressSanitizerFlags#run-time-flags
SetEnvironmentVariable(UBSAN_OPTIONS, L"log_path=" WC_NOTEPAD6 L"-UBSan.log");
SetEnvironmentVariable(UBSAN_OPTIONS, L"log_path=" WC_MATEPATH L"-UBSan.log");
SetEnvironmentVariable(UBSAN_OPTIONS, L"log_path=" WC_NOTEPAD6 L"-UBSan.log,print_stacktrace=1");
SetEnvironmentVariable(UBSAN_OPTIONS, L"log_path=" WC_MATEPATH L"-UBSan.log,print_stacktrace=1");

/wd4201 /wd4204 /wd4221
已禁用的警告：
	C4201: 使用了非标准扩展：无名结构体/联合。
	C4204: 使用了非标准扩展：非标准常量聚合初始化。
	C4221: 使用了非标准扩展：'identifier' : 无法使用自动变量的地址初始化。

/wd26429 /wd26446 /wd26472 /wd26481 /wd26482 /wd26485 /wd26486 /wd26489
已禁用的代码分析警告：
	C26429: 符号从未做过非空测试，可标记为 not_null (f.23)。
	C26446: 优先使用 gsl::at() 而非未检查的下标运算符 (bounds.4)。
	C26472: 不要对算术转换使用 static_cast。
	C26481: 不要使用指针运算，请改用 span (bounds.1)。
	C26482: 只使用常量表达式索引数组 (bounds.2)。
	C26485: 不做数组到指针退化 (bounds.3)。
	C26486: 不要把可能无效的指针传给函数。参数 (lifetime.1)。
	C26489: 不要解引用可能无效的指针 (lifetime.1)。
