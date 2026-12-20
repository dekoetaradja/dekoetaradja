# De Koeta Radja — katalog digital

Website statis untuk katalog dan informasi cabang De Koeta Radja. Harga berasal dari katalog Juli 2026 dan belum termasuk pajak 10%. Harga layanan delivery, jam operasional, dan ketersediaan cabang harus dikonfirmasi.

## Isi data
- `data/master.json`: master utama brand, link, cabang, kategori, 189 menu katalog, tujuh kandidat menu tambahan, dan provenance.
- `data/products.json`: 189 menu untuk website.
- `data/brand.json`: dua cabang, kontak, online delivery, sosial media, E-Menu, review.
- `data/pending-products.json`: tujuh menu dalam daftar SKU Juni 2026 yang belum ada di katalog Juli (tidak dipublikasikan sebagai menu aktif).
- `data/audit.json`: SKU, foto, link, dan konflik harga.
- `data/products.csv` dan `data/branches.csv`: format impor spreadsheet.
- `index.html`, `assets/`, `products/<id>/index.html`: website siap deploy dengan filter, pencarian, dan halaman produk terpisah.

## Deploy
1. Ekstrak paket. Upload **isi di dalam folder dkr-web**, bukan file ZIP, ke branch main repository `dekoetaradja/dekoetaradja`.
2. Di Cloudflare Dashboard > Workers & Pages, buat project Pages dan import repository GitHub tersebut. Gunakan preset None, tidak perlu build command, output directory root repository (atau gunakan Direct Upload untuk folder website).
3. URL deployment baru akan tersedia setelah deploy berhasil. Detail menu menggunakan route `products/<id>/`. Ganti kolom link pada katalog Meta dengan base URL deployment + detail_path setelah menguji URL.
4. Jangan masukkan ID tracking, password atau token API ke master publik. Jika menggunakan GTM, buat container tipe Web dan pasang snippet resmi pada semua halaman. Script assets/app.js sudah menyiapkan dataLayer event view_item, click_grabfood, click_gofood, click_shopeefood, dan click_whatsapp. Meta Pixel ID 2244125246316496 terpasang di setiap halaman untuk event PageView. GTM belum terpasang. Uji event di Meta Events Manager setelah deployment. Klik kanal eksternal bukan bukti transaksi.

## Kontrol kualitas
- Tautan GrabFood per item adalah penanda teks pada halaman menu; sebagian item hanya memiliki tautan restoran.
- Sumber gambar menggunakan URL ImgBB hasil pencocokan sebelumnya. Gambar yang belum ditemukan ditandai tanpa menyisipkan gambar palsu. URL eksternal tidak dijamin terus tersedia. 
- 187 produk dari katalog memiliki SKU yang cocok, dua ID sementara tetap tersedia agar URL stabil. 7 SKU tambahan dari PDF Juni ditempatkan terpisah sampai diverifikasi.
- Harga Juli dipertahankan, sedangkan perbedaan dengan Juni dicatat di audit. Ketersediaan tiap cabang belum tersedia.
- Linktree menampilkan 20% ALL ITEM, tetapi masa berlaku dan syarat belum jelas. Promo tersebut tidak ditampilkan sebagai aktif.
- Master tidak memuat jam operasional yang belum dikonfirmasi. Kanal marketplace yang tampil berasal dari daftar Linktree; untuk RS PON hanya WhatsApp serta Maps yang terverifikasi. 
- Jika ingin memperbarui website, ubah data/master.json lalu jalankan python scripts/build_site.py sebelum deployment (halaman merupakan output statis). File CSV adalah snapshot; sesuaikan jika master berubah.
