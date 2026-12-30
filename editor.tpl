<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>澳科大分院帽 · 文案编辑室</title>
<style>*{box-sizing:border-box}body{background:#091933;color:#ffedcb;font:16px/1.6 system-ui;margin:22px auto;padding:0 18px;max-width:640px}small{letter-spacing:3px;color:#edc376}h1{margin:4px 0}p{color:#c2d4ed;font-size:14px}textarea,select,button{display:block;border:1px solid #466084;border-radius:10px;background:#132949;color:white;font:inherit;padding:10px;width:100%;margin:5px 0 14px}select{color:#ffdc95}textarea{resize:vertical}button{background:#f8d390;color:#102548;font-weight:bold;cursor:pointer}footer{position:sticky;bottom:0;background:#091933;padding:5px 0}#msg{font-size:13px}</style>
<small>M.U.S.T.　✦　B + C</small><h1>分院帽文案编辑室</h1>
<p>选一道公共题或一个学院。可以改措辞、加校内梗，保留选项原意和顺序，评分会自动沿用。请用简体输入，生僻字和校内简称请在导出后检查繁体显示。</p>
<select id="pick" aria-label="选择文案"></select><form></form><footer><div id="msg"></div><button id="save">导出可玩的 index.html</button></footer>
<script>
const data=MODEL,names=NAMES,source=SOURCE
const pick=document.querySelector('select'),form=document.querySelector('form'),msg=document.querySelector('#msg')
const labels=[['标题','题干','A','B','C','D'],['第 13 题 · 任务 A','任务 B','第 14 题 · 突发事件（后接「你先关心什么？」）','先关心 A','先关心 B','第 15 题 · 作品 A','作品 B','分院帽吐槽']]
let key='must.copy.v2'
try{let old=JSON.parse(localStorage.getItem(key));if(old&&data.every((g,i)=>g.every((r,j)=>r.every((_,k)=>typeof old[i][j][k]==='string'))))data.splice(0,2,...old)}catch{}
data.forEach((g,i)=>g.forEach((r,j)=>pick.add(new Option(i?'学院 · '+names[j]:'公共题 '+(j+1)+' · '+r[0],i+'-'+j))))
function paint(){
form.replaceChildren()
let [i,j]=pick.value.split('-'),r=data[i][j]
labels[i].forEach((label,k)=>{
 let l=document.createElement('label'),t=document.createElement('textarea')
 l.textContent=label;t.rows=2;t.value=r[k];l.append(t);form.append(l)
 t.oninput=()=>{r[k]=t.value;if(i==='0'&&!k)pick.selectedOptions[0].text='公共题 '+(+j+1)+' · '+t.value
 try{localStorage.setItem(key,JSON.stringify(data));msg.textContent='草稿已保存在当前浏览器，请导出留存。'}catch{msg.textContent='当前浏览器无法保存草稿，关闭前请导出。'}}
})}
pick.onchange=paint;paint()
document.querySelector('#save').onclick=async()=>{
for(let i=0;i<2;i++)for(let j=0;j<12;j++)if(data[i][j].some(x=>!x.trim())){pick.value=i+'-'+j;paint();msg.textContent='请先补齐空白项。';return}
let content=JSON.stringify(data.map(g=>g.map(r=>r.map(s=>s.replaceAll('&','＆').replaceAll('<','＜').replaceAll('>','＞')))))
let out=source.replace('__COPY__',()=>content)
const save=document.querySelector('#save')
if(out.includes('const embeddedArt={}') && location.protocol!=='file:'){
 save.disabled=true
 try{
 const keys=names.flatMap((_,i)=>['A','B'].map(c=>String(i+1).padStart(2,'0')+c)).concat(['hidden-general','hidden-intl'])
 const art={}
 for(let n=0;n<keys.length;n+=4){
 msg.textContent='正在打包海报 '+n+' / 26'
 await Promise.all(keys.slice(n,n+4).map(async k=>{
  const response=await fetch('assets/'+k+'.png')
  if(!response.ok)throw Error(k)
  const blob=await response.blob()
  if(!blob.type.startsWith('image/'))throw Error(k)
  art[k]=await new Promise((resolve,reject)=>{const f=new FileReader();f.onload=()=>resolve(f.result);f.onerror=reject;f.readAsDataURL(blob)})
 }))
 }
 out=out.replace('const embeddedArt={}',()=> 'const embeddedArt='+JSON.stringify(art))
 msg.textContent='已打包全部海报。导出只保存在本机。'
 }catch{msg.textContent='素材下载失败，请检查网络并重试。';return}finally{save.disabled=false}
}
let url=URL.createObjectURL(new Blob([out],{type:'text/html;charset=utf-8'}))
let link=document.createElement('a');link.href=url;link.download='index.html';link.click();setTimeout(()=>URL.revokeObjectURL(url),60000)
}
</script></html>
