图像来源：
	Visual Studio Image Library 2017、2022
	https://www.microsoft.com/en-us/download/details.aspx?id=35825

	https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons
	https://learn.microsoft.com/en-us/windows/apps/design/style/iconography/app-icon-construction#icon-scaling

	res/Encoding.bmp	images/Encoding.svg、EncodingGray.svg
		上方：西里尔字母 Ya（я 或 Я）
		左下：拉丁小写字母 a
		右下：汉字"宇"（宇宙）

	res/OpenFolder.bmp	images/Open.svg
	matepath/res/OpenFolder.bmp
	matepath/res/Goto.ico

	res/Run.ico			images/Launch.svg
	matepath/res/Run.ico

	16 色位图：
		res/Prev.bmp		Prev.svg
		res/Next.bmp		Next.svg

256.png
	https://github.com/paintdotnet/release
	https://lib.rs/crates/pngquant, https://github.com/kornelski/pngquant
	https://lib.rs/crates/oxipng, https://github.com/shssoichiro/oxipng

	pngquant --force --verbose 256 --strip --output Notepad6-quant256.png Notepad6.png
	用 Paint.NET 将 Notepad6-quant256.png 另存为 Notepad6-q256.png
	oxipng --strip all --nc --out Notepad6-256.png Notepad6-q256.png

	pngquant --force --verbose 256 --strip --output matepath-quant256.png matepath.png
	用 Paint.NET 将 matepath-quant256.png 另存为 matepath-q256.png
	oxipng --strip all --nc --out matepath-256.png matepath-q256.png
