# Prompt NotebookLM: Manual Book Penggunaan SPEDI

## Cara Menggunakan Prompt Ini

Unggah sumber proyek berikut ke NotebookLM sebelum menjalankan prompt:

- `README.md`
- `lib/main.dart`
- `lib/controller_page.dart`
- `lib/grid_control_page.dart`
- `lib/services/app_connection_service.dart`
- `lib/services/database_telemetry_service.dart`
- `lib/services/mqtt_device_service.dart`
- `lib/services/route_service.dart`
- `firmware/spedi_boat_v15_cargo.ino`
- Gambar antarmuka, foto alat, atau diagram pada folder `panduan route` bila diperlukan

Setelah semua sumber tersedia, kirim seluruh prompt di bawah ini ke NotebookLM.

---

## Prompt Utama

Anda adalah technical writer profesional. Berdasarkan seluruh sumber SPEDI yang saya unggah, buat sebuah **manual book cara menggunakan proyek SPEDI** dalam Bahasa Indonesia yang jelas, sistematis, dan mudah dipahami oleh operator baru.

### Konteks dan Batasan Penting

- SPEDI adalah proyek kapal kendali jarak jauh dan navigasi waypoint. Kata **`cargo` hanya penamaan internal pada nama file dan komentar firmware**, bukan fungsi dan bukan identitas kapal sebenarnya.
- Jangan menyebut SPEDI sebagai kapal kargo, kapal pengangkut barang, atau menyatakan bahwa proyek ini digunakan untuk membawa muatan.
- Manual hanya membahas **cara menggunakan sistem yang sudah terpasang dan siap digunakan**.
- Jangan membuat tutorial pemrograman, instalasi Flutter, flashing firmware, wiring, konfigurasi pin, konfigurasi server, arsitektur backend, atau penjelasan kode secara mendalam.
- Jangan menampilkan alamat server, kredensial login, password Wi-Fi, kredensial MQTT, token, device ID, atau informasi rahasia lain dari source code.
- Gunakan istilah yang terlihat pada aplikasi secara konsisten, seperti `MANUAL`, `GRID`, `THROTTLE`, `STEERING`, `EXECUTE`, `STOP`, `UNDO`, `RESET`, `RTH`, `READY`, `WAIT ACK`, `NAVIGATING`, `AVOIDING`, `DB OFFLINE`, dan `NO FIX`.
- Semua langkah dan pernyataan teknis harus bersumber dari file yang diunggah. Jika suatu hal tidak dapat dipastikan dari sumber, tulis sebagai catatan yang perlu dikonfirmasi, bukan sebagai fakta.

### Fakta Operasional yang Harus Digunakan

Gunakan fakta berikut sebagai panduan utama dan cocokkan kembali dengan sumber:

1. Aplikasi bekerja dalam orientasi landscape dan langsung masuk ke halaman `MANUAL`.
2. Saat aplikasi dibuka, sistem mencoba menghubungkan backend, session perangkat, WebSocket, MQTT, dan database telemetri secara otomatis.
3. Titik indikator koneksi berwarna hijau menandakan WebSocket terhubung, sedangkan merah menandakan belum terhubung.
4. Mode `MANUAL` menggunakan dua joystick:
   - `THROTTLE`: ke atas untuk maju dan ke bawah untuk mundur.
   - `STEERING`: ke kiri atau kanan untuk mengarahkan kapal.
   - Joystick kembali ke nilai nol saat dilepas.
5. Mengirim input joystick ketika rute otomatis atau RTH berjalan akan membatalkan navigasi otomatis dan memindahkan firmware ke mode manual.
6. Obstacle avoidance firmware digunakan saat navigasi otomatis, tetapi **tidak digunakan pada kontrol joystick manual**. Dalam mode manual, operator wajib menghindari rintangan sendiri.
7. Tombol ikon rumah berwarna oranye mengirim perintah `RTH` atau Return to Home.
8. RTH hanya dapat bekerja jika titik home sudah tersedia. Home disimpan saat rute GRID dimulai, dan tombol `RESET` pada GRID meminta home dipindahkan ke posisi kapal saat ini jika posisi GPS valid.
9. Tombol merah di header digunakan sebagai penghentian darurat dari aplikasi:
   - Pada halaman MANUAL, tombol mengirim throttle dan steering nol serta menghapus state rute aplikasi.
   - Pada halaman GRID, tombol menghentikan rute aktif.
   - Jangan menyatakan tombol aplikasi sebagai pemutus daya fisik.
10. Mode `GRID` digunakan untuk membuat rute dengan mengetuk peta. Urutan titik yang diketuk menjadi urutan waypoint.
11. `EXECUTE` hanya dapat digunakan jika:
    - Minimal ada 2 waypoint.
    - Database telemetri aktif.
    - GPS sudah fix.
    - Koordinat kapal sudah valid.
