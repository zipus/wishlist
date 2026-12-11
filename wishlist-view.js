'use strict';

const budget=document.querySelector('#presupuesto');
const easy=document.querySelector('#facil');
const countLabel=document.querySelector('#estado');
const tableBox=document.querySelector('#tabla-regalos');
const tableBody=tableBox.querySelector('tbody');
const cardButton=document.querySelector('#ver-tarjetas');
const tableButton=document.querySelector('#ver-tabla');
const giftSections=[...document.querySelectorAll('main section:not([data-owned])')];
const giftIds=new Set(giftSections.map(section=>section.id));
const nav=[...document.querySelectorAll('.nav a')].map(link=>({link,id:link.hash.slice(1)}));
const sorter=[...tableBox.querySelectorAll('button[data-sort]')];
const text=(el)=>el?.textContent.trim() || '';
const collator=new Intl.Collator('es',{sensitivity:'base',numeric:true});
const state={view:'cards',sort:null,ascending:true};

function cell(row,tag,cls,label){
  const node=document.createElement(tag);
  node.className=cls;
  if(label)node.textContent=label;
  row.appendChild(node);
  return node;
}

const rows=giftSections.flatMap(section=>{
  const category=text(section.querySelector('h2'));
  return [...section.querySelectorAll('article')].map(card=>{
    const row=document.createElement('tr');
    const title=text(card.querySelector('h3'));
    const tag=card.querySelector('.tag');
    cell(row,'td','sheet-cat',category);
    cell(row,'th','sheet-title',title).scope='row';
    cell(row,'td','sheet-price',text(card.querySelector('.price')));
    const status=cell(row,'td','sheet-status');
    if(tag)status.appendChild(tag.cloneNode(true));
    else status.textContent='—';
    const details=[text(card.querySelector('.cardbody h3 + p')),text(card.querySelector('.isbn'))].filter(Boolean).join(' · ');
    cell(row,'td','sheet-details',details);
    const links=cell(row,'td','sheet-links');
    for(const a of card.querySelectorAll('.shops a, .award a'))links.appendChild(a.cloneNode(true));
    if(!links.firstChild)links.textContent='—';
    return {section:section.id,card,row,category,title,min:card.dataset.min===''?null:Number(card.dataset.min),easy:tag?.classList.contains('easy')||false};
  });
});

function compare(a,b){
  if(state.sort==='price'){
    if(a.min===null||b.min===null)return a.min===null?(b.min===null?0:1):-1;
    return (a.min-b.min)*(state.ascending?1:-1);
  }
  return collator.compare(a[state.sort],b[state.sort])*(state.ascending?1:-1);
}

function refresh(){
  const limit=budget.value?Number(budget.value):null;
  const matching=rows.filter(r=>{
    r.visible=(!easy.checked||r.easy)&&(limit===null||(r.min!==null&&r.min<=limit));
    r.card.hidden=!r.visible;
    return r.visible;
  });
  const visibleCategories=new Set(matching.map(r=>r.section));
  const table=state.view==='table';
  for(const s of giftSections)s.hidden=table||!visibleCategories.has(s.id);
  for(const {link,id} of nav){
    if(!giftIds.has(id))continue;
    link.hidden=!visibleCategories.has(id);
    link.hash=table?'#fila-'+id:'#'+id;
  }
  tableBox.hidden=!table||!matching.length;
  cardButton.setAttribute('aria-pressed',String(!table));
  tableButton.setAttribute('aria-pressed',String(table));
  if(table){
    if(state.sort)matching.sort(compare);
    const marked=new Set();
    for(const r of rows)r.row.removeAttribute('id');
    for(const r of matching)if(!marked.has(r.section)){
      r.row.id='fila-'+r.section;
      marked.add(r.section);
    }
    tableBody.replaceChildren(...matching.map(r=>r.row));
  }
  for(const btn of sorter){
    const active=state.sort===btn.dataset.sort;
    const th=btn.closest('th');
    if(active)th.setAttribute('aria-sort',state.ascending?'ascending':'descending');
    else th.removeAttribute('aria-sort');
    btn.querySelector('span').textContent=active?(state.ascending?'↑':'↓'):'↕';
  }
  countLabel.textContent=matching.length?matching.length+' ideas'+(limit===null?'':' con alguna opción dentro del presupuesto'):'No hay ideas con estos filtros.';
}

function setView(view){
  state.view=view;
  try{localStorage.setItem('wishlist-view',view)}catch{}
  refresh();
}
cardButton.addEventListener('click',()=>setView('cards'));
tableButton.addEventListener('click',()=>setView('table'));
budget.addEventListener('change',refresh);
easy.addEventListener('change',refresh);
for(const button of sorter)button.addEventListener('click',()=>{
  const col=button.dataset.sort;
  state.ascending=state.sort===col?!state.ascending:true;
  state.sort=col;
  refresh();
});
document.addEventListener('error',event=>{
  if(event.target instanceof HTMLImageElement&&event.target.classList.contains('cover'))(event.target.closest('figure')||event.target).hidden=true;
},true);
for(const img of document.querySelectorAll('.cover'))if(img.complete&&!img.naturalWidth)(img.closest('figure')||img).hidden=true;
const fragment=location.hash;
if(fragment.startsWith('#fila-'))state.view='table';
else if(!fragment){
  try{if(localStorage.getItem('wishlist-view')==='table')state.view='table'}catch{}
}
document.querySelector('#filtros').hidden=false;
countLabel.hidden=false;
refresh();
if(fragment.startsWith('#fila-'))requestAnimationFrame(()=>document.getElementById(fragment.slice(1))?.scrollIntoView());
