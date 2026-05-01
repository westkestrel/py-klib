# Python utility-code library

This library contains useful functions that can be shared by python scripts.

At this early stage of the projects's development I am not publishing it to PyPI.
To use the library, create a git repository for your project, then use the **git submodule**
command to check out a clone of the repository within your project's *bin* or *src* folder.

```bash
git init # if you haven't already done so
mkdir -p bin # if you haven't already done so
git submodule add https://github.com/westkestrel/py-klib bin/klib
git commit -m 'Add py-klib submodule as bin/klib/'
```

You can then write scripts that import and utilizes the shared library code.

```bash
cat > bin/my-script.py << EOF
#!/usr/bin/env python3
'''
A sample script
'''

from .klib.args import parser
from .klib.log import log, debug, fatal

def main():
    log('a log statement')
    vlog('a verbose log statement')
    debug('a debug statement')
    fatal('a fatal statement')
    log('this line will never be printed')

if __name__ == '__main__':
    parser.parse_args(description=__doc__)
    main()
EOF
chmod 755 bin/my-script.py
echo STANDARD && bin/my-script.py
echo VERBOSE && bin/my-script.py -v
echo DEBUG && bin/my-script.py -g
echo SILENT && bin/my-script.py -s
echo HELP && bin/my-script.py -h
```

## Updating

If you want to update to a newer version of the library, pull the latest version (or the version of your choosing) and then update your git repository to reference the new submodule version.

```bash
cd bin/klib
git pull # note that this is updating klib, not the project that contains it
cd ../..
git add bin/klib
VERSION=$(grep version bin/klib/pyproject.toml | head -n 1 | sed 's/[^0-9.]//g')
git commit -m "Updated klib to $VERSION"
```



## Making Changes

### Version numbering

This project follows [Semantic Versioning](https://semver.org), in which the version number consists of three parts: major, minor, and patch. In general you should

- increment the **patch** number for bug fixes.
- increment the **minor** number (and reset the patch to zero) for backward-compatible enhancements
- Increment the **major** number (and reset the minor and patch to zero) for breaking changes.

Right now the project is in pre-launch mode (major version zero) so we are using a modified numbering strategy:

- increment the **patch** number for bug fixes and backward-compatible enhancements
- increment the **minor** number for breaking changes
- increment the **major** number (and delete these modified rules from the README) when the project is stable and ready for use in production code.

### Branching Strategy

Create a new branch off of *main* with name *v/x.y.z* where x, y, and z are your new major, minor, and patch version (e.g., *v/0.3.3*).  After making your changes, your final commit should update the **CHANGELOG.md** and **pyproject.toml** files with the new version number and description of your changes. Then merge your changes into the main branch.

```bash
git checkout main
git merge v/x.y.z
```

