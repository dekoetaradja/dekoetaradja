window.dataLayer=window.dataLayer||[];
const detail=document.querySelector('[data-product-id]');
if(detail)window.dataLayer.push({event:'view_item',ecommerce:{currency:'IDR',value:Number(detail.dataset.price),items:[{item_id:detail.dataset.productId,price:Number(detail.dataset.price)}]}})
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;let event=null;let href=a.href;if(href.includes('food.grab.com'))event='click_grabfood';else if(href.includes('gofood.link'))event='click_gofood';else if(href.includes('shopee.co.id'))event='click_shopeefood';else if(href.includes('whatsapp.com')||href.includes('wa.me'))event='click_whatsapp';if(event)window.dataLayer.push({event,item_id:detail?.dataset.productId||null})});
const search=document.getElementById('search'),cat=document.getElementById('category');
if(search&&cat){const cards=[...document.querySelectorAll('.menu-card')];function filter(){let n=0;const q=search.value.toLowerCase().trim();for(const c of cards){const visible=(!cat.value||cat.value===c.dataset.category)&&(!q||c.dataset.search.includes(q));c.hidden=!visible;if(visible)n++}document.getElementById('result').textContent=n+' menu';document.getElementById('empty').hidden=n>0}search.addEventListener('input',filter);cat.addEventListener('change',filter);document.getElementById('reset').addEventListener('click',()=>{search.value='';cat.value='';filter()})}

if(search){
 const photos=[['nasi-gurih-cover','Nasi Gurih Aceh'],['p06_1','Mie Aceh'],['p02_2','Sajian De Koeta Radja']];
 let current=0;
 document.querySelectorAll('.gallery button').forEach((button,i)=>button.onclick=()=>{
 current=(current+(i?1:-1)+photos.length)%photos.length;
 const [file,label]=photos[current],img=document.querySelector('.hero-photo img');
 img.src='assets/'+file+'.png';img.alt=label;document.querySelector('.gallery span').textContent=label;
 });
 const chips=[...document.querySelectorAll('.chips button')];
 function sync(){chips.forEach((el,i)=>el.setAttribute('aria-pressed',(i?el.textContent:'')===cat.value))}
 chips.forEach((el,i)=>el.onclick=()=>{cat.value=i?el.textContent:'';cat.dispatchEvent(new Event('change'))});
 cat.addEventListener('change',sync);document.querySelector('#reset').addEventListener('click',sync);sync();
 const more=document.createElement('button');more.className='btn outline more';document.querySelector('#cards').after(more);
 let limit=12;
 function paginate(){let count=0;document.querySelectorAll('.menu-card:not([hidden])').forEach(el=>el.classList.toggle('later',++count>limit));more.hidden=count<=limit;more.textContent='Lihat '+Math.min(12,count-limit)+' menu lainnya ↓'}
 more.onclick=()=>{limit+=12;paginate()};
 for(const [el,event] of [[cat,'change'],[search,'input'],[document.querySelector('#reset'),'click']])el.addEventListener(event,()=>{limit=12;paginate()});
 paginate();
}
