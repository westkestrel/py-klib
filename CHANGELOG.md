# 0.3.3 (May 1, 2025)

Add a *pyproject.toml* file and update the installation instructions in the README.
Note that I am adding the pyproject file to give me a place to formally declare the
project version number. I am *not* yet publishing the module to PyPI.

# 0.3.2 (Sep 10, 2025)

## log module

Bugfix: the elog() command was logging to stdout, not stderr.

# 0.3.1 (Mar 11, 2024)

## args module

When calling `parser.parse_args(description=__doc__)`, if the doc comment contains a
line consisting of three hyphens (---) then when the user runs the script with -h/--help
the text above the hyphens will appear above the argument description, and the text below
the hyphens will appear below.

If the doc comment does not contain any hyphens then the usual "first paragraphs appears
above, remaining paragraphs appear below" logic will hold true.

# 0.3.0 (Mar 11, 2024)

## log module

Replace trailing_newline (boolean) parameters with sep, end, file, and flush parameters
(for parity with the built-in print() function).

The log(), vlog(), and log_stage() now write to stdout.  The debug, warn, error, etc.
functions continue to write to stderr.

Add new elog(), evlog(), and elog_stage() functions that write to stderr, for people who
still want that behaviour. Note that the following two calls are equivalent:
  elog('some text') 
  log('some text', file=sys.stderr)
  
Update the text of the documentation for the -t/--test command-line argument.

# 0.2.0 (May 2, 2024)

## log module

Add a reset() function that can be called before unit tests to set all log counts to zero,
so the test can assert that the expected number of log calls were invoked.

Add an optional trailing_newline parameter to all of the log functions. This defaults to
True, and callers can pass False to suppress the trailing newline (and force a flush).

# 0.1.1 (October 9, 2022)

## args module

### args.parse_args()

Now handles complex script descriptions better. To wit: it preserves newlines and other
whitespace.

Now accepts an optional argv parameter, which will override the actual sys.argv.  This is
primarily for the benefit of unit tests.

## cmd module

### cmd.mkdir()

Now short-circuits if the path exists rather than if it is a directory.  This is primarily
for the benefit of unit tests that mock isdir() to simply check the path for a file
extension.

### cmd.rename()

New function which renames (or moves) files and directories.

### cmd.rmdir()

New function which deletes directories if they are empty.

# 0.1.0 (October 8, 2022)

Initial internal release.

## Files and what they do, in order of likely utility

### args.py

This is the most basic script in the library, and is used by all of the others.  It
exports a **parser** object which strongly resembles the one created by the standard
`argparse.ArgumentParser()` call, and an **options** object which strongly resembles
the results of calling `parser.parse_args()`.

The idea is that modules import **parser** and call `parser.add_argument(...)` to register
their command-line arguments, and import **options** and reference it from within any
functions that need to know what flags the user passed when they ran the script.  Each
module declares (and then refers to) only those options that the module cares about.

The main module also imports **parser** and **options** and can add arguments of its
own, and then calls `parser.parse_args(__doc__)` before commencing execution.  The
imported **options** object will have been populated with all of the options, and now
the main script and all libraries can refer to those options when executing.

### log.py

Declares arguments -v (--verbose), -s (--silent), and -g (--debug), and exports several
logging functions:
- `eprint()`: like print, but writes to stderr. All of the other logging functions use this
  one to write their output to stderr.
- `log()`: outputs so long as the silent flag was not passed
- `log_stage()`: like log(), but prefixes an auto-incrementing "stage" number. Use this to
  separate the log output into meaningful chunks.
- `vlog()`: outputs only if the verbose flag was passed
- `debug()`: outputs only if the debug flag was passed
- `warn()`: outputs a warning (unless the silent flag was passed)
- `error()`: outputs an error message (unless the silent flag was passed)
- `fatal()`: outputs an error message and terminates the script with status code 1

It also exports a single object, log_counts with integer fields debugs, vlogs, logs, etc.
that your code can reference to see how many messages have been logged (i.e., so you can
abort execution after a certain number of errors).

### cmd.py

Declares arguments -t (--test) and -f (--force), and exports functions for performing
filesystem operations:
- `mkdir(path)`: creates the named directory, and all required ancestor directories
- `hardlink(path, destination)`: creates hard-link of a file
- `unlink(path)`: removes a file

### applescript.py

Declares argument -t (--test) and exports two functions:
- `open_with_application(file, application)`: Like unix `open -A APP FILE` command.
- `run_applescript(script)`: Runs the given script.

### media.py

Export functions for examining photo and video metadata:
- `get_date(path)`: extracts the most meaningful date available from the file
- `get_metadata_date(path)`: extracts the most meaningful date available in the EXIF data
- `get_filesystem_date(path)`: returns the file's modification date

