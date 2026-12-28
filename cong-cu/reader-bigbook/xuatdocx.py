import json,re,sys
from docx import Document
from docx.shared import Cm,Pt
from xuatdoc import chude,S,d
D=Document();s=D.sections[0];s.page_width,s.page_height=Cm(29.7),Cm(21);s.left_margin=s.right_margin=Cm(1.5)
D.styles['Normal'].font.size=Pt(11)
def bang(head,rows,w):
    t=D.add_table(1,len(head));t.style='Table Grid';t.autofit=False
    for c,k in zip(t.columns,w): c.width=Cm(k)
    def dien(cells,r,b=False):
        for c,x,k in zip(cells,r,w):
            c.width=Cm(k);xs=x if isinstance(x,(list,tuple)) else [x]
            for i,y in enumerate(xs):
                p=c.paragraphs[0] if i==0 else c.add_paragraph();p.add_run(str(y)).bold=b or None
    dien(t.rows[0].cells,head,True)
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    h=OxmlElement('w:tblHeader');h.set(qn('w:val'),'true');t.rows[0]._tr.get_or_add_trPr().append(h)
    for r in rows: dien(t.add_row().cells,r)
    D.add_paragraph()
def dong(dam,t):
    p=D.add_paragraph();p.add_run(dam+' ').bold=True;p.add_run(t)
D.add_heading('Canopy · Lời reader và big book các unit',1)
D.add_heading('Tóm tắt',2)
R=[b for b in d if 'Big' not in b['loai']];B=[b for b in d if 'Big' in b['loai']]
D.add_paragraph('Tài liệu có đủ lời 30 reader và 12 big book của Canopy. Unit 6 đã duyệt và đã vẽ. 39 quyển còn lại chưa vẽ tranh, chưa thu giọng.')
dong('Chỗ cần chị duyệt:','')
for x in ['Mười quyển vừa viết lại hoặc sửa nhiều vì chị thấy cảnh con vật làm việc của người là kỳ: Unit 3 tuần 1, Unit 5 tuần 1, Unit 7 tuần 1 và big book, Unit 8 tuần 2 và big book, Unit 9 tuần 1, Unit 11 big book, Unit 12 big book, tuần 28.',
 'Bốn quyển chỉ sửa vài trang: Unit 4 tuần 1, Unit 7 tuần 2, Unit 11 tuần 1, tuần 10.',
 'Còn ba quyển con vật biết nói, theo kiểu truyện dân gian, em giữ: Who Is in the Middle? và Whose Egg Is This? (Unit 9), The Moon in the River (Unit 10).',
 'Ngày sinh mới, dùng trong big book Unit 2: Leo 1/3, Xiaomei 2/1, thầy Nam 5/10.']: D.add_paragraph(x,style='List Number')
D.add_paragraph()
U6=json.load(open('u6_py.json'));U6['bb']=json.load(open('u6_bb_mu.json'))
chude={k:v for k,v in chude.items()}
ten=lambda b:[b['en'],b['zh']]
rows=[]
for k in chude:
    if k=='on': continue
    if k=='U7': rows.append(['Unit 6 · Nghề nghiệp (đã duyệt)']+[ten(U6[x]) for x in('r1','r2','bb')])
    L=S[k];rows.append([chude[k]]+[next(ten(b) for b in L if q in b['loai']) for q in('Reader tuần 1','Reader tuần 2','Big book')])
bang(['Unit','Reader tuần 1','Reader tuần 2','Big book'],rows,[6,6.8,6.8,6.8])
bang(['Tuần ôn, lễ hội','Reader'],[[{'T01':'Tuần 1 · ôn Seedling','T10':'Tuần 10 · ôn Unit 1–4','T19':'Tuần 19 · ôn Unit 5–8','T28':'Tuần 28 · ôn toàn khoá','T29':'Tuần 29 · Trung thu','T30':'Tuần 30 · Tết'}[b['k']],ten(b)] for b in S['on']],[8,18])
for k in chude:
    if k=='U7':
        D.add_heading('Unit 6 · Nghề nghiệp (đã duyệt, đã vẽ)',2)
        for x,l in(('r1','Reader tuần 1'),('r2','Reader tuần 2'),('bb','Big book')):
            D.add_heading('%s: %s · %s'%(l,U6[x]['en'],U6[x]['zh']),3);bang(['Trang','Tiếng Anh','Tiếng Trung'],[[i,p[0],[p[1],y]] for i,(p,y) in enumerate(zip(U6[x]['p'],U6[x]['py']),1)],[1.5,12,13])
    D.add_heading(chude[k],2)
    for b in S[k]:
        big='Big' in b['loai']
        D.add_heading('%s: %s · %s'%(b['loai'],b['en'],b['zh']),3);D.add_paragraph(b['g'][0])
        bang(['Trang','Tiếng Anh','Tiếng Trung','Tranh']+(['Cô làm gì'] if big else []) if big else ['Trang','Tiếng Anh','Tiếng Trung','Tranh và chỗ cười'],
             [[i,p[0],[p[1],y]]+p[2:] for i,(p,y) in enumerate(zip(b['p'],b['py']),1)],[1.5,6.8,7.2,5.6,5.4] if big else [1.5,8,9,8])
        dong('Hoạt động:' if big else 'Sau khi đọc:',b['g'][1])
D.add_heading('Bảng kiểm',2)
nR=[b['nE'] for b in R];nB=[b['nE'] for b in B]
bang(['Mục','28 reader','11 big book'],[
 ['Số trang','12 trang mỗi quyển','%d đến %d trang'%(min(len(b['p']) for b in B),max(len(b['p']) for b in B))],
 ['Số từ tiếng Anh mỗi quyển','%d đến %d'%(min(nR),max(nR)),'%d đến %d'%(min(nB),max(nB))],
 ['Từ thật sự mới trong một quyển','nhiều nhất hai từ, không kể tiếng kêu và tiếng động','nhiều nhất một từ, không kể tiếng động'],
 ['Trùng cốt truyện với truyện web, reader, big book cũ','không thấy','không thấy']],[9,9,8])
for x in ['Tiếng Trung: đã tra từ điển, soát pinyin và lượng từ. Chưa có giáo viên tiếng Trung bản ngữ đọc lại. Vài chữ hơi cao hơn mức YCT 2, có tranh đỡ: 捞 (vớt), 湿 (ướt), 吹 (thổi).',
 'Chỗ trống từ Starters đã lấp: số 11 đến 20 bằng chữ (tuần 10, Unit 12, tuần 28, tuần 30), glasses, socks, scarf, hat. Chưa có dress, jeans, jacket vì chưa có chỗ hợp truyện.',
 'Câu trùng với truyện web: chỉ là câu mẫu của unit hoặc câu mở đầu như "It\'s seven o\'clock".',
 'Luật tranh theo góp ý của chị: người đúng nơi, đúng việc; câu hỏi có he hoặc she thì tranh phải cho thấy người, ít nhất từ phía sau.',
 'Tránh chữ mũ xanh lá trong tiếng Trung (绿帽子), vì đó là tiếng lóng chỉ người bị vợ phản bội. Mũ nha sĩ ở Unit 6 đã đổi sang hồng, mũ của Leo ở Unit 8 là màu đỏ.',
 'Phần tranh chỉ là gợi ý. Khi vẽ sẽ xếp đồ vật cần đếm theo hàng năm và kiểm số lượng bằng mắt.']: D.add_paragraph(x,style='List Bullet')
D.save('doc/loi.docx');print(min(nR),max(nR),min(nB),max(nB))
for b in d: print(b['k'],[w for w in b['moi']+b['som']],end='; ')
