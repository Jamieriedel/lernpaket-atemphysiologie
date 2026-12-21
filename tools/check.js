const fs=require('fs');const s=fs.readFileSync(process.argv[2]||'index.html','utf8');
const m=s.match(/const TOPICS=[\s\S]*?const BLOCKS=CHAP[^\n]*/)[0];
const f=new Function('const T="",S="";'+m.replace(/const SK=\{[\s\S]*?\n\};/,'')+';return {TOPICS,POOL,CHAP,BLOCKS};');
const {TOPICS,POOL,CHAP,BLOCKS}=f();
const ids=new Set(),cids=new Set();let probs=[],nc=0;
for(const z of POOL){ if(ids.has(z.id))probs.push('dup z '+z.id); ids.add(z.id);
 if(!TOPICS[z.topic])probs.push('topic '+z.id); if(!z.cards.length)probs.push('nocards '+z.id);
 for(const c of z.cards){nc++; if(cids.has(c.id))probs.push('dup c '+c.id); cids.add(c.id); if(!c.q.trim().endsWith('?'))probs.push('q? '+c.id);}
 if(!CHAP.some(c=>c.ids.includes(z.id)))probs.push('orphan '+z.id);
 const unb=(z.lines.join(' ')+(z.merke||'')).split('==').length%2===0; if(unb)probs.push('== unbalanced '+z.id);}
for(const c of CHAP)for(const i of c.ids)if(!ids.has(i))probs.push('missing '+i);
console.log('zettel',POOL.length,'cards',nc); console.log(probs.join('\n')||'no problems');
for(const b of BLOCKS)console.log(b.num,b.short,b.zettel.length,b.zettel.reduce((a,z)=>a+z.cards.length,0));
