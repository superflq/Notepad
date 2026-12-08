# Auto Completion in Notepad6

## Settings
Open menu "Settings" -> "Auto Completion Settings".

![Auto Completion Settings](screenshots/AutoCompletion.png)

## Auto Indent Text
1. Auto move caret to next line with same indentation after pressing <kbd>Enter</kbd>. If current line ends with `{`, `[`, `(` or `:` or it starts with keywords that start a code block (such as `if` and `function` in many languages), caret in next line is indented one level more than current line, keywords that used to end the code block maybe added in third line in later case.
2. Auto continue next line for document comment block starts with `/**` or `/*!`.

## Auto Insert Text

1. Auto close non-void tag's end tag after typing start tag's `>`. e.g. after type <kbd>&gt;</kbd> in body tag (`<body>`), the end tag `</body>` will be added after `>`. In some languages, this only has effects in comment and string.
2. Auto insert space after typing <kbd>,</kbd> when appropriate. *This needs improvements, see TODO below.*

### Auto Complete Braces and Quotes

1. Parentheses, auto insert `)` after typing <kbd>(</kbd> when appropriate.
2. Braces, auto insert `}` after typing <kbd>{</kbd> when appropriate.
3. Square brackets, auto insert `]` after typing <kbd>[</kbd> when appropriate.
4. Angle brackets, auto insert `>` after typing <kbd>&lt;</kbd>, mostly when `<` and `>` are used in generics / template in C++, C#, Java, etc.
5. Double quotes, auto insert `"` after typing <kbd>"</kbd> when `"` and `"` are used to quote string, bytes, etc.
6. Single quotes, auto insert `'` after typing <kbd>'</kbd> when `'` and `'` are used to quote string, bytes, etc. *This needs improvements, see TODO below.*
7. Backticks, auto insert <code>&grave;</code> after typing <kbd>&grave;</kbd> when appropriate.
8. Enclose current selection by typing corresponding punctuation, see following table.

| key | result | key | result | key | result |
|--|--|--|--|--|--|
| <kbd>(</kbd> | `(selection)` | <kbd>{</kbd> | `{selection}` |<kbd>[</kbd> | `[selection]` |
| <kbd>'</kbd> | `'selection'` | <kbd>"</kbd> | `"selection"` | <kbd>\`</kbd> | <code>\`selection\`</code> |
| <kbd>Ctrl + 3</kbd> | `'''selection'''` | <kbd>Ctrl + 6</kbd> | `"""selection"""` | <kbd>Ctrl + 9</kbd> | <code>\`\`\`selection\`\`\`</code> |

## Auto Complete Words and Functions
Auto show word list that matches current input, not every word bundled with current scheme (keywords, types, functions, etc.) is shown, assembler instructions and registers in C/C++ and D are ignored.

When "Minimum length for number" is zero, numbers are ignored.

When "Scanning words in current document" is checked, words in current document will be scanned to find matching words. The default scanning timeout is 500ms.

If word `foo` is followed by left parenthesis and `foo` is not a type, and not inside preprocessor line, then `foo()` will be listed in the auto-completion list instead of `foo`.

### Auto Complete Words in English IME Mode Only
Modern IME in native mode (Chinese, Japanese, Korean, etc.) may let user select English words, when this option is enabled, the selected English word will NOT trigger auto-completion.

### Case Insensitive Auto Completion
Check "Settings" -> "Auto Completion Ignore Case".

### Context-Based Auto Completion
Only list relevant words after:
* <kbd>#</kbd>: `#preprocessor`, `#directive`, `#macro`, etc.
* <kbd>\$</kbd> or <kbd>\$^</kbd>: `$variable`, `$task`, `$^variable`, etc.
* <kbd>@</kbd>: `@annotation`, `@attribute`, `@directive`, `@decorator`, `@command`, `@tag`, `@macro`, `@metadata`, `@variable`, etc.
* <kbd>&lt;</kbd> or <kbd>&lt;/</kbd>: `<tag>` and `</tag>`.
* <kbd>\\</kbd>, <kbd>\\^</kbd>, <kbd>\\:</kbd>: `\tag`, `\command`, `\^command`, `\:emoji`, etc.
* Other punctuation when word after them has special meaning in current language.

### LaTeX Input Method
Convert LaTeX-like abbreviations into Unicode characters on pressing <kbd>Tab</kbd>, e.g., `\sum` to ∑, and `\:smile:` to 😄 when Notepad6 is built with `NP2_ENABLE_LATEX_LIKE_EMOJI_INPUT` set to 1.

See https://docs.julialang.org/en/v1/manual/unicode-input/ and https://github.com/iamcal/emoji-data for all supported LaTeX and emoji sequences.

## TODO
1. Improve auto insertion space after comma when comma is used as digit group sign.
2. Improve auto insertion for single quote when it's used as apostrophe (right single quotation mark).
3. Use contains method to match input other than starts with method, this feature is found in many modern IDEs.
4. Support external API files like SciTE and many other editors.
5. Use approximate string match method, the is future is found in many modern powerful IDEs.
