#!/usr/bin/env
# -*- coding: utf-8 -*-
"""
Smartly represent a single color
"""
import typing
import struct


# --------------------- typing shenanigans
class HasColor(typing.Protocol):
    """
    Duck typing for any object that has a .color member
    """
    color:typing.Union['ColorCompatible',typing.Callable[[],'ColorCompatible']]
    #def getUrl(self) -> typing.Union["URL",str]:
    #   ...  # Empty method body (explicit '...')

class HasGetColor(typing.Protocol):
    """
    Duck typing for any object that has a .color member
    """
    def getColor(self) -> typing.Union['ColorCompatible',typing.Callable[[],'ColorCompatible']]:
       ...  # Empty method body (explicit '...')

ColorCompatibleStrict=typing.Union[
        'Color',
        HasColor,
        HasGetColor,
        int,float, # same as iterable with 1 element
        typing.Iterable[int],typing.Iterable[float]]
ColorCompatible=typing.Union[ColorCompatibleStrict,str,bytes]

def isColorCompatible(obj:typing.Any,strict=False)->bool:
    """
    Determine if a variable is html compatible

    :param obj: anything
    :type obj: typing.Any
    :param strict: whether to disallow generic things like str, defaults to False
    :type strict: bool, optional
    :return: wheter obj is compatible with creating an Html() object
    :rtype: bool
    """
    if not strict:
        if isinstance(obj,(str,bytes)) or isinstance(obj,(tuple,list)):
            return True
    return isinstance(obj,Color) or hasattr(obj,'color') or hasattr(obj,'getColor')

def asColor(color:ColorCompatible):
    """
    Always returns a Color object.

    If color already is one, then return it rather than creating another.
    """
    if isinstance(color,Color):
        return color
    return Color(color)


# ------------------------- teh code


