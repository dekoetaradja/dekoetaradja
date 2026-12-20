from pathlib import Path
import json,html,urllib.parse,shutil
root=Path(__file__).resolve().parents[1]
m=json.load(open(root/'data/master.json'));b=m['brand'];products=m['products']
e=html.escape
# Master data is the single editable source.
(root/'data'/'products.json').write_text(json.dumps(products,indent=2,ensure_ascii=False),encoding='utf8')
logo=b['profile_image_url']
if (root/'assets'/'brand-logo').exists():
 from PIL import Image
 try:
  im=Image.open(root/'assets'/'brand-logo')
  ext={'JPEG':'.jpg','PNG':'.png','WEBP':'.webp'}.get(im.format)
  if ext:
   (root/'assets'/'brand-logo').rename(root/'assets'/('brand-logo'+ext));logo='assets/brand-logo'+ext
 except: pass
if not logo.startswith('assets/'):
 for f in (root/'assets').glob('brand-logo.*'):logo='assets/'+f.name;break
def url(src,pre=''): return pre+src if src.startswith('assets/') else src
def a(title,href,cls=''):return f'<a class="{cls}" href="{e(href,quote=True)}" target="_blank" rel="noopener noreferrer">{e(title)}</a>'
def rp(n):return 'Rp'+format(n,',').replace(',','.')
def img(p,pre=''):
 src=p.get('local_image_path') or p.get('image_url')
 if src:return f'<div class="product-image"><img src="{e(url(src,pre),quote=True)}" alt="{e(p["title"],quote=True)}" loading="lazy" onerror="this.hidden=true;this.parentElement.classList.add(\'photo-missing\')"></div>'
 return '<div class="product-image photo-missing"></div>'
META_PIXEL_HEAD = "<!-- Meta Pixel Code -->\n<script>\n!function(f,b,e,v,n,t,s)\n{if(f.fbq)return;n=f.fbq=function(){n.callMethod?\nn.callMethod.apply(n,arguments):n.queue.push(arguments)};\nif(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';\nn.queue=[];t=b.createElement(e);t.async=!0;\nt.src=v;s=b.getElementsByTagName(e)[0];\ns.parentNode.insertBefore(t,s)}(window, document,'script',\n'https://connect.facebook.net/en_US/fbevents.js');\nfbq('init', '2244125246316496');\nfbq('track', 'PageView');\n</script>\n<!-- End Meta Pixel Code -->"
META_PIXEL_BODY = '<!-- Meta Pixel noscript -->\n<noscript><img height="1" width="1" style="display:none"\nsrc="https://www.facebook.com/tr?id=2244125246316496&ev=PageView&noscript=1"\n/></noscript>\n<!-- End Meta Pixel noscript -->'

def head(title,pre='',desc='Katalog menu De Koeta Radja, masakan khas Aceh di Cinere dan RS PON.'):
 return f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc,quote=True)}"><title>{e(title)} | De Koeta Radja</title><link rel="stylesheet" href="{pre}assets/style.css"><script defer src="{pre}assets/app.js"></script>{META_PIXEL_HEAD}</head><body>{META_PIXEL_BODY}<header><div class="nav container"><a class="brand" href="{pre or './'}"><img src="{e(url(logo,pre),quote=True)}" alt="Logo De Koeta Radja"><span>De Koeta Radja<small>Masakan Aceh</small></span></a><nav><a href="{pre or './'}#menu">Menu</a><a href="{pre or './'}#cabang">Cabang</a><a href="{pre or './'}#kontak">Kontak</a></nav>{a('Pesan sekarang','https://wa.me/6285287420948','btn small')}</div></header>'''
def footer(pre=''):
 return f'''<footer id="kontak"><div class="container footer-grid"><div><h2>De Koeta Radja</h2><p>Masakan Aceh</p><a href="mailto:{e(b['email'])}">{e(b['email'])}</a></div><div><h3>Hubungi kami</h3>{a('WhatsApp Call Center',b['call_center'])}{a('Linktree',b['linktree'])}{a('E-Menu',b['e_menu'])}{a('Ulasan Google',b['review_url'])}</div><div><h3>Ikuti kami</h3>{''.join(a(k.capitalize(),v) for k,v in b['socials'].items())}</div></div></footer></body></html>'''
branch_cards=[]
for br in b['branches']:
 branch_cards.append(f'''<article class="branch"><div class="branch-label">{'Depok' if br['id']=='cinere' else 'Jakarta Timur'}</div><h3>{e(br['name'])}</h3><p>{e(br['address'])}</p><p class="phone">{e(br['phone'])}</p><div class="buttons">{a('WhatsApp Order',br['whatsapp'],'btn')}{a('Google Maps',br['map_url'],'btn outline')}</div>{'<div class="delivery"><h4>Pesan online</h4>'+''.join(a({'gofood':'GoFood','grabfood':'GrabFood','shopeefood':'ShopeeFood'}[k],v,'channel') for k,v in br['online_food'].items())+'</div>' if br['online_food'] else '<p class="muted">Hubungi WhatsApp cabang untuk informasi menu dan pemesanan.</p>'}</article>''')
