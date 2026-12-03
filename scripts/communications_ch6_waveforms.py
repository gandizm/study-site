"""Original vectors for §6.10.1. The JSON stores the message, reference and explicitly chosen codebook."""
from html import escape

def render_line_codes(spec):
    bits = tuple(map(int, spec["bits"]))
    ref = spec["differentialReference"]
    book = spec["amplitudesE"]
    assert len(bits) == 12 and len(book) == len(set(book)) == 8 and ref in (0, 1)
    states = []
    for bit in bits:
        states.append((states[-1] if states else ref) ^ bit)
    words = ["".join(map(str, bits[i:i+3])) for i in range(0,len(bits),3)]
    amps = [book[int(word, 2)] for word in words]
    w,h,x0,dx = 412,742,94,25
    xe=x0+len(bits)*dx
    a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">',
       '<title id="title">110010001110 的六种矩形基带波形</title>',
       '<desc id="desc">第五行：以低为参考，输入1翻转、0保持。前四个消息符号1100对应变、变、不变、不变；电平高、低、低、低，读回1100。第六行用首位定符号、末两位定幅度的自选码表，四个三码位组的电平为+5E、−5E、−3E、+5E。</desc>',
       '<style>text{font-family:"Noto Sans CJK SC","Microsoft YaHei","PingFang SC",sans-serif;fill:#143347}.heading{font-size:17px;font-weight:700}.note{font-size:14px;fill:#365364}.cell{font-size:16px;font-weight:650}.axis{font-size:14px;fill:#284658}.small{font-size:13px;fill:#365364}.wire{stroke:#145b73;stroke-width:2.7;fill:none;stroke-linejoin:round;stroke-linecap:butt}.key{fill:#004e51}.active{font-weight:700;fill:#8d3910}</style>',
       f'<rect width="{w}" height="{h}" fill="#fff"/>']
    def txt(x,y,t,cls="note",align="start"):
        a.append(f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{align}">{escape(str(t))}</text>')
    def line(x,y,xx,yy,stroke,width=1,dash=""):
        a.append(f'<line x1="{x:g}" y1="{y:g}" x2="{xx:g}" y2="{yy:g}" stroke="{stroke}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def rect(x,y,width,height,fill):
        a.append(f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" fill="{fill}"/>')
    def grid(y1,y2,zero=None,threes=False):
        for j in range(4):
            if j%2==0: rect(x0+3*j*dx,y1,3*dx,y2-y1,"#eff5f7")
        for i in range(13):
            if threes and i%3: continue
            x=x0+i*dx
            line(x,y1,x,y2,"#94aeb9" if not i%3 else "#c1cdd3",1,"" if not i%3 else "2 3")
        if zero is not None: line(x0,zero,xe,zero,"#7897a4",1,"3 3")
    def row(y,values,cls="cell",name=None):
        if name:txt(8,y,name,"note")
        for i,v in enumerate(values):txt(x0+(i+.5)*dx,y,v,cls,"middle")
    def path(name,ys,step,reference=None):
        x=x0
        if reference is None:
            d=f'M{x},{ys[0]}'
        else:
            d=f'M{x0-dx},{reference}H{x0}'
            if reference!=ys[0]:d+=f'V{ys[0]}'
        for i,v in enumerate(ys):
            if i and v!=ys[i-1]:d+=f'V{v}'
            x=x0+(i+1)*step;d+=f'H{x:g}'
        a.append(f'<path id="{name}" class="wire" fill="none" stroke="#145b73" stroke-width="2.7" stroke-linejoin="round" d="{d}"/>')
    txt(8,23,"同一条时间轴：12 个消息比特","heading")
    row(48,bits,name="原消息")
    # For NRZ/RZ the only difference at each midpoint is the optional zero half-symbol.
    for top,bipolar,rz,label,ident in [
       (75,False,False,"① 单极性不归零","nrz-uni"),(135,True,False,"② 双极性不归零","nrz-bi"),
       (200,False,True,"③ 单极性归零","rz-uni"),(260,True,True,"④ 双极性归零","rz-bi")]:
        txt(8,top,label,"heading")
        z=top+(28 if not bipolar else 25); unit=14
        grid(top+7,top+(38 if not bipolar else 44),z)
        txt(x0-6,z-unit+4,"+A","axis","end");txt(x0-6,z+4,"0","axis","end")
        if bipolar:txt(x0-6,z+unit+4,"−A","axis","end")
        levels=[1 if b else (-1 if bipolar else 0) for b in bits]
        if rz:levels=[half for v in levels for half in (v,0)]
        path(ident,[z-v*unit for v in levels],dx/(2 if rz else 1))
    line(8,317,403,317,"#b2c9ce")
    txt(8,341,"⑤ 差分码：用跳变表示消息","heading")
    txt(8,363,"从左侧低电平起步：1 翻转，0 保持。")
    row(389,bits,name="原消息")
    row(411,["翻" if bit else "持" for bit in bits],cls="axis",name="操作")
    row(435,["高" if b else "低" for b in states],cls="cell key",name="画在哪层")
    z=486;hi=455
    rect(x0-dx,445,dx,51,"#fcf2de");grid(445,496,z)
    txt(x0-dx-4,hi+4,"+A","axis","end");txt(x0-dx-4,z+4,"0","axis","end")
    path("differential",[hi if b else z for b in states],dx,hi if ref else z)
    txt(x0-dx/2,471,"参考","small","middle")
    line(8,511,403,511,"#b2c9ce")
    txt(8,536,"⑥ 八电平码：一组三位，一段电平","heading")
    txt(8,558,"本图按首位定正负、末两位定幅度。")
    txt(8,584,"码组／电平","axis")
    for j,g in enumerate(words):txt(x0+(3*j+1.5)*dx,584,g,"cell key","middle")
    ampzero=648;dy=8
    grid(588,708,ampzero,True)
    for num in sorted(book,reverse=True):
        y=ampzero-num*dy
        line(x0,y,xe,y,"#b1c4ca",.9,"2 3")
        amp=("+" if num>0 else "−")+(str(abs(num)) if abs(num)>1 else "")+"E"
        txt(x0-6,y+4,f'{book.index(num):03b}  {amp}',"small","end")
    path("eight-level",[ampzero-n*dy for n in amps],3*dx)
    for j in range(5):
        i=j*3
        txt(x0+i*dx,729,i,"axis","middle")
    txt(8,729,"时间 / Tb","axis")
    a.append('</svg>')
    return "\n".join(a)+"\n"
