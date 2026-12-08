#!/usr/bin/env python3
# This file is part of Notepad6.
# See License.txt for details about distribution and modification.
"""Rebrand Notepad4 -> Notepad6 (fork of zufuliu/notepad4).

Applies (idempotently) all fork-specific transformations:
  1. Rename product Notepad4 -> Notepad6, executable -> Notepad.exe,
     config files -> Notepad.ini / "Notepad DarkTheme.ini".
  2. Keep only the zh-Hans locale build, drop all other languages.
  3. Rename files that carry the old name.

This script is run locally and by .github/workflows/sync-upstream.yml
after every upstream merge, so all rules must be idempotent.
"""

import os
import sys

REPO_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# fork repository and upstream repository
REPO = 'superflq/Notepad6'
UPSTREAM = 'zufuliu/notepad4'

# ordered replacements (longest / most specific first)
GLOBAL_RULES = [
	# file names referenced from source/build files
	('Notepad4.exe.manifest', 'Notepad.exe.manifest'),
	('Notepad4 DarkTheme.ini-default', 'Notepad DarkTheme.ini-default'),
	('Notepad4.ini-default', 'Notepad.ini-default'),
	('Notepad4 DarkTheme.ini', 'Notepad DarkTheme.ini'),
	('Notepad4.ini', 'Notepad.ini'),
	('Notepad4_min.ico', 'Notepad_min.ico'),
	('Notepad4.ico', 'Notepad.ico'),
	('Notepad4.exe', 'Notepad.exe'),
	('Notepad4.dll', 'Notepad6.dll'),
	('notepad4.mk', 'notepad6.mk'),
	# window class macro
	('WC_NOTEPAD4', 'WC_NOTEPAD6'),
	# repository URLs (upstream -> fork)
	(f'github.com/{UPSTREAM}', f'github.com/{REPO}'),
	(f'{UPSTREAM}', REPO),
	(f'{UPSTREAM.replace("/", ".")}', REPO.replace("/", ".")),  # winget style id
	# product name, all remaining cases
	('Notepad4', 'Notepad6'),
	('notepad4', 'notepad6'),
	('NOTEPAD4', 'NOTEPAD6'),
]

# per-file rules applied before the global ones (path relative to repo root)
PATH_RULES = {
	# the "Run" dialog: typing the program name must quick-exit this app,
	# keep both checks on the new product name (binary file name is Notepad.exe)
	'src/Dialogs.cpp': [
		('L"Notepad4") || StrCaseEqual(arg1, L"Notepad4.exe"',
		 'L"Notepad6") || StrCaseEqual(arg1, L"Notepad6.exe"'),
	],
	# matepath default target application is the companion editor binary
	'matepath/src/matepath.cpp': [
		('lstrcpy(szTargetApplication, L"Notepad4.exe");',
		 'lstrcpy(szTargetApplication, L"Notepad.exe");'),
	],
	# mingw makefile: output binary is Notepad.exe
	'build/mingw/notepad6.mk': [
		('PROJ = Notepad6', 'PROJ = Notepad'),
	],
	# Visual Studio project: output binary is Notepad.exe
	'build/VisualStudio/Notepad6.vcxproj': [
		('<PropertyGroup>\n    <LinkIncremental',
		 '<PropertyGroup>\n    <TargetName>Notepad</TargetName>\n    <LinkIncremental'),
	],
	# CodeLite project: output binary is Notepad.exe
	'build/CodeLite/Notepad6.project': [
		('bin/$(ConfigurationName)/$(ProjectName).exe', 'bin/$(ConfigurationName)/Notepad.exe'),
		('Command="./$(ProjectName)"', 'Command="./Notepad"'),
	],
	# linker map file follows the target name
	'build/DumpTool.py': [
		('Notepad6.map', 'Notepad.map'),
	],
}

