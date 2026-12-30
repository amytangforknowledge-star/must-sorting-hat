import json,re,pathlib
p=pathlib.Path
src=p('index.html').read_text()
def rows(name):
 return [x.split('|') for x in re.search('const '+name+'=`([^`]+)',src)[1].strip().splitlines()]
qs=rows('quiz')
weights=[[a[-2:] for a in q[2:]] for q in qs]
qs=[q[:2]+[a[:-2] for a in q[2:]] for q in qs]
schools=rows('schools')
ends=rows(r'\[event,x,y,first,second\]')
model=[qs,[[s[6],s[7],*e,s[8]] for s,e in zip(schools,ends)]]
def js(x):return json.dumps(x,ensure_ascii=False).replace('<',r'\u003c')
src=src[:src.index('const quiz=')]+'const weights='+js(weights)+'\nconst [quiz,details]=__COPY__\n'+src[src.index('const traits='):]
src=src.replace('quiz[i][x+2].slice(-2)','weights[i][x]').replace('page<12?x.slice(0,-2):x','x')
src=src[:src.index('const [event')]+"""const [left,right,event,x,y,first,second]=details[list[0][0]]
"""+src[src.index('const extra='):]
src=src.replace('s[6],s[7]','left,right').replace('s[8]','details[schools.indexOf(s)][7]')
src=src.replace('const schools=`'+re.search('const schools=`([^`]+)',src)[1]+'`.trim().split(\'\\n\').map(s=>s.split(\'|\'))','const schools='+js([s[:6]+['','','',s[9]] for s in schools]))
p('editor.html').write_text(p('editor.tpl').read_text().replace('MODEL',js(model)).replace('NAMES',js([s[0] for s in schools])).replace('SOURCE',js(src)))
