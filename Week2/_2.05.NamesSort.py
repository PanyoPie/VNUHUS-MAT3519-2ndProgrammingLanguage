# -*- coding: utf-8 -*-
import locale

locale.setlocale(locale.LC_ALL, 'vi_VN')

def inputList():
    names = []
    
    name = input().strip()
    while name:
        names.append(name)
        name = input().strip()
    
    return names
    
def getName(s):
    fullName = s.split()
    lname = " ".join(fullName[:-1])
    fname = fullName[-1]
    return (lname, fname)
    
def sortNamesList(names):
    return sorted(names, key=lambda x: (locale.strxfrm(getName(x)[1]), locale.strxfrm(getName(x)[0])))