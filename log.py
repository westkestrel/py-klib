'''
This module defines logging functions that will be called by other
modules. It is *not* a standalone executable script.
'''

import sys
from .args import parser, options

parser.add_argument('-v', '--verbose', dest='is_verbose',
    action='store_const', const=True, default=False,
    help='''
        Describe what is being done.
    ''')
parser.add_argument('-g', '--debug', dest='is_debugging',
    action='store_const', const=True, default=False,
    help='''
        Lots of debugging output.
    ''')
parser.add_argument('-s', '--silent', dest='is_silent',
    action='store_const', const=True, default=False,
    help='''
        No output.
    ''')
    
class LogCounts:
    def __init__(self):
        self.debugs = 0
        self.vlogs = 0
        self.logs = 0
        self.stages = 0
        self.warnings = 0
        self.errors = 0
        self.fatals = 0
        
    def reset(self):
        '''
        Reset all log counts to zero. You should do this between
        unit tests.
        '''
        self.debugs = 0
        self.vlogs = 0
        self.logs = 0
        self.stages = 0
        self.warnings = 0
        self.errors = 0
        self.fatals = 0

log_counts = LogCounts()

def debug(*args, trailing_newline=True):
    '''
    Print to stderr if -g or --debug was passed to the script.
    '''
    log_counts.debugs += 1
    if not options.is_debugging:
        return
    args = tuple(args)
    if len(args) > 0: eprint('Debug:', *args, trailing_newline=trailing_newline)
    else: eprint(trailing_newline=trailing_newline)
    
def vlog(*args, trailing_newline=True):
    '''
    Print to stderr if -v or --verbose was passed to the script.
    '''
    log_counts.vlogs += 1
    if not options.is_verbose:
        return
    eprint(*args, trailing_newline=trailing_newline)
    
def log(*args, trailing_newline=True):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    '''
    log_counts.logs += 1
    if options.is_silent:
        return
    eprint(*args, trailing_newline=trailing_newline)
    
stage = 0
def log_stage(*args, trailing_newline=True):
    '''
    Like log(), but prefixes with an auto-incrementing stage number.
    '''
    log_counts.stages += 1
    if not options.is_silent:
        eprint('\n## Stage %d:' % log_counts.stages, *args, trailing_newline=trailing_newline)
    
def warn(*args, trailing_newline=True):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    '''
    log_counts.warnings += 1
    if options.is_silent:
        return
    args = tuple(args)
    if len(args) > 0: eprint('Warning:', *args, trailing_newline=trailing_newline)
    else: eprint()
    
def error(*args, trailing_newline=True):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    '''
    log_counts.errors += 1
    if options.is_silent:
        return
    args = tuple(args)
    if len(args) > 0: eprint('Error:', *args, trailing_newline=trailing_newline)
    else: eprint()
    
def fatal(*args, trailing_newline=True):
    '''
    Print to stderr and terminate the script.
    '''
    log_counts.fatals += 1
    eprint('Fatal:', *args, trailing_newline=trailing_newline)
    sys.exit(1)
    
def eprint(*args, trailing_newline=True):
    '''
    Like the built-in print(), but writes to stderr.
    '''
    sys.stderr.write(' '.join(map(str, args)) + ('\n' if trailing_newline else ''))
    sys.stderr.flush()

if __name__ == '__main__':
    fatal('Do not run this script directly; import functions from it into your other scripts.')
