# MANUAL BOOK PENGGUNAAN SPEDI

**Sistem Kendali Manual dan Navigasi Waypoint Kapal**

| Informasi | Keterangan |
|---|---|
| Nama proyek | SPEDI |
| Jenis dokumen | Manual penggunaan operator |
| Versi dokumen | 1.0 |
| Tanggal | 11 Juni 2026 |

> **PENTING:** Manual ini menjelaskan cara menggunakan sistem SPEDI yang sudah dirakit, dikonfigurasi, dan siap dioperasikan. Manual ini tidak membahas pemasangan kabel, pemrograman, flashing firmware, atau konfigurasi server.

---

## 1. Tentang SPEDI

SPEDI adalah sistem kapal kendali jarak jauh yang dapat dioperasikan melalui aplikasi dalam dua mode utama:

- **MANUAL:** operator mengatur gerak kapal secara langsung menggunakan joystick `THROTTLE` dan `STEERING`.
- **GRID:** operator membuat rute pada peta, kemudian kapal bergerak otomatis mengikuti urutan waypoint.

Sistem menggunakan aplikasi, koneksi jaringan, GPS, firmware pengendali, motor, servo kemudi, dan sensor jarak sebagai satu kesatuan. Aplikasi juga menampilkan telemetri untuk membantu operator memantau kondisi kapal.

> **Placeholder gambar:** Tambahkan diagram sistem kerja SPEDI yang tidak memuat konfigurasi internal atau istilah profil firmware.

---

## 2. Keselamatan Pengoperasian

> **PERINGATAN:** Jauhkan tangan, pakaian, kabel, dan benda lain dari baling-baling serta bagian mekanis yang bergerak.

Sebelum menggunakan SPEDI:

- Operasikan kapal di area terbuka dan aman.
- Pastikan kapal tetap berada dalam pengawasan operator.
- Lakukan pengujian awal dengan kecepatan rendah.
- Pastikan area di depan kapal tidak dilewati orang.
- Pastikan daya perangkat dan sambungan komponen dalam kondisi aman.
- Jangan hanya mengandalkan obstacle avoidance untuk mencegah tabrakan.
- Siapkan cara untuk mengambil kapal jika koneksi atau kendali gagal.

> **PENTING:** Obstacle avoidance otomatis digunakan saat navigasi otomatis. Pada mode joystick manual, operator bertanggung jawab penuh untuk menghindari rintangan.

> **CATATAN:** Tombol merah pada aplikasi mengirim perintah berhenti melalui sistem komunikasi. Tombol tersebut bukan pemutus daya fisik.

---

## 3. Persiapan Sebelum Digunakan

### 3.1 Checklist Perangkat

- [ ] Kapal dan seluruh komponen terpasang dengan aman.
- [ ] Baling-baling bebas dari benda yang dapat tersangkut.
- [ ] Motor dan servo kemudi siap digunakan.
- [ ] GPS berada di area terbuka.
- [ ] Perangkat SPEDI telah mendapat daya.
- [ ] Perangkat dapat terhubung ke jaringan yang digunakan.
- [ ] Ponsel atau perangkat operator memiliki koneksi internet.

### 3.2 Menunggu Sistem Siap

1. Letakkan kapal di area terbuka agar GPS dapat menerima sinyal satelit.
2. Nyalakan perangkat SPEDI menggunakan prosedur daya fisik yang berlaku.
3. Buka aplikasi SPEDI.
4. Gunakan perangkat dalam posisi **landscape**.
5. Tunggu aplikasi membuka halaman `MANUAL`.
6. Periksa indikator koneksi dan telemetri.
7. Sebelum menggunakan `GRID`, tunggu sampai GPS memperoleh fix dan koordinat kapal tampil valid.

### 3.3 Kondisi Siap Operasi

| Pemeriksaan | Kondisi siap |
|---|---|
| Indikator koneksi | Titik indikator berwarna hijau |
| Database telemetri | Tidak menampilkan `DB OFFLINE` |
| GPS | Tidak menampilkan `NO FIX` atau `MENCARI SATELIT` |
| Posisi kapal | Latitude dan longitude valid |
| Area operasi | Aman dan kapal terlihat oleh operator |

Firmware membutuhkan GPS yang cukup baik untuk mengunci posisi. Secara internal, lock GPS memerlukan sedikitnya 4 satelit dan nilai HDOP yang dapat diterima.

