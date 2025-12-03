# coding: utf-8

# De här funktionerna ska returnera reguljära uttryck som löser uppgifterna på övningen.

#https://kth.kattis.com/courses/DD1327/grudat25/assignments/otf5na/submissions/17295398

from sys import stdin
import re

def oktal():
    return r'^[0-7]+$'

def ISIN():       # uppgift 2
    return r'^[A-Z]{2}[A-Z0-9]{9}[0-9]$'

def address():     # uppgift 3
    return r'<_*[a-z][\w\.]*\.[A-Z][A-Za-z0-9_]* object at 0x[0-9a-f]{8,16}>'

def complex():     # uppgift 4
    return r'^ *([+-]? *\d+(\.\d+)?)? *[+-]? *\d+(\.\d+)?[jJ] *$'

def sorted():     # uppgift 5
    return r'^a*b*c*d*e*f*g*h*i*j*k*l*m*n*o*p*q*r*s*t*u*v*w*x*y*z*å*ä*ö*$'

def sjorovare():
    return r'^((([BCDFGHJKLMNPQRSTVWXZ])O\3)|[AEIOUYÅÄÖ]|[ .,!?])+$'


def main():
    tasks = [oktal, ISIN, address, complex, sorted, sjorovare]
    print('Skriv in teststrängar:')
    while True:
        line = stdin.readline().rstrip('\r\n')
        if line == '': break
        for task in tasks:
            result = '' if re.search(task(), line) else 'INTE ' 
            print('%s(): "%s" matchar %suttrycket "%s"' % (task.__name__, line, result, task()))
    
if __name__ == '__main__': main()