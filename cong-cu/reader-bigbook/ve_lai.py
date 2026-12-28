# -*- coding: utf-8 -*-
"""Tờ vẽ lại từ canh/lai.txt. 0 đồng.  python3 ve_lai.py [tên tờ…]"""
import sys;import ve_ca as V
S={};M={};k=None
for l in open(V.H+'/canh/lai.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('@ '): k,m=l[2:].split(' mau: ');S[k]={};M[k]=m.split()
    elif l: a,b=l.split(' = ',1);S[k][a]=b
for k in sys.argv[1:] or S: V.dung(k,list(S[k]),M[k],S[k])