---

## 4. Mengenal Tampilan Aplikasi

> **Placeholder gambar:** Tambahkan tangkapan layar halaman `MANUAL`, lalu beri nomor pada tombol mode, indikator koneksi, ikon RTH, tombol merah, joystick, dan panel telemetri.

### 4.1 Header Aplikasi

Header tersedia pada halaman `MANUAL` dan `GRID`.

| Bagian | Fungsi |
|---|---|
| `MANUAL` | Membuka kontrol joystick manual |
| `GRID` | Membuka peta dan kontrol rute waypoint |
| Titik koneksi | Hijau: WebSocket terhubung. Merah: belum terhubung |
| Ikon rumah oranye | Mengirim perintah Return to Home (`RTH`) |
| Tombol merah | Meminta kapal berhenti melalui aplikasi |
| Informasi GPS | Menampilkan jumlah satelit dan kualitas GPS |
| Mode perangkat | Menampilkan kondisi seperti `IDLE`, `MANUAL`, `AUTO`, atau `RTH` |

### 4.2 Telemetri

Telemetri membantu operator memantau kondisi kapal. Data pada aplikasi diperbarui secara berkala.

| Indikator | Arti | Tindakan operator |
|---|---|---|
| `SPEED` | Kecepatan kapal | Kurangi kecepatan jika area sempit |
| `HEADING` / bearing | Arah gerak kapal | Pastikan arah sesuai tujuan |
| `LAT` dan `LNG` | Koordinat kapal | Pastikan nilainya valid sebelum GRID |
| `SAT` | Jumlah satelit GPS | Tunggu jika jumlah belum memadai |
| `HDOP` | Tingkat ketelitian GPS | Nilai lebih kecil umumnya lebih baik |
| `OBS-L` dan `OBS-R` | Jarak rintangan kiri dan kanan | Hentikan atau arahkan kapal menjauh |
| `WIFI` | Status koneksi jaringan perangkat | Periksa jaringan jika `OFF` |
| `RSSI` | Kekuatan sinyal jaringan | Hindari operasi jauh saat sinyal lemah |
| `IMU` | Status pengolahan arah/sensor | Pantau jika status belum stabil |
| `WP` | Progres waypoint | Pantau selama rute berjalan |

Warna jarak obstacle pada tampilan manual:

- Merah: jarak kurang dari sekitar 35 cm.
- Oranye: jarak sekitar 35 sampai 80 cm.
- Warna netral: rintangan lebih jauh.

> **CATATAN:** Warna tampilan merupakan bantuan visual. Firmware navigasi otomatis dapat mulai menyesuaikan gerak pada jarak yang lebih jauh.

---

## 5. Menggunakan Mode MANUAL

Mode `MANUAL` digunakan saat operator ingin mengendalikan kapal secara langsung.

### 5.1 Fungsi Joystick

- `THROTTLE` ke atas: kapal bergerak maju.
- `THROTTLE` ke bawah: kapal bergerak mundur.
- `STEERING` ke kiri: kapal diarahkan ke kiri.
- `STEERING` ke kanan: kapal diarahkan ke kanan.
- Saat joystick dilepas, nilainya kembali ke nol.

### 5.2 Langkah Pengoperasian

1. Buka aplikasi dan pilih `MANUAL`.
2. Pastikan indikator koneksi dan telemetri tersedia.
3. Pastikan area di sekitar kapal aman.
4. Geser `THROTTLE` sedikit ke atas untuk mulai bergerak maju.
5. Gunakan `STEERING` secara bertahap untuk mengubah arah.
6. Pantau speed, heading, posisi, dan jarak obstacle.
7. Lepaskan joystick untuk mengembalikan perintah ke nol.

> **PERINGATAN:** Obstacle avoidance otomatis tidak digunakan saat kontrol joystick manual. Hentikan atau arahkan kapal sendiri ketika mendekati rintangan.

### 5.3 Berhenti pada Mode MANUAL

Untuk berhenti normal:

1. Lepaskan joystick `THROTTLE`.
2. Lepaskan joystick `STEERING`.
3. Pastikan nilai keduanya kembali ke `0%`.
4. Pantau sampai kapal berhenti.

Untuk meminta berhenti segera:

1. Tekan tombol merah pada header aplikasi.
2. Pastikan muncul notifikasi `EMERGENCY STOP`.
3. Pastikan kapal berhenti sebelum mendekatinya.

Jika firmware tidak menerima perintah joystick selama sekitar 4 detik, target kecepatan akan kembali ke nol sebagai perlindungan tambahan.

### 5.4 Manual Override

Menggerakkan joystick saat rute otomatis atau RTH sedang aktif akan:

1. Membatalkan navigasi otomatis pada firmware.
2. Menghapus waypoint aktif pada firmware.
3. Memindahkan kapal ke mode manual.

Gunakan manual override hanya ketika operator siap mengambil alih kendali penuh.

---

## 6. Menggunakan Mode GRID

Mode `GRID` digunakan untuk membuat rute otomatis dengan waypoint pada peta.

> **Placeholder gambar:** Tambahkan tangkapan layar halaman `GRID`, lalu beri nomor pada peta, waypoint, `EXECUTE`, `STOP`, `UNDO`, `RESET`, status GPS, dan status navigasi.

### 6.1 Syarat Menjalankan Rute

Tombol `EXECUTE` hanya dapat digunakan jika:

- Sedikitnya 2 waypoint telah dibuat.
- Database telemetri aktif.
- GPS telah memperoleh fix.
- Koordinat kapal sudah valid.
- Tidak ada rute yang sedang dijalankan dari aplikasi.

### 6.2 Membuat dan Menjalankan Rute

1. Pilih `GRID` pada header.
2. Pastikan status GPS siap dan posisi kapal tampil pada peta.
3. Ketuk peta untuk menambahkan waypoint.
4. Tambahkan sedikitnya 2 waypoint.
5. Periksa urutan waypoint pada peta.
6. Tekan `UNDO` jika ingin menghapus waypoint terakhir.
7. Tekan `EXECUTE` untuk mengirim rute.
8. Tunggu status `WAIT ACK`.
9. Pastikan firmware mengonfirmasi rute dan status berubah menjadi `NAVIGATING`.
10. Pantau progres waypoint, jarak tujuan, GPS, obstacle, dan mode perangkat.

Ketika rute dimulai, posisi kapal saat itu disimpan sebagai titik home. Kapal kemudian bergerak menuju waypoint sesuai urutan yang dibuat.

### 6.3 Tombol Kontrol GRID

| Tombol | Fungsi |
|---|---|
| `EXECUTE` | Membuat, mengirim, dan menjalankan rute |
| `STOP` | Menghentikan rute aktif |
| `UNDO` | Menghapus waypoint terakhir sebelum eksekusi |
| `RESET` | Menghapus semua waypoint dan meminta home dipindahkan ke posisi kapal saat ini |

> **PENTING:** Gunakan `RESET` hanya ketika posisi kapal saat ini memang ingin dijadikan titik home baru.

### 6.4 Saat Rute Berjalan

Firmware akan:

1. Memvalidasi GPS dan waypoint.
2. Bergerak menuju waypoint secara berurutan.
3. Menyesuaikan arah dan kecepatan.
4. Menghindari rintangan yang terdeteksi saat navigasi otomatis.
5. Menandai waypoint yang telah tercapai.
6. Berhenti setelah seluruh rute selesai.

Status yang mungkin terlihat:

- `WAIT ACK`: aplikasi menunggu konfirmasi firmware.
- `NAVIGATING`: kapal sedang menuju waypoint.
- `AVOIDING`: kapal sedang melakukan penyesuaian untuk menghindari rintangan.
- `READY`: tidak ada navigasi aktif dan sistem siap.

### 6.5 Menghentikan Rute

1. Tekan `STOP` pada panel GRID, atau gunakan tombol merah pada header.
2. Tunggu sampai status navigasi tidak lagi aktif.
3. Pastikan kapal berhenti sebelum mendekatinya.

---

## 7. Menggunakan Return to Home (RTH)

RTH memerintahkan kapal kembali ke titik home dan berhenti setelah mencapainya.

### 7.1 Syarat RTH

RTH hanya dapat berjalan jika titik home sudah tersedia. Home dapat dibuat ketika:

- Rute GRID mulai dijalankan; atau
- Operator menekan `RESET` pada GRID ketika posisi GPS kapal valid.

### 7.2 Mengaktifkan RTH