# one-time file renames (idempotent: skipped when target exists)
RENAMES = [
	('src/Notepad4.cpp', 'src/Notepad6.cpp'),
	('src/Notepad4.h', 'src/Notepad6.h'),
	('src/Notepad4.rc', 'src/Notepad6.rc'),
	('src/Notepad4.ver', 'src/Notepad6.ver'),
	('res/Notepad4.ico', 'res/Notepad.ico'),
	('res/Notepad4_min.ico', 'res/Notepad_min.ico'),
	('res/Notepad4.exe.manifest', 'res/Notepad.exe.manifest'),
	('doc/Notepad4.ini', 'doc/Notepad.ini'),
	('doc/Notepad4 DarkTheme.ini', 'doc/Notepad DarkTheme.ini'),
	('build/VisualStudio/Notepad4.sln', 'build/VisualStudio/Notepad6.sln'),
	('build/VisualStudio/Notepad4.vcxproj', 'build/VisualStudio/Notepad6.vcxproj'),
	('build/VisualStudio/Notepad4.vcxproj.filters', 'build/VisualStudio/Notepad6.vcxproj.filters'),
	('build/CodeLite/Notepad4.project', 'build/CodeLite/Notepad6.project'),
	('build/CodeLite/Notepad4.workspace', 'build/CodeLite/Notepad6.workspace'),
	('build/mingw/notepad4.mk', 'build/mingw/notepad6.mk'),
	('Notepad4.cppcheck', 'Notepad6.cppcheck'),
	('locale/zh-Hans/Notepad4.rc', 'locale/zh-Hans/Notepad6.rc'),
	('locale/zh-Hans/Notepad4(zh-Hans).vcxproj', 'locale/zh-Hans/Notepad6(zh-Hans).vcxproj'),
	('locale/zh-Hans/Notepad4(zh-Hans).vcxproj.filters', 'locale/zh-Hans/Notepad6(zh-Hans).vcxproj.filters'),
	('wiki/Auto-Completion-in-Notepad4.md', 'wiki/Auto-Completion-in-Notepad6.md'),
	('wiki/Build-Notepad4.md', 'wiki/Build-Notepad6.md'),
]

# directories and files removed by the fork
KEPT_LOCALES = {'zh-Hans'}
DELETE_FILES = [
	'appveyor.yml',
	'.gitmodules',
]

TEXT_EXT_SKIP = {
	'.bmp', '.cur', '.ico', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.exe', '.zip', '.7z',
}


def read_text(path):
	with open(path, 'rb') as fd:
		data = fd.read()
	if data.startswith(b'\xff\xfe') or data.startswith(b'\xfe\xff'):
		return data.decode('utf-16'), 'utf-16'
	if data.startswith(b'\xef\xbb\xbf'):
		return data.decode('utf-8-sig'), 'utf-8-sig'
	try:
		return data.decode('utf-8'), 'utf-8'
	except UnicodeDecodeError:
		return None, None


def write_text(path, text, encoding):
	with open(path, 'w', encoding=encoding, newline='') as fd:
		fd.write(text)


def apply_rules(text, rules):
	for old, new in rules:
		text = text.replace(old, new)
	return text


def rewrite_file(path):
	rel = os.path.relpath(path, REPO_DIR).replace('\\', '/')
	text, encoding = read_text(path)
	if text is None:
		# unknown encoding (e.g. GBK): fall back to byte-level replacement,
		# all rules are pure ASCII so this is safe for ASCII-superset encodings
		with open(path, 'rb') as fd:
			data = fd.read()
		for old, new in GLOBAL_RULES:
			data = data.replace(old.encode('ascii'), new.encode('ascii'))
		with open(path, 'wb') as fd:
			fd.write(data)
		return True

	rules = list(PATH_RULES.get(rel, [])) + GLOBAL_RULES
	if rel == 'tools/rebrand.py':
		return False
	# normalize line endings so rules can use plain '\n'
	had_crlf = '\r\n' in text
	if had_crlf:
		text = text.replace('\r\n', '\n')
	updated = apply_rules(text, rules)
	if updated != text:
		if had_crlf:
			updated = updated.replace('\n', '\r\n')
		write_text(path, updated, encoding)
		return True
	return False


