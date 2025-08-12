#!/usr/bin/env
# -*- coding: utf-8 -*-
"""
Run unit tests

See:
    http://pyunit.sourceforge.net/pyunit.html
"""
import unittest
import os


__HERE__=os.path.abspath(__file__).rsplit(os.sep,1)[0]+os.sep


class Test(unittest.TestCase):
    """
    Run unit test
    """

    def setUp(self):
        pass
        
    def tearDown(self):
        pass
        
    def checkTypes(self,requireTypes=False,disableAnyType=False):
        """
        check pep484 type flags
            (https://www.python.org/dev/peps/pep-0484)
        requires use of the mypy package
            pip install mypy
            
        :param requireTypes: require type hints on all variables/members
        :param disableAnyType: disable use of the "Any" type
        
        See:
            https://mypy.readthedocs.io/en/latest/command_line.html#command-line
            https://mypy.readthedocs.io/en/latest/config_file.html#config-file
        """
        import os
        import subprocess
        files=[]
        for f in os.listdir('.'):
            if os.path.isfile(f) and f.endswith('.py') and f not in ('__init__.py','setup.py','install.py','test.py'):
                files.append(f)
        if files:
            cmd=['mypy']
            if requireTypes:
                cmd.append('--disallow-untyped-calls')
                cmd.append('--disallow-untyped-defs')
                cmd.append('--disallow-incomplete-defs')
                cmd.append('--disallow-untyped-decorators')
            if disableAnyType:
                cmd.append('--disallow-any-expr')
                cmd.append('--disallow-any-decorated')
                cmd.append('--disallow-any-explicit')
                cmd.append('--disallow-any-generics')
            for file in files:
                if file.find(' ')>0:
                    cmd.append('"%s"'%(file.replace('"','\\"')))
                else:
                    cmd.append(file)
            cmd=' '.join(cmd)
            print(cmd)
            out,_=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT).communicate()
            out=out.decode('utf-8','ignore').strip()
            if out.find(' error:')>=0:
                print(out)
                assert False
         
    def testName(self):
        # TEST GOES HERE
        self.checkTypes(requireTypes=True,disableAnyType=False)

        
def testSuite():
    """
    Combine unit tests into an entire suite
    """
    testSuite = unittest.TestSuite()
    testSuite.addTest(Test("testName"))
    return testSuite
        
        
def cmdline(args):
    """
    Run the command line

    :param args: command line arguments (WITHOUT the filename)
    """
    """
    Run all the test suites in the standard way.
    """
    unittest.main()


if __name__=='__main__':
    import sys
    cmdline(sys.argv[1:])