1. Pastikan kapal memiliki titik home.
2. Tekan ikon rumah berwarna oranye pada header.
3. Pastikan notifikasi pengiriman RTH muncul.
4. Pantau status `RTH` atau `RETURN HOME`.
5. Pantau posisi dan jarak kapal sampai kapal mencapai home.
6. Pastikan kapal berhenti setelah RTH selesai.

Jika home belum tersedia, firmware menolak RTH dan kapal berhenti. Buat home menggunakan rute GRID atau `RESET` pada posisi GPS yang valid sebelum mencoba kembali.

### 7.3 RTH Saat Koneksi Hilang

Jika Wi-Fi perangkat hilang lebih dari sekitar 5 detik saat mode otomatis, firmware mencoba menjalankan RTH apabila home tersedia. Jika perangkat bergerak pada mode lain, firmware menghentikan motor.

> **PERINGATAN:** Failsafe dan RTH adalah perlindungan tambahan, bukan pengganti pengawasan operator atau prosedur pengambilan kapal.

---

## 8. Arti Status dan Notifikasi

| Status atau pesan | Arti | Tindakan operator |
|---|---|---|
| `READY` | Sistem siap dan tidak menjalankan rute | Rute dapat dipersiapkan |
| `MANUAL` | Firmware menerima kontrol joystick | Operator mengendalikan kapal langsung |
| `WAIT ACK` | Menunggu konfirmasi rute dari firmware | Tunggu dan periksa koneksi jika terlalu lama |
| `NAVIGATING` | Kapal mengikuti waypoint | Pantau kapal dan telemetri |
| `AVOIDING` | Navigasi otomatis sedang menghindari rintangan | Awasi area dan siap menghentikan kapal |
| `RTH` / `RETURN HOME` | Kapal kembali ke titik home | Pantau sampai kapal berhenti |
| `DB OFFLINE` | Telemetri database tidak tersedia | Periksa internet dan koneksi layanan |
| `NO FIX` / `MENCARI SATELIT` | GPS belum siap | Letakkan kapal di area terbuka dan tunggu |
| `GPS TERDETEKSI, MENUNGGU FIX` | Satelit terlihat tetapi posisi belum siap | Tunggu kualitas GPS membaik |
| `Route tidak dikonfirmasi Arduino` | Tidak ada konfirmasi firmware dalam waktu tunggu | Periksa MQTT, perangkat, dan GPS |
| `Route ditolak: GPS firmware belum lock` | GPS firmware belum siap | Tunggu GPS lock lalu kirim ulang |
| `Route ditolak: minimal 2 waypoint` | Waypoint belum cukup | Tambahkan waypoint |
| `Route ditolak: koordinat waypoint tidak valid` | Ada titik yang tidak valid | Reset atau perbaiki waypoint |
| `RTH gagal: titik awal belum tersedia` | Home belum tersimpan | Buat atau reset home saat GPS valid |
| `Rute selesai` | Semua waypoint telah tercapai | Pastikan kapal berhenti |

---

## 9. Penghentian dan Kondisi Darurat

### 9.1 Perbedaan Jenis Penghentian

| Jenis | Cara | Hasil |
|---|---|---|
| Berhenti normal manual | Lepaskan joystick | Perintah throttle dan steering kembali nol |
| `STOP` GRID | Tekan `STOP` | Rute aktif dihentikan |
| Tombol merah aplikasi | Tekan tombol merah di header | Aplikasi meminta sistem berhenti |
| Timeout joystick | Tidak ada perintah sekitar 4 detik | Target kecepatan firmware kembali nol |
| Failsafe Wi-Fi | Wi-Fi perangkat hilang sekitar 5 detik | RTH saat mode otomatis atau motor dihentikan |
| Pemutusan daya fisik | Mengikuti prosedur perangkat | Mematikan daya perangkat secara fisik |

### 9.2 Tindakan Darurat

1. Tekan tombol merah pada aplikasi.
2. Jauhkan orang dari jalur kapal.
3. Pantau telemetri dan pastikan kapal berhenti.
4. Jika kendali aplikasi tidak bekerja, lakukan prosedur pengambilan kapal yang telah disiapkan.
5. Putuskan daya fisik hanya setelah aman untuk mendekati kapal.

---

## 10. Troubleshooting Pengguna

