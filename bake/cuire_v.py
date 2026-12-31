# petites planches et grandes planches animees des 28 timbres (numeros 94 a 121)
from cuire import *
from variantes import V,ORDREV
FN.update(V)
if __name__=='__main__':
    with Pool(2) as p: R=p.map(un,list(enumerate(ORDREV,93)),chunksize=1)
    J=lambda x:json.dumps(x,separators=(',',':'));os.makedirs('../base/combat',exist_ok=True)
    open('../base/timbresdata.js','w').write('/* planches des timbres, fabriquees par bake/cuire_v.py */\nObject.assign(PM,'+J({str(r[0]):r[2] for r in R})+');\nObject.assign(PS,'+J({str(r[0]):r[3] for r in R}).replace('],"','],\n"')+');\nconst ANDT='+J({str(r[0]):r[4] for r in R})+';\n')
    s=open('../combat/lot04.js').read();s=s if '"94":' in s else None
    a=open('../combat/lot04.js').read();d=json.loads(a[a.index('{'):a.rindex('}')+1])
    d.update({str(r[0]):r[5] for r in R if r[0]<=100});open('../combat/lot04.js','w').write('cbLot(4,'+J(d)+');\n')
    open('../combat/lot05.js','w').write('cbLot(5,'+J({str(r[0]):r[5] for r in R if r[0]>100})+');\n')
    print(os.path.getsize('../base/timbresdata.js')//1000,'Ko',[(f,os.path.getsize('../combat/'+f)//1000) for f in sorted(os.listdir('../combat'))],[(r[1],r[4][0][:2]) for r in R if max(r[4][0][:2]+r[4][1][:2])>156])
