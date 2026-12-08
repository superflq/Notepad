
=======================================================================
=                                                                     =
=                                                                     =
=   metapath - 通用的 Explorer 风格插件                               =
=                                                                     =
=                                                                     =
=                                                   metapath 4.0.13   =
=                                      (c) Florian Balmer 1996-2011   =
=                                       https://www.flos-freeware.ch   =
=                                                                     =
=                                                                     =
=======================================================================


metapath 源代码

  本压缩包包含 metapath 4.0.13 for Windows 的完整源代码，内含
  Visual C++ 7.0 工程文件。metapath 应该也能用其他开发工具重新
  构建，包括免费的 Visual C++ Express 版，但未经测试。


生成体积紧凑的可执行程序

  链接到系统 CRT 可以略微改善磁盘占用、内存使用和启动速度，因为
  系统 CRT 的页面已经加载并在内存中共享。为此，metapath.exe 的
  发行版本使用 Windows Driver Kit (WDK) 7.1.0 工具构建，该工具可
  从 Microsoft 免费下载。相应的构建脚本位于 "wdkbuild" 子目录。
  请将 %WDKBASEDIR% 设置为你系统中 WDK 工具所在的目录。


版权

  分发与修改的详细信息参见 License.txt。

  如有任何意见或问题，欢迎来信：
  florian.balmer@gmail.com

  (c) Florian Balmer 1996-2011
  https://www.flos-freeware.ch

###
