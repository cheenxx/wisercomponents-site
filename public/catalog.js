const search = document.getElementById('lookup');
if(search){
 const family=document.getElementById('family'),industry=document.getElementById('industry');
 const params=new URLSearchParams(location.search);
 let category=params.get('category')||'';
 industry.value=params.get('industry')||'';
 const sections=[...document.querySelectorAll('.product-group')], buttons=[...document.querySelectorAll('[data-cat]')];
 function apply(){
  for(const section of sections){
   let visible=false;
   for(const card of section.querySelectorAll('.product-card')){
    card.hidden=Boolean((category&&section.dataset.section!==category)||(family.value&&card.dataset.family!==family.value)||(industry.value&&!card.dataset.apps.split(' ').includes(industry.value))||!card.dataset.search.includes(search.value.trim().toLowerCase()));
    if(!card.hidden)visible=true;
   }
   section.hidden=!visible;
  }
  for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.cat===category));
  document.getElementById('empty').hidden=sections.some(s=>!s.hidden);
  const status=document.getElementById('lookup-status');
  if(status) status.textContent=search.value.trim()
    ? (sections.some(s=>!s.hidden) ? 'Matching components below.' : 'No matching components.')
    : '';
 }
 const searchForm=document.getElementById('component-search');
 if(searchForm) searchForm.addEventListener('submit',event=>{
  event.preventDefault();
  apply();
  const target=sections.find(section=>!section.hidden)||document.getElementById('empty');
  target.tabIndex=-1;
  target.focus({preventScroll:true});
  target.scrollIntoView({block:'start'});
 });
 for(const b of buttons)b.onclick=()=>{category=b.dataset.cat;family.value='';apply()};
 for(const f of [search,family,industry])f.addEventListener('input',apply);
 document.getElementById('clear').onclick=()=>{search.value=family.value=industry.value=category='';apply()};
 apply();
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
