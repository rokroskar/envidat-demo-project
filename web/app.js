const el = id => document.getElementById(id);
const fmt = (year,day) => new Date(Date.UTC(year,0,day)).toLocaleDateString('en-GB',{day:'numeric',month:'short',timeZone:'UTC'});
async function start(){
  const response=await fetch('observations.json');
  if(!response.ok) throw Error(response.status);
  const data=await response.json();
  const stations=[...new Map(data.map(r=>[r.id,r])).values()].sort((a,b)=>a.name.localeCompare(b.name));
  for(const s of stations) el('station').add(new Option(s.name+' · '+s.alt+' m',s.id));
  const lo=Math.floor(Math.min(...data.map(r=>Math.min(r.melt,r.growth)))/20)*20;
  const hi=Math.ceil(Math.max(...data.map(r=>Math.max(r.melt,r.growth)))/20)*20;
  const pct=n=>100*(n-lo)/(hi-lo);
  function render(){
    const rows=data.filter(r=>r.id===el('station').value);
    rows.sort(el('order').value==='year'?(a,b)=>a.year-b.year:(a,b)=>b.lag-a.lag||a.year-b.year);
    const s=rows[0],lags=rows.map(r=>r.lag).sort((a,b)=>a-b);
    el('title').textContent=s.name;
    el('note').textContent=s.id+' · '+s.alt+' m · '+rows.length+' observed seasons · Median interval '+(lags[(lags.length-1)>>1]+lags[lags.length>>1])/2+' days';
    let ticks='';
    for(let d=lo;d<=hi;d+=20) ticks+='<span class="tick" style="left:'+pct(d)+'%">'+d+'</span>';
    el('chart').innerHTML='<div class="row axis"><span>Year</span><div class="ticks">'+ticks+'</div><span>Days</span></div>';
    el('rows').replaceChildren();
    for(const r of rows){
      const row=document.createElement('div');row.className='row';
      row.title=r.year+' · '+fmt(r.year,r.melt)+' → '+fmt(r.year,r.growth)+' · '+r.lag+' days';
      row.innerHTML='<span>'+r.year+'</span><div class="track"><i class="span" style="left:'+pct(Math.min(r.melt,r.growth))+'%;width:'+Math.abs(pct(r.growth)-pct(r.melt))+'%"></i><i class="dot melt" style="left:'+pct(r.melt)+'%"></i><i class="dot growth" style="left:'+pct(r.growth)+'%"></i></div><span>'+r.lag+'</span>';
      el('chart').append(row);
      const tr=el('rows').insertRow();for(const v of [r.year,fmt(r.year,r.melt),fmt(r.year,r.growth),r.lag+' days']) tr.insertCell().textContent=v;
    }
  }
  el('station').onchange=el('order').onchange=render;render();
}
start().catch(()=>el('note').textContent='The observations could not be loaded. Reload to try again.');