hero=next((p for p in products if p['image_url'] and p['category']=='Nasi Gurih Aceh'),next(p for p in products if p['image_url']))
s='assets/nasi-gurih-cover.png'
cards=[]
for p in sorted(products,key=lambda x:not bool(x.get("image_url"))):
 cards.append(f'''<article class="menu-card" data-category="{e(p['category'],quote=True)}" data-search="{e((p['title']+' '+p['id']+' '+p['category']).lower(),quote=True)}"><a href="{p['detail_path']}">{img(p)}<div class="card-copy"><span class="category">{e(p['category'])}</span><h3>{e(p['title'])}</h3><div class="card-bottom"><strong>{rp(p['price_idr'])}</strong><span class="arrow">Lihat menu →</span></div></div></a></article>''')
opts=''.join(f'<option>{e(c["name"])}</option>' for c in m['categories'])
schema=[{'@context':'https://schema.org','@type':'Restaurant','name':br['name'],'address':br['address'],'telephone':br['phone'],'hasMap':br['map_url'],'servesCuisine':'Aceh','sameAs':list(b['socials'].values())} for br in b['branches']]
htmlpage=head('Menu Masakan Aceh di Cinere & RS PON').replace('assets/app.js','assets/app.js?v=2').replace('assets/style.css','assets/style.css?v=2').replace('</head>', '<link rel="icon" href="assets/brand-logo.jpg"><script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<',r'\u003c')+'</script></head>')+f'''<main><section class="hero"><div class="hero-photo"><img fetchpriority="high" src="{s}" alt="Nasi Gurih Aceh"></div><div class="container hero-grid"><div class="hero-copy"><span class="eyebrow">Dari dapur De Koeta Radja</span><h1>Sepiring Aceh,<br><em>penuh rempah.</em></h1><p>Nikmati nasi gurih, mie Aceh, dan kopi khas Aceh di Cinere dan RS PON, Jakarta Timur.</p><div class="buttons"><a class="btn" href="#menu">Lihat menu ↓</a><a class="btn ghost" href="#cabang">Lokasi cabang</a></div></div><div class="gallery"><span aria-live="polite">Nasi Gurih Aceh</span><button aria-label="Foto sebelumnya">←</button><button aria-label="Foto berikutnya">→</button></div></div></section><section class="container" id="menu"><div class="section-head"><div><span class="eyebrow">Katalog hidangan</span><h2>Menu kami</h2></div><span class="subtitle">Harga belum termasuk pajak 10%.</span></div><div class="chips">{''.join('<button type="button">'+name+'</button>' for name in ['Semua','Mie Aceh','Nasi Gurih Aceh','Nasi Goreng Aceh','Roti Canai','Kudapan','Aneka Kopi','Aneka Teh'])}</div><div class="filters"><label>Cari menu atau SKU<input id="search" type="search" placeholder="Contoh: Mie Aceh" autocomplete="off"></label><label>Kategori<select id="category"><option value="">Semua kategori</option>{opts}</select></label><button id="reset" class="btn outline">Reset</button></div><p id="result" aria-live="polite">{len(products)} menu</p><div id="cards" class="menu-grid">{''.join(cards)}</div><p id="empty" hidden>Tidak ada menu yang cocok. Coba pencarian lain.</p></section><section class="branches-section" id="cabang"><div class="container"><span class="eyebrow">CABANG</span><h2>Temukan De Koeta Radja</h2><div class="branches">{''.join(branch_cards)}</div><p class="muted">Ketersediaan, jam buka, dan harga delivery dapat berbeda. Konfirmasikan melalui kanal pemesanan cabang.</p></div></section></main>'''+footer()
(root/'index.html').write_text(htmlpage,encoding='utf8')
for p in products:
 path=root/p['detail_path'];path.mkdir(parents=True,exist_ok=True);pre='../../'
 msg='Halo De Koeta Radja, apakah '+p['title']+' ('+p['id']+') tersedia?'
 ordercards=[]
 for br in b['branches']:
  phone=''.join(c for c in br['phone'] if c.isdigit())
  wa='https://wa.me/'+phone+'?text='+urllib.parse.quote(msg)
  o=a('Tanya via WhatsApp',wa,'btn')
  if br['id']=='cinere':
   o+=a('GrabFood',p['grabfood_menu_anchor'] or br['online_food']['grabfood'],'btn outline')+a('GoFood',br['online_food']['gofood'],'btn outline')+a('ShopeeFood',br['online_food']['shopeefood'],'btn outline')
  ordercards.append(f'<article class="order-branch"><h3>{e(br["name"])}</h3><div class="buttons">{o}</div></article>')
 content=head(p['title'],pre,p['description'])+f'''<main class="container detail" data-product-id="{e(p['id'])}" data-price="{p['price_idr']}"><a class="back" href="../../#menu">← Kembali ke menu</a><div class="detail-grid">{img(p,pre)}<div><span class="category">{e(p['category'])}</span><h1>{e(p['title'])}</h1><span class="sku">SKU: {e(p['sku'] or 'Dalam verifikasi')}</span><p class="price">{rp(p['price_idr'])}</p><p class="muted">Harga katalog, belum termasuk pajak 10%. Ketersediaan dan harga delivery perlu dikonfirmasi.</p><p class="description">{e(p['description'])}</p><h2>Pesan melalui cabang</h2>{''.join(ordercards)}</div></div></main>'''+footer(pre)
 (path/'index.html').write_text(content,encoding='utf8')
print('generated',len(products),'detail pages')
