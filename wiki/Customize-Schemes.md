## Select Scheme
Click menu "Schemes" -> "Select Scheme..." or "Select Scheme" toolbar button.

![Select Scheme](screenshots/SelectScheme.png)

## Favorite Schemes
Click menu "Schemes" -> "Favorite Schemes...".

![Favorite Schemes](screenshots/FavoriteSchemes.png)

When "Auto-select by filename extension." is enabled, filename extension is matched in following order:
1. Text File
2. 2nd Text File
3. Favorite schemes, in the order configured on this dialog
4. Other general schemes, in alphabetical order (case insensitive)

Because Notepad4 supports many schemes, some of them you may never use, it's better to select your own favorite schemes (maximum 31). You can click checkbox before each scheme to add or remove it from Favorite Schemes.

Drag & drop is supported on scheme tree, you can drag schemes into Favorite Schemes, or reorder existing favorite schemes by drag & drop.

![Drag & Drop for Favorite Schemes](screenshots/FavoriteSchemes_DragDrop.gif)

## Customize Schemes
Click menu "Schemes" -> "Customize Schemes..." or "Customize Schemes" toolbar button.

![Customize Schemes](screenshots/CustomizeSchemes.png)

Drag & drop is supported on scheme tree, you can copy style settings to other styles by drag & drop. To use custom theme files, you can change following settings in [Notepad4.ini](https://github.com/zufuliu/notepad4/blob/main/doc/Notepad4.ini):
```ini
[Notepad4]
;Notepad4.ini=%LOCALAPPDATA%\Notepad4\Notepad4.ini
;DarkTheme.ini=%LOCALAPPDATA%\Notepad4\Notepad4 DarkTheme.ini
```

## Scheme Style Format
The "Style format" text on Customize Schemes dialog is copyable.
```
Style format:
	font:Name; size:[+|-]nn.mm; weight:nnn; bold; italic;
	underline; strike; overline; charset:dd; locale:Name;
	fore:#RRGGBB; back:#RRGGBB; alpha:aa; outline:aa; eolfilled;
```

| Property | Description |
| --- | -- |
| font<sup>[1]</sup> | case insensitive font/typeface name, such as `Source Code Pro Semibold` or `DejaVu Serif Condensed`. `$(Code)` and `$(Text)` can be used to refer global default font set in `Default Code Style` and `Default Text Style`. |
| size<sup>[1]</sup> | font size in point, such as 11.5 (on some systems, fractional font size need be typed manually). When prefixed by plus or minus sign, the value is a relative value to font size set in scheme's Default style. See below for other usages in global styles. |
| weight<sup>[1]</sup> | font weight, see `lfWeight` at https://docs.microsoft.com/en-us/windows/win32/api/wingdi/ns-wingdi-logfonta for typical values (some of them don't apply to CJK fonts). |
| bold<sup>[1]</sup> | bold font weight, equals to `weight:700`. |
| italic<sup>[1]</sup> | italic font style. |
| underline<sup>[1]</sup> | underline font style. |
| strike<sup>[1]</sup> | strikethrough font style. Strikethrough is ignored when `underline` is set. |
| overline<sup>[1]</sup> | overline font style. Overline is ignored when `underline` or `strike` is set. |
| charset<sup>[1]</sup> | [font character set](https://docs.microsoft.com/en-us/windows/win32/api/wingdi/ns-wingdi-logfonta), default to `DEFAULT_CHARSET`. ⚠*WARNING: set `charset` to character set other than `DEFAULT_CHARSET` may cause strange behavior or data loss when document encoding is ANSI.* |
| locale | case insensitive [locale name](https://docs.microsoft.com/en-us/windows/win32/intl/locale-names) like `zh-CN`, `zh-TW`, `ja-JP`, `ko-KR`, etc. Used in Direct2D mode for [language dependent glyphs](https://linguistics.stackexchange.com/questions/12251/language-dependent-glyphs-other-than-cjk), default to current user default locale. Noticeable usage is to view document contains [CJK characters](https://en.wikipedia.org/wiki/Han_unification) with appropriate glyphs in specific locale other than current locale. |
| fore<sup>[2]</sup> | text foreground color. See below for other usages in global styles. |
| back<sup>[2]</sup> | text background color. See below for other usages in global styles. |
| alpha<sup>[3]</sup> | color transparency in [0, 256]. See below for other usages in global styles. |
| outline<sup>[3]</sup> | indicator outline transparency in [0, 256]. See below for other usage in global styles. |
| eolfilled | color background to right edge (near scroll bar) of editor window. Only a few styles support this property. |

* [1] values for these basic font properties are set automatically after choosing a font.
* [2] color value is in hexadecimal format `#RRGGBB` and is set automatically after pick a color.
* [3] transparency value is between 0 (completely transparent) and 255 (opaque); 256 is for no transparency.
* [4] property name is case sensitive, must in lower case; property value (font name, locale name, text case, etc.) is case insensitive.

### Style Groups
1. Font Styles: `font`, `size`, `weight`, `bold`, `italic`, `underline`, `strike`, `overline`, `charset` and `locale`.
Font quality is set via `Settings -> Advanced Settings -> Font Quality`, default is ClearType.
2. Indicator Styles: `fore`, `alpha` and `outline`.
Indicator is drawn over or under text, `fore` and `alpha` set the foreground color and transparency; `outline` set the transparency for outline (border).

## Global Styles
Styles are applied in inherited order:
1. One of `Default Code Style` and `Default Text Style` from `Global Styles`.
2. The Default style for current scheme,
3. Other individual styles in current scheme.

Following table shows global styles, individual styles are defined by corresponding lexer.

| Style| Description |
| --- | -- |
| Default Code Style | Used as global style when `Scheme -> Use Default Code Style` is checked. |
| Default Text Style | Used as global style when `Scheme -> Use Default Code Style` is not checked. The font is also used to print header and footer. |
| Margin and Line Number | Styles (font styles, foreground and background colors) for line number margin. |
| Matching Brace | Indicator styles for paired braces, brackets or angles. |
| Matching Brace Error | Indicator styles for unpaired braces, brackets or angles. |
| Control Character | Set font styles for control character (drawn with inverted text and background color, e.g. white on black or black on white based on theme.). `fore` set *background* color for EOL symbol (`CR`, `LF`), `back` set background color for control character. |
| Indentation Guide | Set foreground and background colors for indentation guide dash line. |
| Selected Text | `back` and `alpha` set background color and transparency for main selection; `fore` and `outline` set background color and transparency for additional selection in multiple selections. `eolfilled` is supported on this style. `size` (in percentage to average character width, default is 100, i.e. one character width) set the extra fill width for line EOL is selected state when `eolfilled` is disabled. |
| Whitespace | Set size (in pixel), foreground and background colors for space (drawn as dot) and tab (drawn as right arrow). The foreground color is also used to draw line warp symbol. |
| Current Line | `back` and `alpha` set current line background color and transparency when `View -> Highlight Line -> Background Color` is checked; `size`, `fore` and `outline` set outline frame size, color and transparency when `View -> Highlight Line -> Outline Frame` is checked. |
| Caret | `fore` set foreground color for main caret. `back` set foreground color for additional caret in multiple selections. Caret styles are set via `View -> Caret Style`. Caret blink time can be configured by `CaretBlinkPeriod` property (in milliseconds) in `Settings` section in *Notepad4.ini*; when the value is negative, system default blink time will be used; when it's zero, caret will not blink; when the value is positive, caret will blink with this value as period. 💡Tips: you can set caret width in system settings, see Microsoft document at https://support.microsoft.com/en-us/help/27928/windows-10-make-windows-easier-to-see |
| Long Line Marker | `fore` set foreground when `Show edge line` is enabled on long line settings dialog. `back` set background color when `Change background color` is enabled. |
| Extra Line Spacing | size in pixel, set extra ascent to `size - size/2`, extra descent to `size/2`. |
| Code Folding | `fore` set line color for current block highlighting on fold margin, default is red. `back` set background color for fold margin, default is background color for text window. `size` set width adjustment (in pixel) for fold margin. |
| Folding Marker | `fore` set line color, `back` set fill color for plus/minus box. |
| Fold Ellipsis | Styles for ellipsis draw after folded text. |
| Mark Occurrences | Indicator styles. |
| IME Indicator | Set foreground color for inline IME indicators. |
| Bookmark | `fore` set bookmark symbol color on bookmark margin; `back` and `alpha` set background color and transparency for bookmarked lines when bookmark margin is hidden. |
| Change History Marker | `fore` color for saved changes, `back` color for unsaved changes. |
| CallTip | Styles for CallTip. CallTip (function, variables, etc.) is not yet implemented, currently used for notifications like the notification when a binary file is accidentally opened. |

## How to Add New Scheme
TBD.

See changes on adding Nim script (issue [#371](https://github.com/zufuliu/notepad4/issues/371), [995eb3](https://github.com/zufuliu/notepad4/commit/995eb35b6c6cba02197eeb6ae16cf17be87149d7)).