def filter_locale_sln(path):
	"""Keep only zh-Hans projects inside locale/Locale.sln."""
	keep = 'zh-Hans'
	with open(path, encoding='utf-8-sig') as fd:
		lines = fd.read().splitlines(keepends=True)

	result = []
	kept_guids = set()
	i = 0
	in_projects = False
	in_configs = False
	while i < len(lines):
		line = lines[i]
		if line.startswith('Project('):
			# project block: Project(...) line followed by EndProject
			block_end = i
			while not lines[block_end].startswith('EndProject'):
				block_end += 1
			block = lines[i:block_end + 1]
			if keep in ''.join(block):
				result.extend(block)
				import re
				m = re.search(r'= "([0-9A-Fa-f\-]+)"$', block[0].rstrip())
				if m:
					kept_guids.add(m.group(1).upper())
			i = block_end + 1
			continue
		if line.startswith('\tGlobalSection(ProjectConfigurationPlatforms)'):
			in_configs = True
			result.append(line)
			i += 1
			continue
		if in_configs and line.startswith('\tEndGlobalSection'):
			in_configs = False
			result.append(line)
			i += 1
			continue
		if in_configs:
			import re
			m = re.match(r'\t\t([0-9A-Fa-f\-]+)\.', line)
			if m and m.group(1).upper() in kept_guids:
				result.append(line)
			i += 1
			continue
		result.append(line)
		i += 1

	with open(path, 'w', encoding='utf-8-sig', newline='') as fd:
		fd.write(''.join(result))


def main():
	# file renames first, so per-path rules always see the new names
	for old, new in RENAMES:
		src = os.path.join(REPO_DIR, *old.split('/'))
		dst = os.path.join(REPO_DIR, *new.split('/'))
		if os.path.exists(src):
			os.replace(src, dst)
			print('rename:', old, '->', new)

	changed = 0
	for root, dirs, files in os.walk(REPO_DIR):
		dirs[:] = [d for d in dirs if d not in ('.git', 'scintilla', 'bin', 'obj', 'temp_zip_dir')]
		for name in files:
			ext = os.path.splitext(name)[1].lower()
			if ext in TEXT_EXT_SKIP:
				continue
			path = os.path.join(root, name)
			rel = os.path.relpath(path, REPO_DIR).replace('\\', '/')
			if rel == os.path.relpath(__file__, REPO_DIR).replace('\\', '/'):
				continue
			if rewrite_file(path):
				changed += 1
				print('rewrite:', rel)

	# rebuild Locale.sln with zh-Hans projects only
	sln = os.path.join(REPO_DIR, 'locale', 'Locale.sln')
	if os.path.exists(sln):
		filter_locale_sln(sln)
		print('rewrite:', 'locale/Locale.sln (zh-Hans only)')

	# drop all locales except zh-Hans
	locale_dir = os.path.join(REPO_DIR, 'locale')
	if os.path.isdir(locale_dir):
		for name in sorted(os.listdir(locale_dir)):
			path = os.path.join(locale_dir, name)
			if os.path.isdir(path) and name not in KEPT_LOCALES and name[:2].islower():
				import shutil
				shutil.rmtree(path)
				print('delete:', f'locale/{name}/')

	# files removed by the fork
	for name in DELETE_FILES:
		path = os.path.join(REPO_DIR, *name.split('/'))
		if os.path.exists(path):
			os.remove(path)
			print('delete:', name)

	# wiki submodule bookkeeping: the fork owns the wiki content
	wiki_git = os.path.join(REPO_DIR, 'wiki', '.git')
	if os.path.exists(wiki_git):
		import shutil
		shutil.rmtree(wiki_git)
		print('delete: wiki/.git/')

	print(f'rebrand done, {changed} file(s) rewritten.')


if __name__ == '__main__':
	main()
