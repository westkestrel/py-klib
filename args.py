'''
This module provides a general-purpose mechanism for other modules to register
their command-line arguments.  It is *not* a standalone script.

To use it, import parser and options.  Call parser.add_argument() to register your
module's command-line options, and refer to options to get the values.  See the standard
argparse module for more details).

Note that if two different modules register the same argument an exception will be thrown.
'''

import argparse

class _Module:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs

class _Options:
    def __init__(self):
        pass
        
class Parser:
    def __init__(self, options):
        self.scratch_parser = argparse.ArgumentParser(description='YOU SHOULD NEVER SEE THIS')
        self.options = options
        self.modules = list()
        
    def add_argument(self, *args, **kwargs):
        '''
        This method is functionally identical to argparse.ArgumentParser.add_argument().
        Call it to register your module's command-line arguments.
        '''
        try:
            self.scratch_parser.add_argument(*args, **kwargs)
        except argparse.ArgumentError as error:
            # it is known that cmd and applescript both declare Test
            if args[0] == '-t' and args[1] == '--test': return
            raise error
        module = _Module(*args, **kwargs)
        self.modules.append(module)
        
    def parse_args(self, description, argv = None):
        '''
        This method combines the argparse.ArgumentParser constructor and parse_args()
        method.  Call it to parse the command-line arguments and return an options
        object (the same options object that you an import directly from this module).
        '''
        dlines = description.split('\n\n')
        parser = argparse.ArgumentParser(
            description=dlines[0],
            epilog='\n\n'.join(dlines[1::]),
            formatter_class=argparse.RawDescriptionHelpFormatter)
        attributes = list()
        for module in self.modules:
            parser.add_argument(*module.args, **module.kwargs)
            try: attributes.append(module.kwargs['dest'])
            except KeyError: attributes.append(module.args[0])
        parsed_options = parser.parse_args(argv)
        for attr in attributes:
            setattr(self.options, attr, getattr(parsed_options, attr))
        return self.options
        
options = _Options()
parser = Parser(options)

if __name__ == '__main__':
    parser.add_argument('-g', '--debug', dest='is_debugging',
        action='store_const', const=True, default=False,
        help='''
            display a message to show that the flag was recognized
        ''')
    parser.parse_args(__doc__)
    if options.is_debugging:
        print('You passed the -g (--debug) flag')
    else:
        print('You did not pass a flag')
