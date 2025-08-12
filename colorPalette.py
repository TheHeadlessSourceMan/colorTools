#!/usr/bin/env
# -*- coding: utf-8 -*-
"""
Manipulate palettes containing sets of colors
"""
import typing
import collections.abc
from .color import Color


class ColorPalette(collections.abc.MutableMapping):
    """
    Manipulate palettes containing sets of colors
    """

    def __init__(self,name:str='',colors:Color=None):
        self.name:str=name
        self._colors:typing.Dict[str,Color]={}
        self.extend(colors)

    def add(self,name:str,value:Color)->None:
        """
        add a single named color
        """
        self._colors[name]=value

    def extend(self,
        colors:typing.Union[typing.Dict[str,Color],typing.List[Color],Color]
        )->None:
        """
        add multiple colors to the palette

        :param colors: can be
            a dict of {name:color}
            a list of colors
            a single color
        """
        if isinstance(colors,(list,tuple)):
            for item in colors:
                self.append(item)
        elif hasattr(colors,'keys'): # it's a dict
            for k,v in colors.items():
                self.add(k,v)
        else:
            self.append(colors)

    def append(self,item:Color)->None:
        """
        add a single color to the palette
        (best to use add() if you have a name for the color)
        """
        if not isinstance(item,Color):
            item=Color(item)
        self.add('Color %d'%len(self),item)

    def rotateHue(self,degrees:float)->None:
        """
        rotate the hue of the entire palette  a certain number of degrees
        """
        for v in self._colors.values():
            v.rotateHue(degrees,relative=True)

    def __getitem__(self,key:str)->Color:
        """
        implement [] operator
        """
        return self._colors[key]

    def __setitem__(self,key:str,value:Color)->None:
        """
        implement [] operator
        """
        self._colors[key]=value

    def __delitem__(self,key:str)->None:
        """
        implement delete operator
        """
        del self._colors[key]

    def __iter__(self)->typing.Iterator[typing.Tuple[str,Color]]:
        """
        implement iterator
        """
        return self._colors.items().__iter__()

    def __len__(self)->int:
        """
        implement len(self)
        """
        return len(self._colors)

    def __repr__(self)->str:
        """
        string representation of this object
        """
        ret=[]
        for k,v in self._colors.items():
            ret.append('%s: %s'%(k,str(v)))
        return '\n'.join(ret)


def cmdline(args:typing.Sequence[str])->int:
    """
    Run the command line

    :param args: command line arguments (WITHOUT the filename)
    """
    printhelp=False
    if not args:
        printhelp=True
    else:
        for arg in args:
            if arg.startswith('-'):
                kv=[a.strip() for a in arg.split('=',1)]
                if kv[0] in ['-h','--help']:
                    printhelp=True
                else:
                    print('ERR: unknown argument "'+kv[0]+'"')
            else:
                print('ERR: unknown argument "'+kv+'"')
    if printhelp:
        print('Usage:')
        print('  colorPalette.py [options]')
        print('Options:')
        print('   NONE')
        return -1
    return 0


if __name__=='__main__':
    import sys
    sys.exit(cmdline(sys.argv[1:]))
