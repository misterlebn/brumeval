import re
b='/home/claude/bv/src/';t=open(b+'index.tpl.html',encoding='utf8').read()
s=''.join('<script>\n'+open(b+f+'.js',encoding='utf8').read()+'</script>\n' for f in('assets','engine','world','data','audio','game','battle','main'))
open('/home/claude/bv/index.html','w',encoding='utf8').write(t.replace('<!--SCRIPTS-->',s));print(len(t+s)/1e6,'Mo')
