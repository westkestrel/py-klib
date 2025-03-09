'''
This module defines media-timestamp functions that will be called by other
modules. It is *not* intended as a standalone executable script, though you
can run it that was for development/debugging purposes and pass the path of
a file you which to examine.
'''

from datetime import datetime, timedelta
import os
import re
import subprocess
import sys
from .args import parser
from .log import debug, fatal, vlog

def get_date(path):
    return get_filesystem_date(path)

# We will check the fields in this order and
# accept the results of the first hit
EXIF_DATE_FIELDS = [
    'Date/Time Original',
    'Creation Date',
    'Create Date',
    'Track Create Date',
    'Media Create Date',
    'Modify Date',
    'Track Modify Date',
    'Media Modify Date',
    'File Modification Date/Time',
    'File Access Date/Time',
    'File Inode Change Date/Time',
]

METADATA_CACHE = dict()
FILESYSTEM_CACHE = dict()

def get_image_path(metadata_path):
    path = os.path.splitext(metadata_path)[0] + '.HEIC'
    path = re.sub(r'_\w(\d{4})', r'_\1', path)
    return path

def get_date(path):
    '''
    Extract the media creation date (as a Date object) using intelligent heuristics.
    Specifically,
    - for images, use the file modification time rather than parsing the EXIF
    - for metadata files and live-photo videos, use the date of the corresponding image
    - include customer timezone corrections as required (see adjust_timezone())
    '''
    if path.endswith('MOV') or path.endswith('.AAE'):
        image_path = get_image_path(path)
        if os.path.exists(image_path): return get_filesystem_date(image_path)
    return get_filesystem_date(path)

def get_metadata_date(path):
    '''
    Extract the media creation date (as a Date object) from the metadata embedded
    within the named image or video file.  If none available, return the file
    modification date.
    '''
    locase_path = path.lower()
    if locase_path in METADATA_CACHE: return METADATA_CACHE[locase_path]
    
    result = subprocess.run(['exiftool', path], stdout=subprocess.PIPE)
    fields = dict()
    for line in result.stdout.decode('utf-8').split('\n'):
        if len(line) == 0: continue
        try: key, value = re.match(r'^([^:]+?)\s*:\s+(.*)$', line).group(1,2)
        except AttributeError: fatal('could not parse EXIF line: %s' % line)
        fields[key] = value
    date = None
    for key in EXIF_DATE_FIELDS:
        if key in fields:
            value = fields[key]
            value = re.sub(r'(\d{4}):(\d{2}):(\d{2}) ', r'\1-\2-\3T', value)
            value = re.sub(r'([.]\d{2})$', lambda m: m.group(1) + '0', value)
            try: date = adjust_timezone(datetime.fromisoformat(value), path)
            except ValueError as error: fatal('%s: %s: %s' % (path, key, error))
            break
    if date is None:
        date = get_filesystem_date(path)
    METADATA_CACHE[locase_path] = date
    return date
    
def get_filesystem_date(path):
    '''
    Return the file modification date (as a Date object) of the named file.
    '''
    locase_path = path.lower()
    if locase_path in FILESYSTEM_CACHE: return FILESYSTEM_CACHE[locase_path]
    extension = os.path.splitext(path)[1]
    if extension == '.xmp':
        for suffix in ['.cr2', '.heic', '.mov', '.mp4', '.tif', '.tiff']:
            image_path = locase_path.replace('.xmp', suffix)
            if image_path in FILESYSTEM_CACHE:
                return FILESYSTEM_CACHE[image_path]
        error('No image/movie file to go along with %s' % path)
    date = adjust_timezone(datetime.fromtimestamp(os.stat(path).st_mtime), path)
    FILESYSTEM_CACHE[locase_path] = date
    return date

def adjust_timezone(date, path):
    '''
    Sometimes I forget to adjust the time of my SLR when I move timezones.  This
    function can be used to correct for that.

    To enable correction, change False to True in the conditional and change the
    filename to the first filename in the new timezone.
    '''
    if True and path.endswith('.CR2') and os.path.basename(path) >= 'IMG_0826.CR2':
        new_date = date + timedelta(hours=1)
        vlog('tweaking %s from %s to %s' % (path, date, new_date))
        return new_date
    return date
    
if __name__ == '__main__':
    parser.add_argument('files', nargs='+', metavar='FILES', default=None,
        help='files to process.')
    options = parser.parse_args(description=__doc__)
    for path in options.files:
        print('%s: %s' % (path, get_media_date(path)))
