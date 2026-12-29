import csv,collections,re,html
rows=list(csv.DictReader(open('owner-complaint-index.csv')))
by=collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    if re.search(r'reliab|durab|build',r['problem'],re.I) and int(r['owner_reports'])>=30: by[r['category']][r['problem']].append(r)
out=[]
for c,ps in by.items():
    if c in('VPNs','Web Hosting','Cloud Storage','Email Services','Email Marketing','Password Managers'): continue
    p=max(ps,key=lambda k:float(ps[k][0]['category_share'])); L=ps[p]
    if len(L)<4: continue
    out.append((c,float(L[0]['category_share']),sorted((float(x['complaint_share']),x['product'],int(x['owner_reports'])) for x in L)))
out.sort(key=lambda x:-(x[2][-1][0]-x[2][0][0]))
for o in out: print(o[0],round(o[1],2),len(o[2]),o[2][0],o[2][-1])
n=sum(len(o[2]) for o in out); rep=sum(d[2] for o in out for d in o[2]); print(len(out),n,rep)
def short(t):
    t=re.sub(r'\b(Espresso Machine|Coffee Maker|Coffee Grinder|Single Serve|Air Fryer|Robot Vacuum|Running Shoe|Running Watch|Rice Cooker|Ice Cream Maker|Blender|Air Purifier|Office Chair|Chair|Food Processor|Stand Mixer|Toaster Oven|Standing Desk|Milk Frother|Water Flosser|Stick Vacuum|Conical Burr|Cordless|Smart|Machine|with .*|Personal|Ergonomic|Espresso|Electric|Grinder|Coffee)\b','',t); t=re.sub(r'\s+',' ',t).strip(' ,-'); return t if len(t)<=30 else t[:29].rsplit(' ',1)[0]
W=1660; L0=300; R0=960; top=312; rh=58; mx=0.65
x=lambda v:L0+(R0-L0)*v/mx
H=top+rh*len(out)+130
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Public Sans, Inter, system-ui, sans-serif"><rect width="100%" height="100%" fill="#fcfcfb"/>']
t=lambda X,Y,txt,size=20,fill="#0b0b0b",w=400,a="start":s.append(f'<text x="{X}" y="{Y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{html.escape(txt)}</text>')
t(48,72,"Same kind of product, very different durability complaints",38,w=700)
t(48,110,f"Share of owner reports that complain about durability. One dot per model, {n} models with 30 reports or more.",22,"#52514e")
t(48,141,"Rows go from the widest gap between models to the narrowest, not from the most complaints to the fewest.",22,"#52514e")
t(48,172,"People write more when something goes wrong, so compare the dots with each other. These are not failure rates.",22,"#52514e")
t(48,267,"Widest gap first",18,"#898781")
t(x(0),267,"0%",18,"#898781",a="middle")
for v in (.2,.4,.6): t(x(v),267,f"{int(v*100)}%",18,"#898781",a="middle")
t(48,203,"Newer models have also had less time to break.",22,"#52514e")
t(1000,267,"Fewest complaints",18,"#898781"); t(1300,267,"Most complaints",18,"#898781")
for v in (0,.2,.4,.6): s.append(f'<line x1="{x(v)}" x2="{x(v)}" y1="{top-30}" y2="{top+rh*len(out)-20}" stroke="#e1e0d9" stroke-width="1"/>')
for i,(c,m,L) in enumerate(out):
    y=top+rh*i+4
    t(L0-28,y+7,c,20,w=600,a="end")
    s.append(f'<line x1="{x(L[0][0])}" x2="{x(L[-1][0])}" y1="{y}" y2="{y}" stroke="#c3c2b7" stroke-width="2"/>')
    s.append(f'<line x1="{x(m)}" x2="{x(m)}" y1="{y-15}" y2="{y+15}" stroke="#0b0b0b" stroke-width="2.5"/>')
    for v,p,r in L: s.append(f'<circle cx="{x(v)}" cy="{y}" r="7.5" fill="#2a78d6" stroke="#fcfcfb" stroke-width="2"/>')
    for X,d in ((1000,L[0]),(1300,L[-1])):
        t(X,y,short(d[1]),18,w=600); t(X,y+20,f"{round(d[0]*100)}% of {d[2]} reports",15,"#52514e")
yb=top+rh*len(out)+38
s.append(f'<line x1="56" x2="56" y1="{yb-20}" y2="{yb+4}" stroke="#0b0b0b" stroke-width="2.5"/>'); t(72,yb,"Average for the category",18,"#52514e")
t(48,yb+38,f"Source: The Owner Complaint Index, theownersay.com/data, {rep:,} owner reports counted in December 2026, sorted by topic automatically. CC BY 4.0",18,"#52514e")
s.append('</svg>')
open('chart.html','w').write('<body style="margin:0">'+''.join(s)+'</body>'); print(W,H)
