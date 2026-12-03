export const dimensions=['platform','type','topic'];
export const normalize=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase();
export function values(i,k){return k==='type'?[i.type]:k==='platform'?i.platforms:i.topics}
export function options(items,k){return [...new Set(items.flatMap(i=>values(i,k)))].sort((a,b)=>a.localeCompare(b))}
export function search(items,state){
 const terms=normalize(state.q).trim().split(/\s+/).filter(Boolean);
 const ranked=items.filter(i=>dimensions.every(k=>!state[k]||values(i,k).includes(state[k]))).map(i=>{
 const title=normalize(i.title), summary=normalize(i.description), tags=normalize([...i.platforms,...i.topics,i.type].join(' ')), body=normalize(i.content);
 return {i,score:terms.reduce((n,t)=>n+(title.includes(t)?8:summary.includes(t)?4:tags.includes(t)?3:body.includes(t)?1:-1000),0),matched:terms.every(t=>[title,summary,tags,body].some(v=>v.includes(t)))};
 }).filter(x=>x.matched);
 const alpha=(a,b)=>a.i.title.localeCompare(b.i.title);
 ranked.sort((a,b)=>state.sort==='az'?alpha(a,b):state.sort==='added'?(b.i.added||'').localeCompare(a.i.added||'')||alpha(a,b):state.sort==='updated'?(b.i.updated||'').localeCompare(a.i.updated||'')||alpha(a,b):b.score-a.score||Number(a.i.type==='Planned idea')-Number(b.i.type==='Planned idea')||alpha(a,b));
 return ranked.map(x=>x.i)
}
export function readState(query){const p=new URLSearchParams(query),s={q:p.get('q')||'',sort:p.get('sort')||'relevance'};if(!['relevance','az','updated','added'].includes(s.sort))s.sort='relevance';for(const k of dimensions)s[k]=p.get(k)||'';return s}
export function writeState(s){const p=new URLSearchParams();for(const k of ['q',...dimensions,'sort'])if(s[k]&&!(k==='sort'&&s[k]==='relevance'))p.set(k,s[k]);return p.toString()}