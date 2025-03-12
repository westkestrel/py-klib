'''
This module defines logging functions that will be called by other
modules. It is *not* a standalone executable script.

Note that log(), vlog(), and log_stage() write to stdout by
default, and all other functions write to stderr by default.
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

def debug(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Print to stderr if -g or --debug was passed to the script.
    '''
    log_counts.debugs += 1
    if not options.is_debugging:
        return
    args = tuple(args)
    if len(args) > 0: print('Debug:', *args, sep=sep, end=end, file=file, flush=flush)
    else: print(sep=sep, end=end, file=file, flush=flush)
    
def vlog(*args, sep=' ', end='\n', file=sys.stdout, flush=False):
    '''
    Print to stdout if -v or --verbose was passed to the script.
    '''
    log_counts.vlogs += 1
    if not options.is_verbose:
        return
    print(*args, sep=sep, end=end, file=file, flush=flush)
    
def log(*args, sep=' ', end='\n', file=sys.stdout, flush=False):
    '''
    Print to stdout unless -s or --silent was passed to the script.
    '''
    log_counts.logs += 1
    if options.is_silent:
        return
    print(*args, sep=sep, end=end, file=file, flush=flush)
    
def evlog(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Print to stderr if -v or --verbose was passed to the script.
    (equivalent to vlog(..., file=sys.stderr))
    '''
    log_counts.vlogs += 1
    if not options.is_verbose:
        return
    print(*args, sep=sep, end=end, file=file, flush=flush)
    
def elog(*args, sep=' ', end='\n', file=sys.stdout, flush=False):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    (equivalent to log(..., file=sys.stderr))
    '''
    log_counts.logs += 1
    if options.is_silent:
        return
    print(*args, sep=sep, end=end, file=file, flush=flush)
    
def log_stage(*args, sep=' ', end='\n', file=sys.stdout, flush=False):
    '''
    Like log(), but prefixes with an auto-incrementing stage number.
    '''
    log_counts.stages += 1
    if not options.is_silent:
        print('\n## Stage %d:' % log_counts.stages, *args, sep=sep, end=end, file=file, flush=flush)

def elog_stage(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Like elog(), but prefixes with an auto-incrementing stage number.
    '''
    log_counts.stages += 1
    if not options.is_silent:
        print('\n## Stage %d:' % log_counts.stages, *args, sep=sep, end=end, file=file, flush=flush)
    
def warn(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    '''
    log_counts.warnings += 1
    if options.is_silent:
        return
    args = tuple(args)
    if len(args) > 0: print('Warning:', *args, sep=sep, end=end, file=file, flush=flush)
    else: print(sep=sep, end=end, file=file, flush=flush)
    
def error(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Print to stderr unless -s or --silent was passed to the script.
    '''
    log_counts.errors += 1
    if options.is_silent:
        return
    args = tuple(args)
    if len(args) > 0: print('Error:', *args, sep=sep, end=end, file=file, flush=flush)
    else: print(sep=sep, end=end, file=file, flush=flush)
    
def fatal(*args, sep=' ', end='\n', file=sys.stderr, flush=False):
    '''
    Print to stderr and terminate the script.
    '''
    log_counts.fatals += 1
    print('Fatal:', *args, sep=sep, end=end, file=file, flush=flush)
    sys.exit(1)
    
if __name__ == '__main__':
    fatal('Do not run this script directly; import functions from it into your other scripts.')