HTML_COLOR_NAMES:typing.Dict[str,typing.Tuple[str,typing.Tuple[int,int,int]]]={
    'aliceblue':('AliceBlue',(0xF0,0xF8,0xFF)),
    'antiquewhite':('AntiqueWhite',(0xFA,0xEB,0xD7)),
    'aqua':('Aqua',(0x00,0xFF,0xFF)),
    'aquamarine':('Aquamarine',(0x7F,0xFF,0xD4)),
    'azure':('Azure',(0xF0,0xFF,0xFF)),
    'beige':('Beige',(0xF5,0xF5,0xDC)),
    'bisque':('Bisque',(0xFF,0xE4,0xC4)),
    'black':('Black',(0x00,0x00,0x00)),
    'blanchedalmond':('BlanchedAlmond',(0xFF,0xEB,0xCD)),
    'blue':('Blue',(0x00,0x00,0xFF)),
    'blueviolet':('BlueViolet',(0x8A,0x2B,0xE2)),
    'brown':('Brown',(0xA5,0x2A,0x2A)),
    'burlywood':('BurlyWood',(0xDE,0xB8,0x87)),
    'cadetblue':('CadetBlue',(0x5F,0x9E,0xA0)),
    'chartreuse':('Chartreuse',(0x7F,0xFF,0x00)),
    'chocolate':('Chocolate',(0xD2,0x69,0x1E)),
    'coral':('Coral',(0xFF,0x7F,0x50)),
    'cornflowerblue':('CornflowerBlue',(0x64,0x95,0xED)),
    'cornsilk':('Cornsilk',(0xFF,0xF8,0xDC)),
    'crimson':('Crimson',(0xDC,0x14,0x3C)),
    'cyan':('Cyan',(0x00,0xFF,0xFF)),
    'darkblue':('DarkBlue',(0x00,0x00,0x8B)),
    'darkcyan':('DarkCyan',(0x00,0x8B,0x8B)),
    'darkgoldenrod':('DarkGoldenRod',(0xB8,0x86,0x0B)),
    'darkgray':('DarkGray',(0xA9,0xA9,0xA9)),
    'darkgrey':('DarkGrey',(0xA9,0xA9,0xA9)),
    'darkgreen':('DarkGreen',(0x00,0x64,0x00)),
    'darkkhaki':('DarkKhaki',(0xBD,0xB7,0x6B)),
    'darkmagenta':('DarkMagenta',(0x8B,0x00,0x8B)),
    'darkolivegreen':('DarkOliveGreen',(0x55,0x6B,0x2F)),
    'darkorange':('DarkOrange',(0xFF,0x8C,0x00)),
    'darkorchid':('DarkOrchid',(0x99,0x32,0xCC)),
    'darkred':('DarkRed',(0x8B,0x00,0x00)),
    'darksalmon':('DarkSalmon',(0xE9,0x96,0x7A)),
    'darkseagreen':('DarkSeaGreen',(0x8F,0xBC,0x8F)),
    'darkslateblue':('DarkSlateBlue',(0x48,0x3D,0x8B)),
    'darkslategray':('DarkSlateGray',(0x2F,0x4F,0x4F)),
    'darkslategrey':('DarkSlateGrey',(0x2F,0x4F,0x4F)),
    'darkturquoise':('DarkTurquoise',(0x00,0xCE,0xD1)),
    'darkviolet':('DarkViolet',(0x94,0x00,0xD3)),
    'deeppink':('DeepPink',(0xFF,0x14,0x93)),
    'deepskyblue':('DeepSkyBlue',(0x00,0xBF,0xFF)),
    'dimgray':('DimGray',(0x69,0x69,0x69)),
    'dimgrey':('DimGrey',(0x69,0x69,0x69)),
    'dodgerblue':('DodgerBlue',(0x1E,0x90,0xFF)),
    'firebrick':('FireBrick',(0xB2,0x22,0x22)),
    'floralwhite':('FloralWhite',(0xFF,0xFA,0xF0)),
    'forestgreen':('ForestGreen',(0x22,0x8B,0x22)),
    'fuchsia':('Fuchsia',(0xFF,0x00,0xFF)),
    'gainsboro':('Gainsboro',(0xDC,0xDC,0xDC)),
    'ghostwhite':('GhostWhite',(0xF8,0xF8,0xFF)),
    'gold':('Gold',(0xFF,0xD7,0x00)),
    'goldenrod':('GoldenRod',(0xDA,0xA5,0x20)),
    'gray':('Gray',(0x80,0x80,0x80)),
    'grey':('Grey',(0x80,0x80,0x80)),
    'green':('Green',(0x00,0x80,0x00)),
    'greenyellow':('GreenYellow',(0xAD,0xFF,0x2F)),
    'honeydew':('HoneyDew',(0xF0,0xFF,0xF0)),
    'hotpink':('HotPink',(0xFF,0x69,0xB4)),
    'indianred':('IndianRed',(0xCD,0x5C,0x5C)),
    'indigo':('Indigo',(0x4B,0x00,0x82)),
    'ivory':('Ivory',(0xFF,0xFF,0xF0)),
    'khaki':('Khaki',(0xF0,0xE6,0x8C)),
    'lavender':('Lavender',(0xE6,0xE6,0xFA)),
    'lavenderblush':('LavenderBlush',(0xFF,0xF0,0xF5)),
    'lawngreen':('LawnGreen',(0x7C,0xFC,0x00)),
    'lemonchiffon':('LemonChiffon',(0xFF,0xFA,0xCD)),
    'lightblue':('LightBlue',(0xAD,0xD8,0xE6)),
    'lightcoral':('LightCoral',(0xF0,0x80,0x80)),
    'lightcyan':('LightCyan',(0xE0,0xFF,0xFF)),
    'lightgoldenrodyellow':('LightGoldenRodYellow',(0xFA,0xFA,0xD2)),
    'lightgray':('LightGray',(0xD3,0xD3,0xD3)),
    'lightgrey':('LightGrey',(0xD3,0xD3,0xD3)),
    'lightgreen':('LightGreen',(0x90,0xEE,0x90)),
    'lightpink':('LightPink',(0xFF,0xB6,0xC1)),
    'lightsalmon':('LightSalmon',(0xFF,0xA0,0x7A)),
    'lightseagreen':('LightSeaGreen',(0x20,0xB2,0xAA)),
    'lightskyblue':('LightSkyBlue',(0x87,0xCE,0xFA)),
    'lightslategray':('LightSlateGray',(0x77,0x88,0x99)),
    'lightslategrey':('LightSlateGrey',(0x77,0x88,0x99)),
    'lightsteelblue':('LightSteelBlue',(0xB0,0xC4,0xDE)),
    'lightyellow':('LightYellow',(0xFF,0xFF,0xE0)),
    'lime':('Lime',(0x00,0xFF,0x00)),
    'limegreen':('LimeGreen',(0x32,0xCD,0x32)),
    'linen':('Linen',(0xFA,0xF0,0xE6)),
    'magenta':('Magenta',(0xFF,0x00,0xFF)),
    'maroon':('Maroon',(0x80,0x00,0x00)),
    'mediumaquamarine':('MediumAquaMarine',(0x66,0xCD,0xAA)),
    'mediumblue':('MediumBlue',(0x00,0x00,0xCD)),
    'mediumorchid':('MediumOrchid',(0xBA,0x55,0xD3)),
    'mediumpurple':('MediumPurple',(0x93,0x70,0xDB)),
    'mediumseagreen':('MediumSeaGreen',(0x3C,0xB3,0x71)),
    'mediumslateblue':('MediumSlateBlue',(0x7B,0x68,0xEE)),
    'mediumspringgreen':('MediumSpringGreen',(0x00,0xFA,0x9A)),
    'mediumturquoise':('MediumTurquoise',(0x48,0xD1,0xCC)),
    'mediumvioletred':('MediumVioletRed',(0xC7,0x15,0x85)),
    'midnightblue':('MidnightBlue',(0x19,0x19,0x70)),
    'mintcream':('MintCream',(0xF5,0xFF,0xFA)),
    'mistyrose':('MistyRose',(0xFF,0xE4,0xE1)),
    'moccasin':('Moccasin',(0xFF,0xE4,0xB5)),
    'navajowhite':('NavajoWhite',(0xFF,0xDE,0xAD)),
    'navy':('Navy',(0x00,0x00,0x80)),
    'oldlace':('OldLace',(0xFD,0xF5,0xE6)),
    'olive':('Olive',(0x80,0x80,0x00)),
    'olivedrab':('OliveDrab',(0x6B,0x8E,0x23)),
    'orange':('Orange',(0xFF,0xA5,0x00)),
    'orangered':('OrangeRed',(0xFF,0x45,0x00)),
    'orchid':('Orchid',(0xDA,0x70,0xD6)),
    'palegoldenrod':('PaleGoldenRod',(0xEE,0xE8,0xAA)),
    'palegreen':('PaleGreen',(0x98,0xFB,0x98)),
    'paleturquoise':('PaleTurquoise',(0xAF,0xEE,0xEE)),
    'palevioletred':('PaleVioletRed',(0xDB,0x70,0x93)),
    'papayawhip':('PapayaWhip',(0xFF,0xEF,0xD5)),
    'peachpuff':('PeachPuff',(0xFF,0xDA,0xB9)),
    'peru':('Peru',(0xCD,0x85,0x3F)),
    'pink':('Pink',(0xFF,0xC0,0xCB)),
    'plum':('Plum',(0xDD,0xA0,0xDD)),
    'powderblue':('PowderBlue',(0xB0,0xE0,0xE6)),
    'purple':('Purple',(0x80,0x00,0x80)),
    'rebeccapurple':('RebeccaPurple',(0x66,0x33,0x99)),
    'red':('Red',(0xFF,0x00,0x00)),
    'rosybrown':('RosyBrown',(0xBC,0x8F,0x8F)),
    'royalblue':('RoyalBlue',(0x41,0x69,0xE1)),
    'saddlebrown':('SaddleBrown',(0x8B,0x45,0x13)),
    'salmon':('Salmon',(0xFA,0x80,0x72)),
    'sandybrown':('SandyBrown',(0xF4,0xA4,0x60)),
    'seagreen':('SeaGreen',(0x2E,0x8B,0x57)),
    'seashell':('SeaShell',(0xFF,0xF5,0xEE)),
    'sienna':('Sienna',(0xA0,0x52,0x2D)),
    'silver':('Silver',(0xC0,0xC0,0xC0)),
    'skyblue':('SkyBlue',(0x87,0xCE,0xEB)),
    'slateblue':('SlateBlue',(0x6A,0x5A,0xCD)),
    'slategray':('SlateGray',(0x70,0x80,0x90)),
    'slategrey':('SlateGrey',(0x70,0x80,0x90)),
    'snow':('Snow',(0xFF,0xFA,0xFA)),
    'springgreen':('SpringGreen',(0x00,0xFF,0x7F)),
    'steelblue':('SteelBlue',(0x46,0x82,0xB4)),
    'tan':('Tan',(0xD2,0xB4,0x8C)),
    'teal':('Teal',(0x00,0x80,0x80)),
    'thistle':('Thistle',(0xD8,0xBF,0xD8)),
    'tomato':('Tomato',(0xFF,0x63,0x47)),
    'turquoise':('Turquoise',(0x40,0xE0,0xD0)),
    'violet':('Violet',(0xEE,0x82,0xEE)),
    'wheat':('Wheat',(0xF5,0xDE,0xB3)),
    'white':('White',(0xFF,0xFF,0xFF)),
    'whitesmoke':('WhiteSmoke',(0xF5,0xF5,0xF5)),
    'yellow':('Yellow',(0xFF,0xFF,0x00)),
    'yellowgreen':('YellowGreen',(0x9A,0xCD,0x32)),
    }


