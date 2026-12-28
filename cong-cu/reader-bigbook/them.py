# -*- coding: utf-8 -*-
"""Phần ghép bằng chương trình (chữ, đồng hồ, tờ lịch, đồ đếm). 0 đồng."""
from PIL import Image,ImageDraw,ImageFont
THAY={'t10-05':'t10-04'}
BIA={'u6r1':4,'u6r2':1,'u6bb':1}
SUA={}
def sua(k,im): return SUA[k](im) if k in SUA else im
