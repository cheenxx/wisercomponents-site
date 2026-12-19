function searchNormal(value){return String(value).toLowerCase().replace(/[µμ]/g,'u').replace(/(\d+(?:\.\d+)?)\s*(pf|nf|uf)\b/g,(_,n,u)=>String(Number((Number(n)*({pf:1,nf:1000,uf:1000000}[u])).toPrecision(12)))+'pf').replace(/op[- ]?amps?/g,'amplifier').replace(/\bmos\b/g,'mosfet').replace(/[\s-]+/g,'');}
const search = document.getElementById('lookup');
if(search){
 const config=JSON.parse(document.getElementById('catalog-config').textContent);
 const controls={type:document.getElementById('family')};
 const facets={}; const panel=document.getElementById('parameter-filters');
 const lists={category:config.categories,type:config.types,industry:config.industries,application:config.applications};
 const sections=[...document.querySelectorAll('.product-group')],buttons=[...document.querySelectorAll('[data-cat]')];
 const cards=sections.flatMap(section=>[...section.querySelectorAll('.product-card')].map(element=>{
  let candidates=[];try{candidates=JSON.parse(element.dataset.candidates||'[]')}catch{}
  return {element,section,category:section.dataset.section,type:element.dataset.type,industry:(element.dataset.apps||'').split(/\s+/),application:(element.dataset.applications||'').split(/\s+/),attributes:JSON.parse(element.dataset.attributes||'{}'),search:searchNormal(element.dataset.search||''),candidates:Array.isArray(candidates)?candidates:[]};
 }));
 const state={category:'',type:'',industry:'',application:'',q:''};
 const find=(key,value)=>lists[key].find(item=>item.id===value||item.label===value||(item.aliases||[]).includes(value));
 function normalize(){
  for(const key of Object.keys(lists))state[key]=find(key,state[key])?.id||'';
  if(state.category&&state.type&&find('type',state.type).categoryId!==state.category)state.type='';
 }
 function readURL(){
  const params=new URLSearchParams(location.search);
  for(const key of ['category','industry','application','q'])state[key]=params.get(key)||'';
  state.type=params.get('type')||params.get('family')||'';
  // An old category can have split: preserve the more specific legacy family.
  const legacyCategory=state.category&&!lists.category.some(item=>item.id===state.category);
  const resolvedType=find('type',state.type),resolvedCategory=find('category',state.category);
  if(resolvedType&&resolvedCategory&&(params.has('family')||legacyCategory)&&resolvedType.categoryId!==resolvedCategory.id)state.category=resolvedType.categoryId;
  for(const key of Object.keys(facets))delete facets[key];for(const [key,value] of params)if(key.startsWith('p_'))facets[key.slice(2)]=value;normalize();search.value=state.q;
 }
 function candidateMatches(card){const q=searchNormal(state.q.trim());return q?card.candidates.filter(c=>searchNormal(c.mpn||'').includes(q)):[];}
 function matches(card,except=''){
  return Object.entries(facets).every(([key,value])=>!value||card.attributes[key]===value)&&['category','type','industry','application'].every(key=>key===except||!state[key]||(Array.isArray(card[key])?card[key].includes(state[key]):card[key]===state[key]))&&(!state.q.trim()||state.q.trim().replace(/(\d)\s+(?=[pnuµμ]?[fva]\b)/gi,'$1').split(/\s+/).every(token=>card.search.includes(searchNormal(token)))||candidateMatches(card).length>0);
 }
 function syncURL(){
  const url=new URL(location.href);for(const key of ['category','type','family','industry','application','q'])url.searchParams.delete(key);
  for(const key of ['category','type','industry','application','q'])if(state[key])url.searchParams.set(key,state[key]);
  for(const key of [...url.searchParams.keys()])if(key.startsWith('p_'))url.searchParams.delete(key);for(const [key,value] of Object.entries(facets))if(value)url.searchParams.set('p_'+key,value);if(url.href!==location.href)history.replaceState(null,'',url);
 }
 function render(){
  normalize();
  panel.replaceChildren();
  if(state.type){
   const pool=cards.filter(c=>c.type===state.type);
   const keys=[...new Set(pool.flatMap(c=>Object.keys(c.attributes)))];
   for(const key of keys){
    const values=[...new Set(pool.map(c=>c.attributes[key]).filter(Boolean))].sort((a,b)=>a.localeCompare(b,undefined,{numeric:true}));
    const label=document.createElement('label');label.textContent=key.replace(/([A-Z])/g,' $1');const select=document.createElement('select');
    select.add(new Option('All values','')); for(const v of values)select.add(new Option(v,v));select.value=facets[key]||'';
    select.addEventListener('change',()=>{facets[key]=select.value;render()});label.append(select);panel.append(label);
   }
  }else panel.textContent='Choose a product type to filter by its electrical and package parameters.';
  for(const [key,select] of Object.entries(controls)){
   const all=document.createElement('option');all.value='';all.textContent=key==='type'?'All product types':key==='industry'?'All industries':'All applications';select.replaceChildren(all);
   for(const item of lists[key].filter(item=>key!=='type'||!state.category||item.categoryId===state.category)){
    const count=cards.filter(card=>matches(card,key)&&(Array.isArray(card[key])?card[key].includes(item.id):card[key]===item.id)).length;
    const option=document.createElement('option');option.value=item.id;option.textContent=item.label+' ('+count+')';option.disabled=count===0&&state[key]!==item.id;select.append(option);
   }select.value=state[key];
  }
  let count=0;
  for(const card of cards){
   const visible=matches(card);card.element.hidden=!visible;if(visible)count++;card.element.querySelector('.candidate-match')?.remove();
   const candidates=visible?candidateMatches(card):[];
   if(candidates.length){
    const note=document.createElement('div');note.className='candidate-match';note.append('Related candidate: ');
    candidates.forEach((candidate,index)=>{
     if(index)note.append(', ');const label=[candidate.manufacturer,candidate.mpn].filter(Boolean).join(' ');
     try{const url=new URL(candidate.url,location.href);if(url.origin!==location.origin||!url.pathname.split('/').pop().startsWith('candidate-'))throw new Error('Invalid candidate path');const anchor=document.createElement('a');anchor.href=url.pathname;anchor.textContent=label;note.append(anchor);}catch{note.append(label);}
    });card.element.append(note);
   }
  }
  for(const section of sections)section.hidden=![...section.querySelectorAll('.product-card')].some(card=>!card.hidden);
  for(const button of buttons)button.setAttribute('aria-pressed',String(button.dataset.cat===state.category));
  document.getElementById('empty').hidden=count>0;
  document.getElementById('lookup-status').textContent=count+' original '+(count===1?'part':'parts')+(count?' found.':'. Try clearing a filter.');
  const chips=document.getElementById('active-filters');chips.replaceChildren();
  for(const key of ['category','type','industry','application','q']){
   if(!state[key])continue;const label=key==='q'?'Search: '+state.q:find(key,state[key]).label;
   const chip=document.createElement('button');chip.type='button';chip.className='filter-chip';chip.textContent=label+' ×';chip.setAttribute('aria-label','Clear '+label);
   chip.addEventListener('click',()=>{state[key]='';if(key==='type'||key==='category')for(const f of Object.keys(facets))delete facets[f];if(key==='q')search.value='';render();});chips.append(chip);
  }syncURL();
 }
 for(const button of buttons)button.addEventListener('click',()=>{for(const key of Object.keys(facets))delete facets[key];state.category=button.dataset.cat;normalize();render();});
 for(const [key,control] of Object.entries(controls))control.addEventListener('change',()=>{for(const key of Object.keys(facets))delete facets[key];state[key]=control.value;render();});
 search.addEventListener('input',()=>{state.q=search.value;render();});
 document.getElementById('clear').addEventListener('click',()=>{for(const key of Object.keys(facets))delete facets[key];for(const key of Object.keys(state))state[key]='';search.value='';render();});
 document.getElementById('component-search').addEventListener('submit',event=>{event.preventDefault();state.q=search.value;render();const target=sections.find(section=>!section.hidden)||document.getElementById('empty');target.tabIndex=-1;target.focus({preventScroll:true});target.scrollIntoView({block:'start'});});
 window.addEventListener('popstate',()=>{readURL();render();});readURL();render();
}

document.addEventListener('click', event => {
  for (const menu of document.querySelectorAll('.navdrop[open]')) {
    if (!menu.contains(event.target)) menu.open=false;
  }
});
document.addEventListener('keydown', event => {
  if(event.key!=='Escape') return;
  const openMenu=document.querySelector('.navdrop[open]');
  if(openMenu){openMenu.open=false;openMenu.querySelector('summary').focus();}
});
if(location.pathname.endsWith('/industries.html') && ['#ai','#energy','#industrial'].includes(location.hash)){
  location.replace('industry-'+location.hash.slice(1)+'.html');
}
