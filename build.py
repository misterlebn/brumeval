import os
R=os.path.dirname(os.path.abspath(__file__))+'/'
b=R+'src/';t=open(b+'index.tpl.html',encoding='utf8').read()
L='assets mamandata sprites2 icones oeufdata matieres sheets timbresdata fxdata ombres engine dex regions world data story audio game battle legende main cine aventure sons tactique anims souverains quetes maison village defis guilde joueur interieurs animdata combat dresdata dresseurs volumes peuple arrivees camera opening menu donjons apparitions steles niveaux herondine guides sourdine liaison evoluer parties hasard herbes marche simple tactile pension sac musiques pas beaute fluide timbres fragdata aptitudes arbre departdata depart'.split()
s=''.join('<script>\n'+open(b+f+'.js',encoding='utf8').read()+'</script>\n' for f in L)
open(R+'index.html','w',encoding='utf8').write(t.replace('<!--SCRIPTS-->',s));print(len(t+s)/1e6,'Mo')
