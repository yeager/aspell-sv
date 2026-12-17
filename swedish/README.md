# Swedish Aspell dictionary 2026.12.17

This directory contains a standalone Swedish dictionary distribution for Aspell.
It uses the system Aspell engine without modifying the engine itself.

The list contains 945,869 explicit forms from aspell-sv-0.51-0 and the pinned
hunspell-sv revision recorded in stats.json. Free compound joining is disabled
because it accepted known misspellings. Valid unseen compounds can therefore
be rejected; this dictionary is not equivalent to Hunspell's compound grammar.
4,493 candidates were excluded for character/format reasons.

## Release and installation

Install the aspell-sv package from the [APT repository](https://yeager.github.io/debian-repo/)
or the [RPM repository](https://yeager.github.io/rpm-repo/).
[Release files](https://github.com/yeager/aspell-sv/releases/tag/v2026.12.17)
include the dictionary sources, DEB, Fedora 44 x86_64 RPM and source RPM.

This release adds 2,479 forms and removes 49. All 4,340 reviewed forms
must pass Hunspell and Aspell. The review combines 4,200 forms from Swedish
translations and 140 additional technical terms and inflections. Existing
names remain in the base vocabulary. The standalone brand Powershare (T281)
is excluded from this export and tested separately. The export excludes
triple letters even in names and vowels as a project selection criterion.
Tests reject 1,483 deliberately misspelled forms.

## Build and test

Requires Aspell 0.60 and Python 3; the runtime dictionary needs only Aspell.

    make
    make check
    sudo make install

Use `aspell --lang=sv --encoding=utf-8 list` after installation. To test without
installation, run `make check`. Override ASPELL, DESTDIR, dictdir or datadir as
needed. RWS files are architecture-dependent: compile on the destination
platform or install a matching RPM. The Debian package compiles its hash on
installation and is Architecture: all.

## Reproduce the lexical conversion

Obtain https://ftp.gnu.org/gnu/aspell/dict/sv/aspell-sv-0.51-0.tar.bz2 and
https://github.com/yeager/hunspell-sv at commit
bc9d15a6251ee2404e05686859c23e219268e6f4. Verify source-sha256.json, unpack,
and run:

    git show 8c251dd7f8a961116ee2426c7141c2e398cd71e2:swedish/sv.wl > /tmp/previous.wl
    python3 tools/convert.py /path/to/hunspell-sv /path/to/aspell-sv-0.51-0 /tmp/converted /tmp/previous.wl
    cmp sv.wl /tmp/converted/merged.txt
    python3 tools/validate.py /path/to/hunspell-sv

The exported merged.txt is this distribution's sv.wl. The package's sv.dat
additionally declares data-encoding utf-8 for install-time hash generation.
The old FSF postal address in the phonetic-file comment is updated.
No network access or regeneration of lexical data occurs during package builds.

## Packaging

Debian/Ubuntu: `dpkg-buildpackage -b -us -uc` with debhelper-compat 13,
dictionaries-common-dev, aspell, make and Python 3 installed.

RPM/Fedora: use packaging/rpm/aspell-sv.spec with a tarball of this directory
named aspell-sv-2026.12.17.tar.gz. The native-architecture RPM depends on
Aspell and installs in its dictionary directory. An SRPM permits other
architectures to rebuild the same source.

## Provenance and licenses

COPYING.aspell and Copyright.aspell retain the original LGPL 2.1 terms with
updated FSF address information. sv_phonet.dat has a separate GPL-2.0-or-later
notice by Martin Norbäck; COPYING.GPL2 supplies that license text.
LICENSE.hunspell preserves the modern source's LGPL 3 declaration; COPYING
and COPYING.LESSER contain GPL 3 and LGPL 3. The conversion/build contributions
are provided under LGPL 3. The source inventories do not establish a complete
rights audit for every lexical input, nor resolve combined redistribution
terms. Formal distribution acceptance requires that separate review.

This is a third-party dictionary, not an official GNU or distribution
release. Upstream review: https://github.com/GNUAspell/aspell/issues/692

## Swedish consonant deletion

Tests cover reduced compounds such as äggula, glasstrut, nattåg and tillåta,
and reject their triple-consonant misspellings. Hyphenated spellings such as
ägg-gula, till-låta and glass-skål are included as explicit reviewed forms.
This checks spellings; it does not implement automatic line breaking.
See https://frageladan.isof.se/faqs/31080 and
https://frageladan.isof.se/faqs/30528. The rule concerns consonants, not vowels.

## Reviewed Swedish rules

Språkrådet (Isof) is the primary authority for language and writing rules.
Follow the [language policy](docs/sprakpolicy.md) and
[reviewed catalogue](docs/svenska-regler.md). SAOL supplies individual spelling
and inflection evidence in accordance with Språkrådet's guidance. The numerical
style advice is contextual; there is no automatic cutoff at nine, ten or twelve.

The conversion applies the 29 entries in lexical-corrections.json to both
source lists, removing nine misspellings from the legacy input. These are
reviewed word-level corrections, not a general character replacement rule.
The converter validates their evidence against the bundled rule catalogue
before applying exclusions, including when reproducing the historical lexical
source pin. `make check` validates the catalogue, corrections and context/word
boundary offline. These checks do not replace review of the source wording.

The rule catalogue, language policy, examples and policy validator are copied
from [hunspell-sv at bc9d15a](https://github.com/yeager/hunspell-sv/tree/bc9d15a6251ee2404e05686859c23e219268e6f4).
The correction list follows the same revision.

Package checks use libaspell directly for 201 accepted and 49 rejected whole
words, 233 sourced word cases, and compare every compiled form with sv.wl.
Grammar and style examples are documented separately; word acceptance does
not validate a sentence.
