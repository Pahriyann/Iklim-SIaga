# Iklim Siaga

Iklim Siaga adalah aplikasi cuaca yang memberi peringatan dini dan saran tindakan sesuai profesi pemakainya. Petani, nelayan, lansia, dan warga umum melihat cuaca yang sama, tetapi mendapat saran yang berbeda. Nelayan yang melihat angin kencang akan disarankan menunda melaut. Petani yang melihat panas terik akan disarankan kerja di lahan sebelum pukul 09.00.

Aplikasi ini dibuat untuk lomba aplikasi **Climate-Sphere: Designing Solutions, Building Resilience**, dengan fokus SDG 13 (Penanganan Perubahan Iklim) subtema Adaptasi Perubahan Iklim.

Tidak perlu daftar atau login. Buka aplikasinya, lalu langsung pakai.

## Apa yang bisa dilakukan aplikasi ini

**Beranda.** Menampilkan cuaca saat ini di lokasimu: suhu, suhu terasa, kelembapan, angin, hembusan angin, tekanan udara, hujan, dan kualitas udara (AQI dan PM2.5). Ada juga prakiraan per jam untuk 24 jam ke depan dan prakiraan 5 hari. Label di pojok menunjukkan status data: LIVE kalau data baru diambil, OFFLINE kalau sedang memakai data terakhir yang tersimpan.

**Siaga.** Mengecek lima bahaya cuaca dan memberi tingkat peringatan untuk masing-masing: Aman, Waspada, Siaga, atau Bahaya. Setiap bahaya punya tiga saran tindakan yang disesuaikan dengan peranmu (Umum, Petani, Nelayan, atau Lansia & anak).

| Bahaya | Waspada | Siaga | Bahaya |
| --- | --- | --- | --- |
| Panas terasa | 32 °C | 36 °C | 41 °C |
| Sinar UV | indeks 6 | indeks 8 | indeks 11 |
| Angin kencang | 39 km/jam | 50 km/jam | 62 km/jam |
| Hujan lebat | 5 mm/jam | 10 mm/jam | 20 mm/jam |
| Polusi udara | AQI 51 | AQI 101 | AQI 151 |

**Peta.** Peta atmosfer dengan lapisan angin, hujan, dan kualitas udara. Tampilan petanya bisa diganti antara satelit, jalan, topografi, dan medan, dan bisa diperbesar atau diperkecil. Ada tombol untuk membuka peta yang sama di Windy.com. Data peta diperbarui otomatis setiap 10 menit.

**Belajar.** Lima modul singkat tentang gelombang panas, polusi udara dan kabut asap, banjir dan hujan ekstrem, kekeringan dan gagal panen, serta cuaca ekstrem di laut. Setiap modul berisi penjelasan, langkah tindakan, dan tautan ke sumber seperti WHO, CDC, US EPA, BMKG, dan FAO.

**Profil.** Menghitung berapa langkah adaptasi yang sudah kamu selesaikan, dan menjelaskan bagaimana aplikasi ini mendukung target SDG 13.1 dan 13.3.

**Fitur lain**

- Cari kota atau desa lain tanpa mengubah lokasi utama.
- Lokasi diambil dari GPS. Kalau GPS tidak tersedia, aplikasi memakai perkiraan lokasi dari alamat IP.
- Tombol telepon ke nomor darurat 112 (Layanan Darurat Terpadu), 115 (Basarnas), dan 117 (BNPB).
- Bagikan lokasi lewat WhatsApp atau tautan Google Maps.
- Mode simulasi dengan empat skenario (cerah biasa, siang terik, angin kencang, hujan lebat) untuk mencoba tampilan peringatan tanpa menunggu cuaca ekstrem sungguhan.

## Cara menjalankan

Kamu butuh Python 3.10 atau lebih baru dan koneksi internet.

```bash
git clone https://github.com/Pahriyann/Iklim-SIaga.git
cd Iklim-SIaga
pip install flet
python Iklim_Siaga.py
```

Di Windows, aplikasi terbuka di browser supaya peta Windy bisa dibuka di tab terpisah. Di sistem lain, aplikasi terbuka sebagai jendela sendiri.

Untuk GPS bawaan perangkat, pasang juga paketnya:

```bash
pip install flet-geolocator
```

Paket ini opsional. Tanpa paket ini, aplikasi tetap jalan memakai lokasi dari alamat IP.

## Mengaktifkan tombol WhatsApp darurat

Tombol WhatsApp di kontak darurat hanya muncul kalau nomornya diisi. Nomor 112, 115, dan 117 belum punya nomor WhatsApp di dalam kode. Untuk menambahkannya, buka `Iklim_Siaga.py`, cari `KONTAK_DARURAT`, lalu isi `wa` dengan nomor internasional tanpa tanda plus, misalnya `"628123456789"`.

Isi hanya dengan nomor yang sudah kamu pastikan milik instansinya, misalnya BPBD atau kantor Basarnas di daerahmu.

## Sumber data

| Data | Sumber |
| --- | --- |
| Cuaca dan prakiraan | Open-Meteo Weather API |
| Kualitas udara | Open-Meteo Air Quality API |
| Pencarian lokasi | Open-Meteo Geocoding API |
| Nama tempat dari koordinat | OpenStreetMap Nominatim |
| Perkiraan lokasi dari IP | ipapi.co |
| Gambar peta | Esri ArcGIS |
| Peta atmosfer | Windy.com |

Ambang peringatan mengacu pada beberapa standar. Indeks UV memakai acuan WHO, kecepatan angin memakai skala Beaufort, intensitas hujan memakai klasifikasi BMKG, dan polusi udara memakai US AQI.

## Batasan

- Aplikasi ini memakai data prakiraan model cuaca, bukan peringatan resmi pemerintah. Untuk keputusan penting seperti melaut, cek juga BMKG di bmkg.go.id.
- Saat internet mati, aplikasi menampilkan data terakhir yang berhasil diambil dan menandainya OFFLINE.
- Data kualitas udara kadang tidak tersedia untuk lokasi tertentu. Aplikasi mengosongkan nilainya dan tidak menebak.

## Rencana pengembangan

- Versi Android dan iOS berdasarkan rancangan UI/UX yang sudah dibuat.
- Notifikasi peringatan dini saat tingkat bahaya naik.

## Tim

- Gabriel Zahran
- Tabi 'Ul Mujtaba
- Muhammad Aldo Feriansyah
- Fachrian Rizkyansyah Putra

Universitas Islam Indonesia
Prodi Informatika
