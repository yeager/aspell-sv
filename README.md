# Swedish dictionary for GNU Aspell

[Release 2026.12.17](https://github.com/yeager/aspell-sv/releases/tag/v2026.12.17)
contains **945,869 explicit word forms**. This update adds 2,479 forms and
removes 49. The dictionary lives in [swedish/](swedish/README.md) and works
with the system Aspell engine. You do not need to rebuild GNU Aspell.

## Install

Follow the repository setup instructions for your distribution, then install
the package with the corresponding command.

| Repository | Package | Command |
| --- | --- | --- |
| [Debian APT](https://yeager.github.io/debian-repo/) | Architecture-independent DEB | `sudo apt update && sudo apt install aspell-sv` |
| [Fedora 44 RPM](https://yeager.github.io/rpm-repo/) | x86_64 | `sudo dnf install aspell-sv` |

The DEB compiles the dictionary on installation. The RPM includes a native
dictionary. The release also provides a source RPM and a dictionary-only
source archive. In Ordverk, update the Swedish Aspell resource to build a
private copy without changing the system installation.

## Check spelling

```sh
printf '%s\n' nattåg natttåg äggula ägggula | aspell --lang=sv --encoding=utf-8 list
```

With a clean personal dictionary, only `natttåg` and `ägggula` should appear.
Free compound joining is disabled to reduce false positives, so Aspell may
flag valid compounds missing from the list.

## Verify the dictionary

Run `make -C swedish check` with Aspell and Python 3 installed. The tests
compare every compiled form with the source list, check 4,340 reviewed
forms and reject 1,483 deliberately misspelled triple-letter variants.
See the [dictionary guide](swedish/README.md) for conversion instructions,
language policy and licenses, and the [changelog](swedish/CHANGELOG.md)
for release history.

This is an independent dictionary project. The upstream engine is unchanged.
See [GNU Aspell issue 692](https://github.com/GNUAspell/aspell/issues/692).

## Upstream GNU Aspell build notes

This is the Git repository for GNU Aspell.

http://aspell.net

The following packages need to be installed to build this package
from Git:
  * perl (I use v5.6.0 but other versions may work)
  * libtool
  * gettext
  * autoconf
  * automake
  * makeinfo

Before the build:
```
./autogen

./configure --disable-static <options>
# or ./config-opt <options> or ./config-debug <options>
```

The `./config-*` will set things up for easier development.  If you want
to install Aspell to use it rather than develop with it, then use the
normal `configure`.  When `config-*` is used the default things will be
installed in `<build dir>/inst` for easier testing and debugging. You
can change that by using the `--prefix` option.

Autogen should be run whenever anything but the source files or
Makefile.am files are modified.

Then to build and install:
```
make
make install
```

You will then need to install a dictionary package for the new Aspell.
You can find them at http://aspell.net.  If Aspell is installed
somewhere other than `/usr/local`, you will probably need to add
`<prefix>/bin` to your PATH or make symbolic links to the executable in
order for the dictionary to build correctly.

To run the debugger on these programs, if they are not installed, use
```
libtool gdb <debugger parms>
```
or
```
libtool --mode execute <your debugger> <debugger parms>
```
For example, to debug aspell with ddd use
```
libtool --mode execute ddd prog/.libs/aspell
```

Using libtool is necessary to make sure the shared libraries get loaded
right. If you debug them after they are installed this will not be
necessary.
