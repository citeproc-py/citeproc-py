# v0.13.2 (Mon Dec 14 2026)

#### 🐛 Bug Fix

- actions: switch auto download link [#227](https://github.com/citeproc-py/citeproc-py/pull/227) ([@tmorrell](https://github.com/tmorrell))
- fix: no longer add abbreviation points to already correctly recognised particles [#226](https://github.com/citeproc-py/citeproc-py/pull/226) ([@wgresshoff](https://github.com/wgresshoff))
- tests: exclude some macos runs due to instability of runners [#225](https://github.com/citeproc-py/citeproc-py/pull/225) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 2

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))
- Werner Greßhoff ([@wgresshoff](https://github.com/wgresshoff))

---

# v0.13.1 (Thu Dec 10 2026)

#### 🐛 Bug Fix

- Fix page-range-format for abbreviated ranges and chicago-16 [#224](https://github.com/citeproc-py/citeproc-py/pull/224) ([@kevincommits](https://github.com/kevincommits))

#### Authors: 1

- Kevin ([@kevincommits](https://github.com/kevincommits))

---

# v0.13.0 (Sat Dec 05 2026)

#### 🚀 Enhancement

- fix(sort): mark disambiguation stale after bibliography sorting [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): scope year-suffix detection to the active layout [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): fix localized date probes to supress existing year suffixes [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- Fix ruff errors [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): fix implicit year-suffix placement in dates [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): separate author and editor name expansion [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): apply conditional disambiguation before year suffixes [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- Fix disambiguate-add-givenname without disambiguate-add-names [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): clear stale annotations before recomputing registered items [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): handle macro-based citation disambiguation [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- fix(disambig): clean up probe state after render errors [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- Fix: ruff errors [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- Revert accidental test-suite warning change [#215](https://github.com/citeproc-py/citeproc-py/pull/215) ([@elathrop](https://github.com/elathrop))
- feat(disambig): implement incremental <if disambiguate> using integer levels [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): implement <if disambiguate="true"> condition [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): implement all-names and primary-name givenname expansion [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(names): use et-al-subsequent settings during probe renders [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(disambig): year-suffix sequences restart independently per render group [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(disambig): pass only still-clashing items to dis_years [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(disambig): two bugs in by-cite givenname expansion [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): register items at their individual resolution point [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): unify name count and givenname expansion into a single pass [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(sort): suppress and-connector and et-al in macro sort keys [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(names): suppress et-al when disambiguation expands to all available names [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): implement disambiguate-add-givenname for by-cite rule [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): implement disambiguate-add-names [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(date): exclude accessed date from ambig key computation during probe renders [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- fix(date): suppress implicit year-suffix injection when style has explicit element [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)
- feat(disambig): implement disambiguate-add-year-suffix [#215](https://github.com/citeproc-py/citeproc-py/pull/215) (elathrop@rand.org)

#### 🐛 Bug Fix

- style: add explicit strict= to zip() calls [#223](https://github.com/citeproc-py/citeproc-py/pull/223) ([@tmorrell](https://github.com/tmorrell))
- build: bump minimum required python version to 3.11 [#223](https://github.com/citeproc-py/citeproc-py/pull/223) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 3

- [@elathrop](https://github.com/elathrop)
- elathrop (elathrop@rand.org)
- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.12.3 (Thu Nov 12 2026)

#### 🐛 Bug Fix

- Made missing field test faster [#219](https://github.com/citeproc-py/citeproc-py/pull/219) ([@3top1a](https://github.com/3top1a))
- Fixed variables not being initialized [#219](https://github.com/citeproc-py/citeproc-py/pull/219) ([@3top1a](https://github.com/3top1a))
- Make citeproc-py-styles optional in tests [#222](https://github.com/citeproc-py/citeproc-py/pull/222) ([@hseg](https://github.com/hseg))
- Fix BibTeX name parsing with trailing whitespace [#220](https://github.com/citeproc-py/citeproc-py/pull/220) ([@RClaudiuM](https://github.com/RClaudiuM))

#### Authors: 3

- [@hseg](https://github.com/hseg)
- 3top1a ([@3top1a](https://github.com/3top1a))
- Roman Claudiu (ClaW) ([@RClaudiuM](https://github.com/RClaudiuM))

---

# v0.12.2 (Wed Nov 11 2026)

#### 🐛 Bug Fix

- Add support for 3.15 and remove 3.10 [#221](https://github.com/citeproc-py/citeproc-py/pull/221) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.12.1 (Fri Oct 30 2026)

#### 🐛 Bug Fix

- Render cs:label only when the labelled variable is set [#207](https://github.com/citeproc-py/citeproc-py/pull/207) ([@eseifert](https://github.com/eseifert))

#### Authors: 1

- Erich Seifert ([@eseifert](https://github.com/eseifert))

---

# v0.12.0 (Fri Oct 30 2026)

#### 🚀 Enhancement

- docs: mention ruff in README and CONTRIBUTING [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- test: add ruff to ci [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff B errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff Q errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff I errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff W errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff F errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff E errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- fix: all ruff UP errors [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))
- chore: add ruff config [#212](https://github.com/citeproc-py/citeproc-py/pull/212) ([@alexfikl](https://github.com/alexfikl))

#### Authors: 1

- Alex Fikl ([@alexfikl](https://github.com/alexfikl))

---

# v0.11.1 (Tue Sep 01 2026)

#### 🐛 Bug Fix

- Contributing: update contributing guidelines [#214](https://github.com/citeproc-py/citeproc-py/pull/214) ([@tmorrell](https://github.com/tmorrell))
- coverage: ignore _version.py [#214](https://github.com/citeproc-py/citeproc-py/pull/214) ([@tmorrell](https://github.com/tmorrell))
- tests: recommend tox and modernize coveralls setup [#214](https://github.com/citeproc-py/citeproc-py/pull/214) ([@tmorrell](https://github.com/tmorrell))

#### 🏠 Internal

- tests: remove global, ancient python code, and deprecated load_module [#213](https://github.com/citeproc-py/citeproc-py/pull/213) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.11.0 (Thu Aug 20 2026)

#### 🚀 Enhancement

- test: refresh citeproc seam expectations [#208](https://github.com/citeproc-py/citeproc-py/pull/208) ([@tomatotomata](https://github.com/tomatotomata))
- fix: normalize punctuation at formatter seams [#208](https://github.com/citeproc-py/citeproc-py/pull/208) ([@tomatotomata](https://github.com/tomatotomata))
- Update compatability description [#208](https://github.com/citeproc-py/citeproc-py/pull/208) ([@tmorrell](https://github.com/tmorrell))
- Normalize whitespace and duplicate punctuation at string seams [#208](https://github.com/citeproc-py/citeproc-py/pull/208) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 2

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))
- tomatotomata ([@tomatotomata](https://github.com/tomatotomata))

---

# v0.10.7 (Mon Aug 10 2026)

#### 🐛 Bug Fix

- fix default delimiter [#201](https://github.com/citeproc-py/citeproc-py/pull/201) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.10.6 (Mon Aug 10 2026)

#### 🐛 Bug Fix

- Count citation-number as a variable call in cs:group [#206](https://github.com/citeproc-py/citeproc-py/pull/206) ([@eseifert](https://github.com/eseifert))

#### Authors: 1

- Erich Seifert ([@eseifert](https://github.com/eseifert))

---

# v0.10.5 (Mon Aug 10 2026)

#### 🐛 Bug Fix

- fix(model): add defensive check in get_locale_option() for Locale roots [#209](https://github.com/citeproc-py/citeproc-py/pull/209) ([@kyodai0000](https://github.com/kyodai0000))

#### Authors: 1

- Ondřej Ruml ([@kyodai0000](https://github.com/kyodai0000))

---

# v0.10.4 (Wed Aug 05 2026)

#### 🐛 Bug Fix

- setup.py: Prune imports [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Remove unneeded nonuniversal wheel declaration [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Fix project URL [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Specify license file [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Add missing build dep: lxml [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Use entry points for running scripts [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Use setuptools' builtin multifile longdesc support [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Rely on setuptools' automatic package discovery [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Migrate versioneer to pyproject.toml [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))
- Migrate simple metadata to pyproject.toml [#191](https://github.com/citeproc-py/citeproc-py/pull/191) ([@hseg](https://github.com/hseg))

#### Authors: 1

- [@hseg](https://github.com/hseg)

---

# v0.10.3 (Fri Jul 24 2026)

#### 🐛 Bug Fix

- swap csl 1.0.1 harvard1 for harvard-cite-them-right [#197](https://github.com/citeproc-py/citeproc-py/pull/197) ([@tmorrell](https://github.com/tmorrell))
- tests: add python 3.14 [#199](https://github.com/citeproc-py/citeproc-py/pull/199) ([@tmorrell](https://github.com/tmorrell))

#### 🔩 Dependency Updates

- build(deps): bump actions/setup-python from 6 to 7 [#200](https://github.com/citeproc-py/citeproc-py/pull/200) ([@dependabot[bot]](https://github.com/dependabot[bot]))

#### Authors: 2

- [@dependabot[bot]](https://github.com/dependabot[bot])
- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.10.2 (Tue Jul 21 2026)

#### 🐛 Bug Fix

- Additional chicago style page range formats in csl 1.0.2 [#198](https://github.com/citeproc-py/citeproc-py/pull/198) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.10.1 (Wed Jul 08 2026)

#### 🐛 Bug Fix

- Update GitHub Actions for token and Python version [#196](https://github.com/citeproc-py/citeproc-py/pull/196) ([@tmorrell](https://github.com/tmorrell))
- Better handle decimals in multiple number regex [#195](https://github.com/citeproc-py/citeproc-py/pull/195) ([@tmorrell](https://github.com/tmorrell))
- fix spacing changes in csl 1.0.2 [#195](https://github.com/citeproc-py/citeproc-py/pull/195) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.10.0 (Tue Jul 07 2026)

#### 🚀 Enhancement

- fix: preserve text case for non-english title case [#192](https://github.com/citeproc-py/citeproc-py/pull/192) ([@mairasalazar](https://github.com/mairasalazar))
- Upgrade to csl 1.0.2 [#192](https://github.com/citeproc-py/citeproc-py/pull/192) ([@mairasalazar](https://github.com/mairasalazar))

#### 🔩 Dependency Updates

- Bump actions/checkout from 6 to 7 [#193](https://github.com/citeproc-py/citeproc-py/pull/193) ([@dependabot[bot]](https://github.com/dependabot[bot]))

#### Authors: 2

- [@dependabot[bot]](https://github.com/dependabot[bot])
- Maira Salazar ([@mairasalazar](https://github.com/mairasalazar))

---

# v0.9.3 (Thu Apr 30 2026)

#### 🐛 Bug Fix

- fix: Et_Al looked up literal term name 'variable' instead of the local variable [#190](https://github.com/citeproc-py/citeproc-py/pull/190) ([@Jasaj4](https://github.com/Jasaj4))

#### 🔩 Dependency Updates

- Bump actions/checkout from 4 to 6 [#187](https://github.com/citeproc-py/citeproc-py/pull/187) ([@dependabot[bot]](https://github.com/dependabot[bot]))
- Bump actions/setup-python from 5 to 6 [#186](https://github.com/citeproc-py/citeproc-py/pull/186) ([@dependabot[bot]](https://github.com/dependabot[bot]))

#### Authors: 2

- [@dependabot[bot]](https://github.com/dependabot[bot])
- [@Jasaj4](https://github.com/Jasaj4)

---

# v0.9.2 (Tue Apr 21 2026)

#### 🐛 Bug Fix

- setup: add citeproc-py-styles to tests [#189](https://github.com/citeproc-py/citeproc-py/pull/189) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 1

- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.9.1 (Mon Apr 20 2026)

#### 🐛 Bug Fix

- Add Dependabot configuration for GitHub Actions [#185](https://github.com/citeproc-py/citeproc-py/pull/185) ([@tmorrell](https://github.com/tmorrell))
- tests: drop python 3.9 [#179](https://github.com/citeproc-py/citeproc-py/pull/179) ([@tmorrell](https://github.com/tmorrell))
- Fix ordinal suffixes when style has embedded locale without ordinal terms [#184](https://github.com/citeproc-py/citeproc-py/pull/184) ([@Copilot](https://github.com/Copilot))

#### Authors: 2

- [@Copilot](https://github.com/Copilot)
- Tom Morrell ([@tmorrell](https://github.com/tmorrell))

---

# v0.9.0 (Mon Aug 25 2025)

#### 🚀 Enhancement

- Feature/flexible style loading [#180](https://github.com/citeproc-py/citeproc-py/pull/180) ([@yarikoptic](https://github.com/yarikoptic))

#### Authors: 1

- Yaroslav Halchenko ([@yarikoptic](https://github.com/yarikoptic))

---

# v0.8.3 (Mon Aug 18 2025)

#### 🐛 Bug Fix

- setup: match license label with actual text [#175](https://github.com/citeproc-py/citeproc-py/pull/175) ([@tmorrell](https://github.com/tmorrell))
- Fix Non-existent Terms [#156](https://github.com/citeproc-py/citeproc-py/pull/156) ([@JVickery-TBS](https://github.com/JVickery-TBS))

#### 🏠 Internal

- Remove hardcoded option for auto to onlyPublishWithReleaseLabel [#178](https://github.com/citeproc-py/citeproc-py/pull/178) ([@yarikoptic](https://github.com/yarikoptic))
- release action: missing semicolon [#177](https://github.com/citeproc-py/citeproc-py/pull/177) ([@tmorrell](https://github.com/tmorrell))
- release action: missing quotes [#176](https://github.com/citeproc-py/citeproc-py/pull/176) ([@tmorrell](https://github.com/tmorrell))
- coveralls: try to reenable [#163](https://github.com/citeproc-py/citeproc-py/pull/163) ([@tmorrell](https://github.com/tmorrell))

#### 📝 Documentation

- Fix some formatting issues in README [#164](https://github.com/citeproc-py/citeproc-py/pull/164) ([@alexfikl](https://github.com/alexfikl))

#### Authors: 4

- Alex Fikl ([@alexfikl](https://github.com/alexfikl))
- Jesse Vickery ([@JVickery-TBS](https://github.com/JVickery-TBS))
- Tom Morrell ([@tmorrell](https://github.com/tmorrell))
- Yaroslav Halchenko ([@yarikoptic](https://github.com/yarikoptic))

---

# v0.8.2 (Wed Mar 12 2025)

#### 🏠 Internal

- Explicitly specify utf-8 encoding while reading top level .md files for description [#162](https://github.com/citeproc-py/citeproc-py/pull/162) ([@yarikoptic](https://github.com/yarikoptic))
- Instruct that long description is in markdown and not ReST [#160](https://github.com/citeproc-py/citeproc-py/pull/160) ([@yarikoptic](https://github.com/yarikoptic))

#### Authors: 1

- Yaroslav Halchenko ([@yarikoptic](https://github.com/yarikoptic))

---

# v0.8.1 (Wed Mar 12 2025)

#### 🏠 Internal

- release: checkout with submodules [#159](https://github.com/citeproc-py/citeproc-py/pull/159) ([@yarikoptic](https://github.com/yarikoptic))

#### Authors: 1

- Yaroslav Halchenko ([@yarikoptic](https://github.com/yarikoptic))

---

# v0.8.0 (Wed Mar 12 2025)

#### 🚀 Enhancement

- release: use GitHUb App token for checkout and push [#158](https://github.com/citeproc-py/citeproc-py/pull/158) ([@tmorrell](https://github.com/tmorrell))

#### ⚠️ Pushed to `master`

- Rename CHANGES to CHANGELOG ([@yarikoptic](https://github.com/yarikoptic))

#### 🏠 Internal

- release: switch to using GitHub App to overcome branch protection [#157](https://github.com/citeproc-py/citeproc-py/pull/157) ([@tmorrell](https://github.com/tmorrell))
- Set up `auto` to automate releases [#153](https://github.com/citeproc-py/citeproc-py/pull/153) ([@jwodder](https://github.com/jwodder) [@yarikoptic](https://github.com/yarikoptic))

#### 📝 Documentation

- Convert CHANGES.rst, CONTRIBUTING.rst, and README.md to markdown [#154](https://github.com/citeproc-py/citeproc-py/pull/154) ([@tmorrell](https://github.com/tmorrell))

#### Authors: 3

- John T. Wodder II ([@jwodder](https://github.com/jwodder))
- Tom Morrell ([@tmorrell](https://github.com/tmorrell))
- Yaroslav Halchenko ([@yarikoptic](https://github.com/yarikoptic))

---


# Release 0.7.0 (2025-02-19)

Just to get a release out after long period.

#### Bug fixes

* Better handling of ordinals
* Fix locator conditions (resolves #142)
* Make family name optional
* Allow date parts to not be integers
* Support space macros
* Fix multiple capitals
* Fix parsing BibTex integer values

#### Other changes:

* Removed support for Python 3.6, 3.7, 3.8 and added for 3.10 - 3.13
* Switch versioning to versioneer


# Release 0.6.0 (2021-05-27)

#### Bug fixes

* Various issues on Windows: testing, explicit utf-8 encoding
* Strings with unescaped \ declared r"aw"

#### Other changes:

* Removed support for Python 2.7, 3.5 and added for 3.9
* Travis CI is removed in favor of GitHub actions testing across
  all 3 major OSes (MacOS, Windows, GNU/Linux Ubuntu)
* CSL test-suite progressed from 5779a8c to c3db429


# Release 0.5.1 (2020-03-06)

#### Bug fixed:

* avoid rnc2rng 2.6.2 which breaks installation of citeproc-py

# Release 0.5.0 (2020-02-09)

#### Enhancements:

* handle commas and ampersands in a functional style
* Number: handle commas and ampersands
* added symbol for textquotesingle
* specify fallback locales for fr-CA and es-CL
* improved page number and ranges parsing

#### Bug fixed:

* don't fail on empty page ranges (#90) (bbm)
* detect end of file while parsing incorrect bib (#59) (John Vandenberg)

#### Other changes:

* Removed 3.2-3.4 and added 3.7, 3.8 to supported Pythons
* Refactored locales handling

# Release 0.4.0 (2017-06-23)

#### New features:

* allow specifying the encoding of a BibTeX database file (#20 and #25)
* BibTeX 'month' field: support integers and "<month> <day>" values
* BibTeX 'pages' field: support "10", "10+", "10-12" and "10--12" formats
* BibTeX entry types: map the non-standard 'thesis' and 'report' entries
* update the CSL schema to version 1.0.1 (#5)
* update the CSL locales to commit 49bf3fc0

#### Bug fixed:

* avoid crash when there is nothing to affix (David Lesieur)
* fix BibTeX month to CSL month mapping (#24)
* strip leading/trailing whitespace from BibTeX values (#37)

# Release 0.3.0 (2014-11-07)

#### Major improvements to the BibTeX parser:

* split names into parts and assign them to the equivalent CSL name parts
* fixed handling of accent macros and escaped characters
* more compatible (La)TeX macro handling in general (but still basic)
* handle standard Computer Modern ligatures such as --, ---, and <<
* added unit tests for the BibTeX and LaTeX parsers

#### Other changes:

* disable RelaxNG validation of CSL styles by default (API change)

# Release 0.2.0 (2014-10-25)

* bad cite callback function can determine how a bad cite is displayed (hetsch)
* added option to disable RelaxNG validation (Jasper Op de Coul)
* distutils was replaced with setuptools (Joshua Carp)
* bug fixes (Yaroslav Halchenko, David Lesieur)
* CitationStylesBibliography.bibliography() now returns the list of entries