class Color:
    """
    Smartly represent a single color

    Can always be accessed as rgba[] 1-255 eg
        Color("#030A07")[2]==10 # aka, green=0x0A
    """

    def __init__(self,colorspec:ColorCompatible):
        """
        :param colorspec: can be any reasonable concept of a
            color, including rgb or rgba tuple, css name, etc.
            If colorspec values are a float, will assume it's a percent,
            but if it's an in int, will assume it's rgb out of 255
        """
        self._rgba:typing.List[int]=[0,0,0,255]
        self.assign(colorspec)

    def __len__(self)->int:
        """
        implement len(array)
        """
        return 4

    def __getitem__(self,idx:int)->int:
        """
        implement array get
        """
        return self._rgba[idx]

    def __setitem__(self,idx:int,val:int)->None:
        """
        implement array set
        """
        self._rgba[idx]=val

    def __iter__(self)->typing.Iterator[int]:
        """
        implement array looping
        """
        return self._rgba.__iter__()

    def __int__(self)->int:
        """
        similar to self.bytes, but combines the values into a single rgba int
        """
        ret=0
        for i,b in enumerate(self.bytes):
            ret+=(b<<i)
        return ret

    def clip(self)->None:
        """
        clip the color values to 0-255
        """
        for i,v in enumerate(self._rgba):
            if v>255:
                self._rgba[i]=255
            elif v<0:
                self._rgba[i]=0

    def rotateHue(self,degrees:float,relative:bool=True)->None:
        """
        rotate the hue a certain number of degrees
        """
        if relative:
            self.hue=int(((360.0/degrees)*255+self.hue)%255)
        else:
            self.hue=int((360.0/degrees)*255)

    @property
    def hue(self)->int:
        """
        the hue of this color
        """
        raise NotImplementedError()
    @hue.setter
    def hue(self,hue:int)->None:
        raise NotImplementedError()

    @property
    def saturation(self)->int:
        """
        the saturation of this color
        """
        raise NotImplementedError()
    @saturation.setter
    def saturation(self,saturation:int)->None:
        raise NotImplementedError()

    @property
    def value(self)->int:
        """
        the HSV value of this color
        """
        raise NotImplementedError()
    @value.setter
    def value(self,value:int)->None:
        raise NotImplementedError()

    @property
    def hasAlpha(self)->bool:
        """
        does this have an alpha channel
        """
        return self._rgba[3]!=255
    @hasAlpha.setter
    def hasAlpha(self,hasAlpha:bool)->None:
        if not hasAlpha:
            self._rgba[3]=255

    @property
    def opacity(self)->float:
        """
        Opacity percent
        """
        return 255.0/self._rgba[3]
    @opacity.setter
    def opacity(self,opacity:float)->None:
        self._rgba[3]=int(opacity*255)

    @property
    def name(self)->typing.Union[str,None]:
        """
        the html color name or None
        """
        for n,v in list(HTML_COLOR_NAMES.values()):
            if v[1]==self._rgba:
                return n
        return None
    @name.setter
    def name(self,name:str)->None:
        self.html=name

    @property
    def bytes(self)->typing.Sequence[int]:
        """
        this color as a 4-tuple of bytes
        """
        return (self._rgba[0],self._rgba[1],self._rgba[2],self._rgba[3])
    @bytes.setter
    def bytes(self,data:typing.Sequence[int])->None:
        if data is None:
            data=[]
        n=len(data)
        if n==0:
            self._rgba=[0,0,0,255]
        elif n==1: # assume black&white
            self._rgba=[data[0],data[0],data[0],255]
        elif n==2: # assume black&white with alpha
            self._rgba=[data[0],data[0],data[0],data[1]]
        elif n==3: # rgb
            self._rgba=[data[0],data[1],data[2],255]
        elif n==4: # rgba
            self._rgba=[data[0],data[1],data[2],data[3]]
        else:
            raise Exception('Unable to assign color from array of %d'%n)

    @property
    def floats(self)->typing.Tuple[float,float,float,float]:
        """
        this color as a 4-tuple of floats
        """
        return (
            255.0/self._rgba[0],
            255.0/self._rgba[1],
            255.0/self._rgba[2],
            255.0/self._rgba[3])
    @floats.setter
    def floats(self,floats:typing.Iterable[float])->None:
        if floats is None:
            self.bytes=[]
        else:
            self.bytes=[int(255.0/f) for f in floats]

    def copy(self)->'Color':
        """
        create a copy of this color
        """
        return Color(self)

    def tones(self,numTones:int=3,recenter:bool=True)->typing.List['Color']:
        """
        create tones of this color

        :param numTones: should be an odd number
        :param recenter: re-center the root color before starting for
            instance, if a light color is passed in, it would have a lot
            if tones crushed together into the lights and very spread out
            in the darks.  If you recenter, it brings the value back to
            a center tone first, such that all generated tones are evenly
            spaced
        """
        #if numTones<3:
        #\tnumTones=3
        #elif numTones&&0x01!=0x01: # odd
        #\tnumTones+=1
        center=self
        # perform recentering if requested
        if recenter:
            center=self.copy()
            while True:
                offs=int((128-center[0]+center[1]+center[2])/3)
                if offs==0:
                    break
                center[0]+=offs
                center[1]+=offs
                center[2]+=offs
                center.clip()
        # generate the tones
        results=[]
        stepPercent=2.0/(numTones+1)
        percent=stepPercent
        while percent<2.0-stepPercent:
            fCol=list(center.floats)
            for i in range(3):
                fCol[i]=fCol[i]*percent
            results.append(Color(fCol))
            percent+=stepPercent
        return results

    def assign(self,colorspec:ColorCompatible,
        asFloat:typing.Union[bool,None]=None)->None:
        """
        :param colorspec: can be any reasonable concept of a
            color, including rgb or rgba tuple, html color string, etc.
            can also accept any object that that has a "color" member
        :param asFloat: force list values to float/ints
            default is to autodetect
            If colorspec values are a float, will assume it's a percent,
            but if it's an in int, will assume it's rgb out of 255
        """
        self.bytes=[]
        self.floats=[]
        if colorspec is None:
            return
        if not hasattr(colorspec,'__iter__'):
            colorspec=[colorspec]
        else:
            colorspec=list(colorspec) # new list so we don't smash other values
        if len(colorspec)==1:
            colorspec=colorspec[0]
            if isinstance(colorspec,Color):
                colorspec=colorspec.bytes
            elif isinstance(colorspec,str):
                self.fromHtml(colorspec,asFloat)
                return
            elif isinstance(colorspec,(int,float)):
                colorspec=[colorspec]
            elif hasattr(colorspec,"color"):
                if hasattr(colorspec.color,"__call__"):
                    # if it's a function, call it
                    self.assign(colorspec.color())
                else:
                    # if it's a value, use it
                    self.assign(colorspec.color)
                return
            elif not isinstance(colorspec,(list,tuple)):
                msg='Unable to assign %s to color'%colorspec.__class__.__name__
                raise Exception(msg)
        # now colorspec is always a list
        if asFloat is None:
            if colorspec is None or not colorspec:
                asFloat=False
            else:
                asFloat=isinstance(colorspec[0],float)
        if asFloat:
            self.floats=colorspec
        else:
            self.bytes=colorspec

    @property
    def html(self)->str:
        """
        This color in html format
        """
        return self.toHtml()
    @html.setter
    def html(self,html:str)->None:
        self.fromHtml(html)

    def toHtml(self,
        preferHex:bool=True,
        alwaysHex:bool=False,
        useNamed:bool=False
        )->str:
        """
        Gets this value converted to html

        :param preferHex: return hex over rgb() but NOT over rgba()
        :param alwaysHex: always returns a hex string over rgb() or even rgba()
        :param useNamed: before anything else, check to see if there is
            a named color that matches
        """
        if useNamed:
            name=self.name
            if name is not None:
                return name
        if alwaysHex or (preferHex and not self.hasAlpha):
            # return a hex
            return '#'+(''.join(['%x02'%c for c in self._rgba]))
        # return a function
        if self.hasAlpha:
            return 'rgba(%d,%d,%d,%d)'%(
                self._rgba[0],self._rgba[1],self._rgba[2],self._rgba[3])
        return 'rgb(%d,%d,%d)'%(self._rgba[0],self._rgba[1],self._rgba[2])

    def fromHtml(self,
        s:typing.Union[str,typing.Iterable[int],typing.Iterable[float]],
        asFloat:bool=True,
        defaultColor:typing.Union[None,'Color']=None
        )->typing.Sequence[int]:
        """
        convert an html color spec to a colors

        always returns an rgba[], regardless of input color being:
            #FFFFFF
            #FFFFFFFF
            rgb(128,12,23)
            rgba(234,33,23,0)
            yellow

        :param s: an html color string
        :param asFloat: always return a 0.0 to 1.0 floats
            verses a 0 to 255 bytes

        :returns: an rgba[]
        """
        if defaultColor is None:
            defaultColor=[255,255,255,0]
        if s is None:
            ret=defaultColor
        if isinstance(s,(list,tuple)):
            ret=list(s)
        elif isinstance(s,str):
            s=s.strip().lower()
            if not s:
                if not isinstance(defaultColor,str):
                    return defaultColor
                s=defaultColor
            if s in HTML_COLOR_NAMES:
                ret=HTML_COLOR_NAMES[s][1]
            else:
                if s.find('(')>=0:
                    ret=[int(c.strip())
                        for c in s.split('(',1)[-1].rsplit(')',1)[0].split(',')
                        ]
                else:
                    byteFormat='B'*int(len(s)/2)
                    ret=list(struct.unpack(
                        byteFormat,bytes.fromhex(s.split('#',1)[-1])))
                self.bytes=ret
        else:
            raise Exception('ERR: Unknown color type %s = %s'%(type(s),s))
        return ret

    def __repr__(self)->str:
        """
        string representation of this color
        """
        v=self.bytes
        return '[%d,%d,%d,%d]'%(v[0],v[1],v[2],v[3])


def cmdline(args:typing.Iterable[str])->int:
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
                av=[a.strip() for a in arg.split('=',1)]
                if av[0] in ['-h','--help']:
                    printhelp=True
                else:
                    print('ERR: unknown argument "'+av[0]+'"')
            else:
                print('ERR: unknown argument "'+arg+'"')
    if printhelp:
        print('Usage:')
        print('  color.py [colorstr] [options]')
        print('Options:')
        print('   --asFloat ..... get the color as floats')
        print('   --asBytes ..... get the color as bytes')
        print('   --asHtml ...... get the color as html')
        return -1
    return 0


if __name__=='__main__':
    import sys
    sys.exit(cmdline(sys.argv[1:]))