| Masalah | Kemungkinan penyebab | Tindakan |
|---|---|---|
| Indikator koneksi merah | WebSocket atau internet belum terhubung | Periksa internet, tunggu reconnect otomatis, lalu buka ulang aplikasi bila perlu |
| `DB OFFLINE` | Database telemetri tidak dapat dijangkau | Periksa internet dan tunggu layanan terhubung kembali |
| GPS belum fix | Kapal berada di area tertutup atau sinyal belum cukup | Pindahkan ke area terbuka dan tunggu |
| `EXECUTE` tidak aktif | Waypoint kurang dari 2, DB offline, GPS belum fix, atau posisi belum valid | Penuhi seluruh syarat GRID |
| Rute tetap `WAIT ACK` | Firmware belum mengonfirmasi rute | Periksa koneksi perangkat, MQTT, dan status GPS |
| Route ditolak karena GPS belum lock | Kualitas GPS firmware belum cukup | Tunggu sampai GPS siap lalu kirim ulang |
| RTH gagal | Home belum tersedia atau MQTT belum terhubung | Pastikan koneksi aktif dan buat home saat GPS valid |
| Telemetri tidak berubah | Perangkat, jaringan, MQTT, atau backend bermasalah | Hentikan operasi dan periksa koneksi |
| Kapal berhenti setelah joystick tidak digunakan | Timeout joystick bekerja | Gerakkan joystick kembali hanya setelah area aman |
| Kapal menjalankan RTH setelah Wi-Fi terputus | Failsafe otomatis aktif saat mode auto | Pantau jalur kembali dan siapkan pengambilan kapal |
| Kapal berhenti setelah Wi-Fi terputus | Failsafe menghentikan motor | Pulihkan koneksi atau ambil kapal dengan aman |
| Rute otomatis batal setelah joystick digerakkan | Manual override aktif | Buat dan jalankan ulang rute jika diperlukan |

---

## 11. Checklist Setelah Penggunaan

- [ ] Pastikan kapal sudah berhenti.
- [ ] Hentikan rute atau RTH yang masih aktif.
- [ ] Pastikan throttle dan steering bernilai nol.
- [ ] Ambil kapal hanya setelah baling-baling berhenti.
- [ ] Matikan daya menggunakan prosedur fisik yang berlaku.
- [ ] Periksa kondisi motor, servo, GPS, sensor, kabel, dan badan kapal.
- [ ] Bersihkan dan simpan perangkat di tempat aman.

---

## 12. Panduan Cepat Satu Halaman

### Sebelum Mulai

- [ ] Perangkat aman dan mendapat daya.
- [ ] Area operasi aman.
- [ ] Aplikasi terbuka dalam posisi landscape.
- [ ] Indikator koneksi hijau.
- [ ] Telemetri aktif.
- [ ] GPS fix dan koordinat valid untuk menggunakan GRID.

### Mode MANUAL

1. Pilih `MANUAL`.
2. Geser `THROTTLE` untuk maju atau mundur.
3. Geser `STEERING` untuk mengubah arah.
4. Pantau obstacle dan telemetri.
5. Lepaskan joystick untuk berhenti normal.
6. Tekan tombol merah jika perlu meminta berhenti segera.

> Obstacle avoidance otomatis tidak aktif pada joystick manual.

### Mode GRID

1. Pilih `GRID`.
2. Pastikan GPS fix dan database telemetri aktif.
3. Ketuk peta untuk membuat minimal 2 waypoint.
4. Gunakan `UNDO` jika perlu.
5. Tekan `EXECUTE`.
6. Tunggu `WAIT ACK`, lalu pantau `NAVIGATING`.
7. Tekan `STOP` untuk menghentikan rute.

### RTH

1. Pastikan home sudah tersedia.
2. Tekan ikon rumah oranye.
3. Pantau status `RTH`.
4. Pastikan kapal berhenti setelah mencapai home.

### Darurat

1. Tekan tombol merah aplikasi.
2. Jauhkan orang dari kapal.
3. Pastikan kapal berhenti.
4. Gunakan prosedur pengambilan kapal jika koneksi gagal.

---

## 13. Hal yang Perlu Dikonfirmasi Sebelum Publikasi

- Prosedur fisik resmi untuk menyalakan dan mematikan daya perangkat.
- Batas area operasi yang telah diuji secara aman.
- Foto final tampilan halaman `MANUAL` dan `GRID` untuk diberi penanda tombol.
- Nomor kontak operator atau teknisi penanggung jawab.