12. Ketika `EXECUTE` ditekan, aplikasi membuat dan memulai rute melalui backend, lalu menunggu konfirmasi firmware. Status dapat menampilkan `WAIT ACK`, lalu `NAVIGATING`.
13. Arti tombol pada GRID:
    - `EXECUTE`: mengirim dan menjalankan rute.
    - `STOP`: menghentikan rute aktif.
    - `UNDO`: menghapus waypoint terakhir sebelum rute dijalankan.
    - `RESET`: menghapus semua waypoint dan meminta pembaruan titik home ke posisi kapal sekarang.
14. Firmware menolak rute jika GPS belum lock, format waypoint salah, waypoint kurang dari 2, atau koordinat tidak valid.
15. Saat rute otomatis berjalan, firmware bergerak menuju waypoint secara berurutan, memperlambat atau mengarahkan kapal untuk menghindari rintangan, lalu berhenti setelah seluruh rute selesai.
16. Jika Wi-Fi hilang lebih dari sekitar 5 detik:
    - Saat mode otomatis, firmware mencoba menjalankan RTH jika home tersedia.
    - Pada mode selain RTH dengan motor bergerak, firmware menghentikan motor.
17. Jika perintah joystick tidak diterima sekitar 4 detik saat mode manual, target kecepatan kembali ke nol.
18. Firmware mengirim telemetri secara berkala dan aplikasi membaca telemetri database kira-kira setiap 2 detik.
19. Telemetri yang dapat tampil meliputi posisi GPS, speed, heading/bearing, jumlah satelit, kualitas GPS, HDOP, jarak obstacle kiri dan kanan, mode perangkat, progres waypoint, status autopilot/RTH, Wi-Fi/RSSI, dan status IMU/fusion. Jelaskan hanya indikator yang benar-benar terlihat atau didukung sumber.
20. Kualitas GPS:
    - `NO FIX`, `MENCARI SATELIT`, atau menunggu fix berarti GRID belum siap dijalankan.
    - Kualitas GPS yang cukup atau baik diperlukan sebelum menjalankan rute.
    - Firmware menggunakan minimal 4 satelit dan HDOP yang dapat diterima untuk memperoleh lock.
21. Event rute yang dapat muncul antara lain rute dimulai, waypoint tercapai, rute selesai, rute ditolak, rute dihentikan, RTH dimulai, RTH selesai, dan reset home.

### Struktur Manual Book yang Wajib Dibuat

Buat manual book dengan urutan berikut:

1. **Halaman Judul**
   - Judul: `MANUAL BOOK PENGGUNAAN SPEDI`
   - Subjudul singkat yang menjelaskan kontrol manual dan navigasi waypoint.
   - Tempat untuk versi dokumen dan tanggal.

2. **Tentang SPEDI**
   - Tujuan sistem secara singkat.
   - Dua mode utama: `MANUAL` dan `GRID`.
   - Penjelasan bahwa aplikasi, koneksi jaringan, firmware, GPS, dan aktuator bekerja sebagai satu sistem.

3. **Keselamatan Pengoperasian**
   - Checklist keselamatan sebelum menyalakan sistem.
   - Larangan berada dekat baling-baling atau bagian bergerak.
   - Anjuran pengujian awal di area terbuka, aman, dan dalam jangkauan operator.
   - Penjelasan bahwa obstacle avoidance bukan pengganti pengawasan operator.
   - Penjelasan bahwa tombol berhenti pada aplikasi bukan pemutus daya fisik.

4. **Persiapan Sebelum Digunakan**
   - Pastikan perangkat mendapat daya dan komponen terpasang aman.
   - Pastikan perangkat dapat terhubung ke jaringan.
   - Letakkan kapal di area terbuka agar GPS dapat memperoleh fix.
   - Buka aplikasi dalam posisi landscape.
   - Tunggu koneksi, database telemetri, dan GPS siap.
   - Berikan checklist kondisi siap operasi yang mudah dicentang.

5. **Mengenal Tampilan Aplikasi**
   - Jelaskan header, tombol `MANUAL`, `GRID`, ikon rumah/RTH, tombol merah penghentian, indikator koneksi, dan indikator GPS.
   - Jelaskan panel telemetri dan arti status penting.
   - Buat tabel: `Indikator`, `Arti`, `Tindakan Operator`.

6. **Cara Menggunakan Mode MANUAL**
   - Langkah masuk ke mode MANUAL.
   - Cara menggunakan `THROTTLE`.
   - Cara menggunakan `STEERING`.
   - Cara berhenti normal dengan melepas joystick.
   - Cara menggunakan tombol merah ketika perlu berhenti segera.
   - Peringatan bahwa obstacle avoidance otomatis tidak aktif pada joystick manual.
   - Buat satu contoh skenario pengoperasian manual yang singkat.

