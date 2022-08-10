'''
This module defines applescript-related functions that will be called by other
modules. It is *not* a standalone executable script.
'''

import applescript
import os
from args import parser, options

parser.add_argument('-t', '--test', dest='is_testing',
    action='store_const', const=True, default=False,
    help='''
        Output commands instead of executing them.  After examining
        this output (just stdout, not stderr) to satisfy yourself
        that it is correct, you should be able to pipe it to bash
        to perform the work.
    ''')

def open_with_application(path, application=None):
    if application is None:
        command = 'open "%s"' % path
    elif ' ' in application:
        command = 'open -a "%s" "%s"' % (application, path)
    else:
        command = 'open -a %s "%s"' % (application, path)
    if options.is_testing:
        print(command)
    else:
        os.system(command)

def run_applescript(script):
    if options.is_testing:
        command = 'osascript -e - << EOF\n%s\nEOF' % script
        print(command)
    else:
        applescript.run(script)

if __name__ == '__main__':
    fatal('Do not run this script directly; import functions from it into your other scripts.')
