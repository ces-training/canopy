# -*- coding: utf-8 -*-
"""Mô tả cố định của từng người, con vật (chèn nguyên văn vào mọi ô) + tệp mẫu trong tai-nguyen/nhan-vat."""
P="the light-skinned girl of about eight with a high dark brown ponytail tied with a red band"
L="the light-skinned boy with curly light-brown hair"
A="the brown-skinned girl with long loose wavy brown hair and a red flower clip"
D="the light-skinned man with short black hair and square glasses"
B="the older boy with short messy black hair"
G="the old light-skinned man with short grey hair and no beard"
N="the young man with short black hair and no glasses"
M="the light-skinned woman with long straight black hair"
NG={
'BONG':P+", a short-sleeved red t-shirt with one big yellow star, blue jeans and red sneakers",'BONGPJ':P+", in pink pyjamas",'BONGM':P+", a short-sleeved red t-shirt with one big yellow star, blue jeans and a headband with two round grey mouse ears",
'LEO':L+", an olive-green jacket, dark grey trousers and grey sneakers",'LEOM':L+", an olive-green jacket, dark grey trousers and a headband with two round grey mouse ears",
'ANNA':A+", a long red coat with a white lace collar and dark blue jeans",'ANNAM':A+", a long red coat with a white lace collar and a headband with two round grey mouse ears",
'XM':"the light-skinned girl with a black fringe, two round black hair buns with red flowers, a red Chinese-style dress and dark leggings",
'MUM':M+" in a coral-coloured dress",'MUMN':"the light-skinned woman with black hair in a low bun, in a white nurse dress and a small white nurse cap",
'DAD':D+", a dark green shirt and navy trousers",'DADPJ':D+", in blue striped pyjamas",'DADD':D+", a dark green shirt and a navy driver's cap",
'BRO':B+", a blue t-shirt and dark blue shorts",
'GPA':G+", in a beige polo shirt and brown trousers",'GPAF':G+", in a beige polo shirt, brown trousers and a cone-shaped straw hat",'GPAS':G+", in a silver glittering jacket and brown trousers",
'GMA':"the old woman with a grey hair bun, a purple cardigan and black trousers",
'NAM':N+", a light blue shirt and navy trousers",'NAMC':N+", a light blue shirt, navy trousers, a headband with two orange cat ears and an orange cat tail on his belt",
'CHEF':"the light-skinned man with short blond hair and a short blond beard in a white chef's jacket and a tall white chef's hat",'LDAD':"the light-skinned man with short blond hair and a short blond beard, a blue shirt and grey trousers",
'PUPPY':"the small light-brown puppy with dark brown floppy ears, one brown patch around one eye and a red collar with a gold tag",
'KITTEN':"the small orange striped kitten with a white tummy and a white tail tip",
'WCAT':"one small fluffy completely white cat with blue eyes",
'BAKER':"the woman with short brown hair, a pink dress and a white apron",'KEEPER':"the man with short brown hair, a green cap, a green shirt and beige shorts",'WAITER':"the young waiter with short black hair, a white shirt and a black waistcoat",
'LORRY':"the big friendly man with a black moustache, an orange cap and an orange shirt",'XBA':"the old woman with short curly white hair, small round glasses and a dark red padded Chinese jacket",
'MONKEY':"the small brown monkey with a light beige face and a long thin tail",'BABYM':"the very small light-brown baby monkey with a light beige face and a long tail",'BIGM':"the big dark-brown father monkey with a light beige face and a long tail",
'PIG':"the fat pink pig",'COW':"the big black and white cow",'HORSE':"the old grey horse with a white mane",'DUCK':"the white duck with an orange beak",
'CROC':"the small green baby crocodile with big yellow eyes and a light green tummy",'ROBOT':"the small silver and blue toy robot with a square head, round yellow eyes and one antenna with a red ball"}
# mã gốc → (tệp mẫu, tên gọi trong tờ mẫu)
TEP={'BONG':('kids_bong','the ponytail girl'),'LEO':('kids_leo','the curly-haired boy'),'ANNA':('kids_anna','the girl with the flower clip'),'XM':('kids_xiaomei','the girl with two hair buns'),
'MUM':('fam_bong_me','the woman with long black hair'),'DAD':('fam_bong_bo','the man with square glasses'),'BRO':('fam_bong_anh_trai','the older boy'),'GPA':('fam_bong_ong','the old man'),'GMA':('fam_bong_ba','the old woman with a grey bun'),
'NAM':('../cp/nhan-vat/thay_nam','the young teacher'),'CHEF':('fam_leo_bo','the blond man with a beard, only his head'),'PUPPY':('pets_cun_dung','the puppy'),'KITTEN':('pets_meo_dung','the orange kitten')}
GOC={'BONGPJ':'BONG','BONGM':'BONG','LEOM':'LEO','ANNAM':'ANNA','MUMN':'MUM','DADPJ':'DAD','DADD':'DAD','GPAF':'GPA','GPAS':'GPA','NAMC':'NAM','LDAD':'CHEF'}
