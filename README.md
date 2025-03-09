# Python shared-code library

This folder contains code that can be shared by python scripts.

To use it, create a git repository for your project, then use the git submodule command to
check out a clone of the repository within your source code.

```
mkdir bin
cd bin
git init
git submodule add /Volumes/Code/git/python/lib lib
git commit -m 'Add lib submodule'
```

You can then write scripts that import and utilizes the shared library code.

```
cat > my-script.py << EOF
EOF
#!/usr/bin/env python3
'''
A sample script
'''

from .lib.args import parser
from .lib.log import log, debug, fatal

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
chmod 755 my-script.py
echo STANDARD && ./my-script.py
echo VERBOSE && ./my-script.py -v
echo DEBUG && ./my-script.py -g
echo SILENT && ./my-script.py -s
echo HELP && ./my-script.py -h
```
