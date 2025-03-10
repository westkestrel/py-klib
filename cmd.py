'''
This module defines filesystem-alteration functions that will be called by other
modules. It is *not* a standalone executable script.
'''

import os
from .args import parser, options
from .log import fatal

parser.add_argument('-f', '--force', dest='should_overwrite',
    action='store_const', const=True, default=False,
    help='''
        Replace existing files in destination directory.
    ''')
parser.add_argument('-t', '--test', dest='is_testing',
    action='store_const', const=True, default=False,
    help='''
        Print commands instead of executing them (even if --silent
        was passed).  After examining this output to satisfy yourself
        that it is correct, you should be able to pipe it to bash
        to perform the work.
    ''')

extant_dirs = set()
def mkdir(path):
    '''
    Creates a directory (and its ancestors), if it does not already exist.
    '''
    if path not in extant_dirs:
        extant_dirs.add(path)
        if options.is_testing:
            print('mkdir -p "%s"' % path)
        else:
            _mkdir(path)
            
def _mkdir(path):
    if os.path.exists(path):
        return
    parent = os.path.dirname(path)
    _mkdir(parent)
    os.mkdir(path)
        
def hardlink(source, destination):
    '''
    Creates a hard-link from the source to the destination.  Will throw
    an exception if the source does not exist.  If the destination exists
    will either overwrite or skip, depending on options.should_overwrite
    '''
    should_remove_extant_destination_file = False
    if os.path.exists(destination):
        source_inode = os.stat(source).st_ino
        destination_inode = os.stat(destination).st_ino
        if source_inode == destination_inode or not options.should_overwrite:
            if options.is_testing and options.is_verbose:
                print('# ln -f "%s" "%s" # destination already exists' % (source, destination))
            return
        should_remove_extant_destination_file = True
    
    
    if options.is_testing:
        print('ln -f "%s" "%s"' % (source, destination))
    else:
        if should_remove_extant_destination_file: os.unlink(destination)
        os.link(source, destination)

def unlink(path):
    '''
    Deletes the file at the requested path.  Will raise an exception if the
    file does not exist.
    '''
    if options.should_overwrite:
        if options.is_testing:
            print('rm -f "%s"' % path)
        elif os.path.exists(path):
            os.unlink(path)
    else:
        if options.is_testing:
            print('rm "%s"' % path)
        else:
            os.unlink(path)

def rmdir(path):
    '''
    Deletes the folder at the requested path.  Will fail if the directory is not empty.
    '''
    if options.is_testing:
        print('rmdir "%s"' % path)
    elif os.path.exists(path):
        os.rmdir(path)

def rename(path, new_path):
    '''
    Moves a file to a new location, creating the parent directories if necessary.
    '''
    if path == new_path:
        return
    if not os.path.exists(os.path.dirname(new_path)):
        mkdir(os.path.dirname(new_path))
    if options.should_overwrite:
        if options.is_testing:
            print('rm -f "%s"' % new_path)
            print('mv -n "%s" "%s"' % (path, new_path))
        else:
            if os.path.exists(new_path):
                os.unlink(new_path)
            os.rename(path, new_path)
    else:
        if options.is_testing:
            print('mv -n "%s" "%s"' % (path, new_path))
        else:
            os.rename(path, new_path)

if __name__ == '__main__':
    fatal('Do not run this script directly; import functions from it into your other scripts.')