7. **Cara Menggunakan Mode GRID**
   - Pastikan database telemetri online, GPS fix, dan posisi valid.
   - Masuk ke `GRID`.
   - Ketuk peta untuk membuat minimal 2 waypoint.
   - Periksa urutan waypoint.
   - Gunakan `UNDO` untuk membatalkan titik terakhir atau `RESET` untuk menghapus semuanya.
   - Tekan `EXECUTE`.
   - Tunggu `WAIT ACK`, lalu pastikan status berubah menjadi navigasi aktif.
   - Pantau progres waypoint, jarak, obstacle, GPS, dan status rute.
   - Jelaskan cara menghentikan rute dengan `STOP`.
   - Jelaskan bahwa kontrol joystick manual dapat membatalkan rute otomatis.

8. **Cara Menggunakan RTH**
   - Jelaskan fungsi RTH.
   - Jelaskan syarat home harus tersedia.
   - Jelaskan kapan home dibuat atau diperbarui.
   - Langkah mengaktifkan RTH melalui ikon rumah.
   - Cara memantau status hingga kapal mencapai home dan berhenti.
   - Tindakan jika muncul pesan bahwa home belum tersedia.

9. **Arti Status dan Notifikasi**
   - Buat tabel status seperti `READY`, `WAIT ACK`, `NAVIGATING`, `AVOIDING`, `RTH`, `MANUAL`, `DB OFFLINE`, `NO FIX`, dan pesan route reject.
   - Untuk setiap status, jelaskan arti dan tindakan operator.

10. **Penghentian dan Kondisi Darurat**
    - Bedakan berhenti normal, `STOP` rute, tombol merah aplikasi, timeout joystick, dan failsafe kehilangan Wi-Fi.
    - Jelaskan tindakan operator setelah kapal berhenti.
    - Jangan mengklaim ada fungsi pemutus daya fisik di aplikasi.

11. **Troubleshooting Pengguna**
    Buat tabel `Masalah`, `Kemungkinan Penyebab`, dan `Tindakan`, minimal untuk:
    - Indikator koneksi merah.
    - `DB OFFLINE`.
    - GPS belum fix atau masih mencari satelit.
    - `EXECUTE` tidak aktif.
    - Route tidak dikonfirmasi firmware.
    - Route ditolak karena GPS belum lock.
    - RTH gagal karena home belum tersedia.
    - Telemetri tidak berubah.
    - Kapal berhenti setelah joystick tidak digunakan.
    - Kapal menjalankan RTH atau berhenti setelah Wi-Fi terputus.

12. **Checklist Setelah Penggunaan**
    - Pastikan kapal sudah berhenti.
    - Hentikan rute atau mode aktif.
    - Matikan daya perangkat dengan prosedur fisik yang berlaku.
    - Periksa kondisi perangkat sebelum disimpan.

13. **Panduan Cepat Satu Halaman**
    - Ringkas langkah penggunaan MANUAL.
    - Ringkas langkah penggunaan GRID.
    - Ringkas penggunaan RTH dan penghentian.
    - Format sebagai checklist yang dapat dicetak.

### Gaya Penulisan dan Format Keluaran

- Gunakan Bahasa Indonesia formal yang tetap mudah dipahami operator nonteknis.
- Gunakan kalimat instruksi langsung dan langkah bernomor.
- Gunakan tabel untuk indikator, status, dan troubleshooting.
- Gunakan kotak `PERINGATAN`, `PENTING`, dan `CATATAN` pada bagian yang relevan.
- Berikan placeholder gambar seperti:
  - `[Sisipkan gambar: Tampilan halaman MANUAL dan penanda tombol]`
  - `[Sisipkan gambar: Tampilan halaman GRID dan penanda tombol]`
- Setiap placeholder gambar harus disertai keterangan bagian yang perlu diberi nomor atau panah.
- Jangan membahas kata `cargo` dalam isi manual. Informasi bahwa kata tersebut hanya nama file digunakan sebagai aturan penulisan, bukan untuk ditampilkan kepada pembaca.
- Jangan mengarang tombol, fitur, sensor, indikator, atau prosedur yang tidak didukung oleh sumber.
- Hasil akhir harus siap dipindahkan ke dokumen Word atau PDF sebagai manual book pengguna.
- Pada bagian akhir, tambahkan daftar singkat **"Hal yang Perlu Dikonfirmasi Sebelum Publikasi"** hanya untuk fakta yang tidak dapat dipastikan dari sumber.

Sekarang buat manual book lengkap sesuai ketentuan tersebut.
