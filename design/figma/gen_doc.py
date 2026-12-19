from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)

def sf(run, size=12, bold=False, italic=False):
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic

def ah(text, level=1):
    p = doc.add_paragraph()
    r = p.add_run(text)
    if level == 0:
        sf(r, 16, True); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif level == 1: sf(r, 16, True)
    elif level == 2: sf(r, 14, True)
    elif level == 3: sf(r, 12, True)
    return p

def ap(text, sz=12, bold=False, italic=False):
    p = doc.add_paragraph(); r = p.add_run(text); sf(r, sz, bold, italic); return p

def ab(text):
    p = doc.add_paragraph(style='List Bullet'); p.clear(); r = p.add_run(text); sf(r); return p

def abb(label, text):
    p = doc.add_paragraph(style='List Bullet'); p.clear()
    r1 = p.add_run(label); sf(r1, 12, True)
    r2 = p.add_run(text); sf(r2); return p

ah('DOKUMENTASI DESAIN FIGMA', 0)
ah('Aplikasi SPEDI RC Controller', 0)
ap('')
ap('Dokumen ini menjelaskan elemen desain Figma dari file spedi-manual-control.svg dan spedi-grid-control.svg. Seluruh desain untuk Android landscape ukuran canvas 917x412 px.', 12, italic=False)

ah('1. Design Tokens')
ap('Warna utama fondasi desain antarmuka SPEDI:')
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, txt in enumerate(['Token', 'Warna', 'Penggunaan']):
    table.rows[0].cells[i].text = ''
    r = table.rows[0].cells[i].paragraphs[0].add_run(txt); sf(r, 11, True)

for t in [
    ('Background', '#020617', 'Latar belakang & gradien dark'),
    ('Surface', '#0F172A', 'Panel, container, card'),
    ('Border', '#164E63', 'Garis tepi panel non-aktif'),
    ('Cyan Primary', '#22D3EE', 'Aksen utama, ikon, teks aktif'),
    ('Cyan Muted', '#67E8F9', 'Teks data & indikator'),
    ('Blue', '#3B82F6', 'Gradient joystick knob'),
    ('Green', '#10B981', 'Status baik, tombol EXECUTE'),
    ('Amber', '#F59E0B', 'Tombol RTH, waypoint akhir'),
    ('Red', '#EF4444', 'Tombol STOP, error, bahaya'),
    ('Text Muted', '#64748B', 'Label & teks non-aktif'),
    ('Cyan Accent', '#06B6D4', 'Border interaktif & panel aktif'),
    ('White', '#E0F2FE', 'Judul & ikon tombol'),
]:
    row = table.add_row()
    for i, txt in enumerate(t):
        row.cells[i].text = ''; r = row.cells[i].paragraphs[0].add_run(txt); sf(r, 11)

ap('')
ah('2. Halaman Manual Control (spedi-manual-control.svg)')
ap('Antarmuka kendali manual. Layout tiga kolom: Throttle (kiri), GPS/Radar (tengah), Steering (kanan).')

ah('2.1 Header', 2)
ap('Tinggi 36px, background hitam 50%, border bawah cyan #06B6D4 30%.')
abb('Ikon Anchor + Logo SPEDI:', 'Stroke #22D3EE, teks SPEDI #E0F2FE letter-spacing 2px.')
abb('Tombol MANUAL:', 'Border #22D3EE 1.5px, background cyan 25%, teks #22D3EE (mode aktif).')
abb('Tombol GRID:', 'Border #164E63 1px, background hitam 30%, teks #67E8F9 50% (non-aktif).')
abb('Indikator Koneksi:', 'Lingkaran 8px #10B981 (hijau) + ikon radio #22D3EE 14px.')
abb('Heading Kapal:', 'Teks "N 0 derajat" #67E8F9 11px.')
abb('Username:', 'Ikon person #22D3EE + teks username #67E8F9.')
abb('Tombol RTH:', 'Background #F59E0B, border #FBBF24 1.5px, radius 6px, ikon home putih.')
abb('Emergency Stop:', 'Background #DC2626, border #EF4444 1.5px, radius 6px, ikon power putih.')

ah('2.2 Throttle Control (Kiri)', 2)
abb('Label THROTTLE:', '#67E8F9 10px weight 600, letter-spacing 1px.')
abb('Joystick Outer Ring:', 'Lingkaran 130px, gradient #0F172A-#1E293B, border #06B6D4 2.5px opacity 40%. Shadow #164E63 blur 15px spread 2px (efek kedalaman).')
abb('Panah Indikator:', 'Atas #22D3EE 16px, bawah #22D3EE opacity 50% 16px.')
abb('Knob (Throttle):', 'Lingkaran 46px gradient #22D3EE-#3B82F6, border #67E8F9 2px. Shadow #06B6D4 blur 10px (neon glow). Ikon waves putih di tengah.')
abb('Indikator Persentase:', 'Nilai throttle monospace #67E8F9 16px bold di bawah joystick.')

ah('2.3 GPS Tracking Panel (Tengah)', 2)
ap('Border #06B6D4, radius 12px, background hitam opacity 40%.')

ah('2.3.1 Title Bar', 3)
abb('Kiri:', 'Ikon map #22D3EE 14px + teks "GPS TRACKING" #22D3EE 11px bold, letter-spacing 1px.')
abb('Kanan:', 'Lingkaran 7px (hijau/kuning/merah) + teks status (contoh: "10 SAT Q3").')

ah('2.3.2 Radar Display', 3)
abb('Grid Latar:', '10x10 garis #06B6D4 opacity 10% - membantu orientasi visual.')
abb('Lingkaran Radar:', '3 lingkaran konsentris stroke #06B6D4, opacity 6% (luar), 14% (tengah), 22% (dalam).')
abb('Ikon Kapal:', 'Ikon navigation #22D3EE 32px, shadow #06B6D4 blur 12px. Berotasi sesuai heading kapal.')
abb('Arc Halangan Kiri/Kanan:', 'Arc melengkung di kiri dan kanan radar. Warna bervariasi: merah #EF4444 (kritis/dekat), orange #F59E0B (warning), cyan #22D3EE (aman/jauh). Ketebalan stroke bertambah saat jarak makin dekat.')
abb('Label Jarak Halangan:', '"L: xxxcm" pojok kiri atas, "R: xxxcm" pojok kanan atas. Background hitam opacity 60%, border sesuai tingkat bahaya, font monospace bold 9px.')

ah('2.3.3 Bar Koordinat', 3)
ap('Background hitam opacity 70%, radius 4px. Dua kolom LAT dan LNG, font monospace #67E8F9 10px.')

ah('2.3.4 Status Bar Telemetri', 3)
ap('8 indikator berjajar. Label #22D3EE 9px weight 600 di atas, value #67E8F9 13px bold monospace di bawah. Indikator:')
ab('SPEED - Kecepatan (km/h)')
ab('HEADING - Arah derajat')
ab('HDOP - Akurasi horizontal GPS')
ab('LAT - Latitude')
ab('LNG - Longitude')
ab('WIFI - Status koneksi (ON/OFF)')
ab('RSSI - Kekuatan sinyal')
ab('IMU - Mode sensor fusion (FUSED/DR/CALIB/INIT)')

ah('2.4 Steering Control (Kanan)', 2)
abb('Label STEERING:', '#67E8F9 10px weight 600, letter-spacing 1px.')
abb('Joystick Outer Ring:', 'Identik dengan throttle: 130px, gradient #0F172A-#1E293B, border #06B6D4 2.5px, shadow #164E63.')
abb('Panah Indikator:', 'Kiri #22D3EE opacity 50% 16px, kanan #22D3EE 16px.')
abb('Knob (Steering):', '46px gradient #22D3EE-#3B82F6, border #67E8F9 2px, shadow cyan. Ikon navigation putih.')
abb('Indikator Persentase:', 'Nilai steering monospace #67E8F9 16px bold.')

ap('')
ah('3. Halaman Grid Control (spedi-grid-control.svg)')
ap('Layout tiga kolom: Route Panel (kiri 180px), Map (tengah), Control Panel (kanan 120px).')

ah('3.1 Header', 2)
abb('Tombol MANUAL:', 'Border #164E63 1px, background hitam 30% (non-aktif).')
abb('Tombol GRID:', 'Border #22D3EE 1.5px, background cyan 25%, teks #22D3EE (mode aktif).')
abb('Device Mode Badge:', 'Badge border warna sesuai mode. Merah=RTH, hijau=auto, kuning=manual, abu=idle. Font 9px bold, letter-spacing 0.5px.')
abb('Ikon GPS + Satelit:', 'Ikon gps_fixed/gps_not_fixed #22D3EE 14px + teks (contoh: "10S Q3").')
abb('Indikator Koneksi:', 'Lingkaran 8px hijau/merah + ikon radio #22D3EE.')

ah('3.2 Route Panel (Kiri)', 2)

ah('3.2.1 Judul Route Planner', 3)
ap('Ikon alt_route #22D3EE 14px + "ROUTE PLANNER" #22D3EE 11px weight 700, letter-spacing 1px.')

ah('3.2.2 Daftar Waypoint', 3)
ap('Container scrollable: background hitam 40%, border #06B6D4 30%, radius 8px. Padding 8px.')
abb('Origin:', 'Ikon radio_button_checked #22D3EE 13px. Label "ORIGIN" #64748B 8px weight 600. Koordinat kapal #67E8F9 monospace 9px. Jika GPS belum siap: teks orange.')
abb('Waypoint Items:', 'Ikon trip_origin #22D3EE 12px atau location_on #F59E0B 12px (terakhir). Koordinat monospace 8px. Ikon close #475569 11px untuk hapus.')

ah('3.2.3 Telemetry Grid', 3)
ap('Container dengan background hitam 40%, border #06B6D4 30%, radius 8px, padding 6px. 3 kolom per baris. Setiap cell: label #64748B 7px weight 600 di atas, value 11px bold monospace di bawah.')
ab('Baris 1: GPS (status), SAT (jumlah satelit), HDOP (akurasi)')
ab('Baris 2: SPD (kecepatan), MTR (motor), WPT (waypoint index/total)')
ab('Baris 3: OBS-L (halangan kiri cm), OBS-R (halangan kanan cm), DIST (jarak waypoint m)')
ab('Baris 4 (saat autopilot): XTE (cross track error), RAD (arrival radius), TMO (timeout detik) + progress bar horizontal')
ab('Baris 5: WiFi (ON/OFF), RSSI (sinyal), IMU (fusion mode)')
ap('Warna value berubah dinamis: hijau=baik, merah=error/kritis, orange=warning, kuning=sedang.')

ah('3.3 Map (Tengah)', 2)

ah('3.3.1 Frame Peta', 3)
ap('Background hitam, border #06B6D4 opacity 50% tebal 2px, border-radius 12px. Sudut terpotong radius 10px.')

ah('3.3.2 Marker Kapal', 3)
ap('Ikon navigation #22D3EE 30px, shadow hitam blur 6px. Berotasi sesuai bearing kapal.')

ah('3.3.3 Waypoint Markers', 3)
ab('Cyan #22D3EE - waypoint belum dicapai, ukuran 30px.')
ab('Hijau #10B981 - target aktif, ukuran 36px, shadow hijau blur 10px.')
ab('Abu-abu #64748B - waypoint sudah dilewati, ukuran 30px.')
ab('Kuning #F59E0B - waypoint tujuan akhir, ukuran 30px.')
ap('Setiap marker memiliki nomor urut putih bold di atasnya.')

ah('3.3.4 Route Lines (Polyline)', 3)
ab('Cyan #22D3EE stroke 2.5-3px - rute yang direncanakan / sisa rute.')
ab('Hijau #10B981 stroke 3.5px - segmen aktif (kapal menuju target).')
ab('Abu-abu #475569 stroke 2px - segmen yang sudah dilewati.')
ab('Merah #EF4444 stroke 4px - rute Return To Home.')

ah('3.3.5 Home Marker', 3)
ap('Ikon home_rounded #F59E0B 28px, shadow hitam blur 6px. Berubah merah #EF4444 saat RTH aktif.')

ah('3.3.6 GPS Info Banner', 3)
ap('Background hitam 75%, border-radius 5px, border sesuai kondisi GPS. Pojok kiri atas peta.')
ab('Baris 1: Ikon GPS + status (contoh: "GPS BAGUS 10sat HDOP:1.2").')
ab('Baris 2: Koordinat lengkap, heading, DR info. Monospace 9px #67E8F9.')

ah('3.3.7 Warning Chips', 3)
ap('Chip peringatan di bawah GPS banner. Background warna 15%, border warna 50%, border-radius 4px. Terdiri dari ikon 11px + teks 9px weight 600.')
ab('MQTT tidak terhubung (merah)')
ab('Menunggu GPS fix (orange)')
ab('Sinyal GPS lemah (orange)')
ab('MOTOR DISABLED emergency stop (merah)')
ab('Koneksi hilang RTH aktif (merah)')
ab('Heading stale navigasi kurang akurat (kuning)')
ab('WebSocket terputus (merah)')

ah('3.3.8 Hint Tap', 3)
ap('Chip hitam 55% di bagian bawah peta. Ikon touch_app #67E8F9 12px + teks "Tap peta untuk set tujuan" #67E8F9 10px. Hanya muncul saat belum ada waypoint.')

ah('3.3.9 Zoom Controls', 3)
ap('Tiga tombol vertikal di kanan atas peta. Background hitam 70%, border #06B6D4 40%, radius 5px. Ikon #22D3EE 16px.')
ab('+ (Ikon add) - Zoom in')
ab('- (Ikon remove) - Zoom out')
ab('Ikon my_location - Center ke posisi kapal')

ah('3.3.10 Obstacle Avoidance Overlay', 3)
ap('Background merah #EF4444 85%, radius 6px, border #FCA5A5 1.5px. Ikon warning + teks "OBSTACLE AVOIDANCE L:xxxcm R:xxxcm". Muncul saat obstacle avoidance aktif.')

ah('3.3.11 OSM Attribution', 3)
ap('Teks (c) OpenStreetMap contributors #FFFFFF 45% 8px. Pojok kiri bawah peta. Wajib sesuai lisensi OSM.')

ah('3.4 Control Panel (Kanan)', 2)
ap('Panel scrollable berisi 4 tombol aksi dan indikator status.')

ah('3.4.1 EXECUTE', 3)
ap('Background hijau #10B981 15%, border #10B981 60% tebal 1.5px, radius 8px. Ikon play_arrow_rounded 20px, teks "EXECUTE" 9px bold. Non-aktif jika waypoint < 2 atau GPS belum siap.')

ah('3.4.2 STOP', 3)
ap('Background merah #EF4444 15%, border #EF4444 60%, radius 8px. Ikon stop_rounded 20px, teks "STOP" 9px bold. Aktif hanya saat eksekusi atau autopilot.')

ah('3.4.3 UNDO', 3)
ap('Background kuning #F59E0B 15%, border #F59E0B 60%, radius 8px. Ikon undo_rounded 20px, teks "UNDO" 9px bold. Aktif jika waypoint tersedia dan tidak eksekusi.')

ah('3.4.4 RESET', 3)
ap('Background cyan #06B6D4 15%, border #06B6D4 60%, radius 8px. Ikon refresh_rounded 20px, teks "RESET" 9px bold. Aktif saat tidak sedang eksekusi.')

ah('3.4.5 Status Indicator', 3)
ap('Container hitam 40%, radius 8px, border warna status 1.5px.')
ab('Lingkaran 7px dengan glow shadow sesuai warna status.')
ab('Label: READY (hijau), EXECUTING (kuning), NAVIGATING (kuning), AVOIDING (merah), RTH (merah), MANUAL (kuning), WAIT ACK (cyan).')
ab('Saat navigasi: teks waypoint aktif (contoh: "WP 2/5") dan jarak (contoh: "45.3m").')
ab('Saat motor disabled: teks "MTR OFF" merah.')

ap('')
ah('4. Cara Kerja Controller')
ap('Berikut alur interaksi pengguna dengan controller dari sisi visual antarmuka:')
ap('')

ah('4.1 Mode Manual Control', 2)
ap('Tombol MANUAL di header menyala cyan (#22D3EE) saat mode ini aktif. Pengguna mengendalikan kapal secara langsung melalui dua joystick:')
ap('')

ah('4.1.1 Mengendalikan Throttle', 3)
abb('Posisi Netral:', 'Knob throttle berada di tengah outer ring. Indikator persentase di bawah knob menunjukkan 0%.')
abb('Dorong ke Atas (Maju):', 'Knob bergerak ke atas mengikuti posisi jari. Outer ring menyala lebih terang. Indikator persentase berubah实时 (misal: 32%, 67%, 100%). Kapal bergerak maju dengan kecepatan proporsional.')
abb('Tarik ke Bawah (Mundur):', 'Knob bergerak ke bawah. Ikon panah bawah menyala (#22D3EE). Persentase menunjukkan nilai negatif (-25%, -50%, -100%). Kapal bergerak mundur.')
abb('Lepaskan:', 'Knob kembali otomatis ke posisi netral. Indikator kembali ke 0%. Kapal berhenti.')
ap('')

ah('4.1.2 Mengendalikan Steering', 3)
abb('Posisi Netral:', 'Knob steering di tengah. Indikator 0%. Kapal bergerak lurus.')
abb('Dorong ke Kanan:', 'Knob bergerak ke kanan. Panah kanan dan tepi outer ring kanan menyala terang. Indikator persentase positif. Kapal berbelok kanan.')
abb('Dorong ke Kiri:', 'Knob bergerak ke kiri. Panah kiri menyala. Indikator negatif. Kapal berbelok kiri.')
abb('Lepaskan:', 'Knob kembali ke netral, kapal kembali lurus.')
ap('')

ah('4.1.3 Membaca Panel GPS Tracking', 3)
abb('Radar:', 'Lingkaran konsentris menunjukkan jarak. Arc halangan kiri/kanan berubah warna sesuai jarak: cyan (>100cm), orange (50-100cm), merah (<50cm). Semakin dekat halangan, arc semakin tebal dan terang.')
abb('Bar Koordinat:', 'Dua baris LAT dan LNG memperbarui实时 mengikuti posisi kapal.')
abb('Telemetri:', '8 indikator (SPEED, HEADING, HDOP, LAT, LNG, WIFI, RSSI, IMU) menampilkan data实时. Nilai yang berubah diberi efek visual agar mudah terlihat.')
ap('')

ah('4.1.4 Menggunakan Tombol Keselamatan', 3)
abb('RTH (Return To Home):', 'Tombol kuning (#F59E0B) di header. Saat ditekan, tombol berubah lebih terang dengan shadow effect. Kapal otomatis kembali ke titik awal. Di layar, muncul indikasi visual rute RTH.')
abb('Emergency Stop:', 'Tombol merah (#DC2626) di header. Saat ditekan, motor langsung mati. Indikator di panel menampilkan "MTR OFF" merah. Tombol memberikan efek pressed visual.')
ap('')

ah('4.2 Mode Grid Control', 2)
ap('Tekan tombol GRID di header. Tombol berubah menjadi aktif (cyan background 25%). Tampilan berganti ke layout tiga kolom: Route Panel, Map, Control Panel.')
ap('')

ah('4.2.1 Membuat Rute (Waypoint)', 3)
abb('Langkah 1:', 'Tap lokasi di peta. Muncul marker baru dengan ikon trip_origin cyan (#22D3EE) dan nomor urut. Waypoint tersebut muncul di Route Panel kiri dengan koordinatnya.')
abb('Langkah 2:', 'Tap lokasi berikutnya di peta. Marker baru terhubung dengan garis polyline cyan ke marker sebelumnya. Daftar waypoint di Route Panel bertambah.')
abb('Langkah 3:', 'Ulangi hingga semua waypoint yang diinginkan terpasang. Waypoint terakhir otomatis berwarna kuning (#F59E0B).')
abb('Menghapus Waypoint:', 'Klik ikon close (x) di samping waypoint di Route Panel. Marker dan garis rute yang terhubung langsung hilang dari peta.')
abb('Hint Tap:', 'Jika belum ada waypoint sama sekali, muncul chip "Tap peta untuk set tujuan" di bagian bawah peta sebagai panduan.')
ap('')

ah('4.2.2 Mengeksekusi Rute', 3)
abb('Persiapan:', 'Pastikan GPS sudah fix (indikator hijau). Minimal 2 waypoint terpasang.')
abb('Tekan EXECUTE:', 'Tombol hijau (#10B981) di Control Panel kanan. Saat ditekan, tombol memberikan efek visual pressed. Kapal mulai bergerak menuju waypoint pertama.')
abb('Saat Eksekusi Berjalan:', 'Panel Status Indicator berubah menjadi warna kuning dengan label "NAVIGATING". Waypoint aktif di peta berubah ukuran lebih besar (36px) dengan shadow hijau glow. Polyline segmen aktif berwarna hijau (#10B981) lebih tebal. Di Route Panel, waypoint yang sudah dilewati berubah abu-abu.')
abb('Progress:', 'Indikator di Control Panel menampilkan "WP 2/5" dan jarak ke waypoint aktif (contoh: "45.3m"). Waypoint yang sudah dilewati di peta berubah abu-abu (#64748B).')
ap('')

ah('4.2.3 Mengontrol Eksekusi', 3)
abb('STOP:', 'Tombol merah (#EF4444) di Control Panel. Aktif hanya saat eksekusi berjalan. Saat ditekan, kapal berhenti di posisi sekarang. Status berubah ke "READY" hijau.')
abb('UNDO:', 'Tombol kuning (#F59E0B) di Control Panel. Menghapus waypoint terakhir yang ditambahkan (sebelum eksekusi). Marker dan garis rutenya langsung hilang.')
abb('RESET:', 'Tombol cyan (#06B6D4) di Control Panel. Menghapus semua waypoint sekaligus. Peta kembali kosong, Route Panel kembali ke state awal.')
ap('')

ah('4.2.4 Membaca Informasi di Peta', 3)
abb('Marker Kapal:', 'Ikon navigation cyan (#22D3EE) berotasi mengikuti arah hadap kapal secara实时.')
abb('Route Lines:', 'Polyline cyan (#22D3EE) untuk rute tersisa, hijau (#10B981) untuk segmen aktif, abu-abu (#475569) untuk segmen yang sudah dilewati.')
abb('GPS Info Banner:', 'Pojok kiri atas peta menampilkan status GPS, jumlah satelit, HDOP, dan koordinat lengkap. Border banner berubah warna sesuai kualitas GPS (hijau=baik, orange=sedang, merah=buruk).')
abb('Warning Chips:', 'Chip peringatan muncul di bawah GPS banner saat ada masalah (MQTT putus, GPS belum fix, motor disabled, dll). Setiap chip diwarnai sesuai tingkat keparahan.')
abb('Obstacle Avoidance:', 'Overlay merah (#EF4444) muncul di peta saat sistem mendeteksi halangan. Menampilkan jarak halangan kiri dan kanan.')
ap('')

ah('4.2.5 Menggunakan Zoom & Navigasi Peta', 3)
abb('Zoom In (+):', 'Tekan tombol + di kanan atas peta. Peta memperbesar tampilan.')
abb('Zoom Out (-):', 'Tekan tombol -. Peta memperkecil tampilan.')
abb('Center Kapal:', 'Tekan tombol my_location. Peta bergeser otomatis memusatkan pandangan ke posisi kapal saat ini.')
ap('')

ah('4.3 Alur Keselamatan')
abb('Kehilangan Sinyal:', 'Jika koneksi terputus, warning chip merah "Koneksi hilang RTH aktif" muncul. Kapal otomatis mengaktifkan RTH. Rute RTH digambar dengan polyline merah (#EF4444) di peta.')
abb('GPS Hilang:', 'Warning chip orange "Menunggu GPS fix" atau "Sinyal GPS lemah" muncul. Data koordinat di banner berubah menjadi teks orange. Eksekusi rute tidak dapat dimulai.')
abb('Tabrakan:', 'Overlay merah obstacle avoidance muncul. Status berubah menjadi "AVOIDING" merah. Kapal secara otomatis menghindari halangan.')
ap('')

ah('5. Kesimpulan Elemen Desain')
ap('Desain antarmuka SPEDI mengusung tema dark mode dengan palet warna gelap (#020617) yang diakselerasi oleh aksen cyan (#22D3EE) sebagai warna utama. Pendekatan desain ini memberikan kesan teknologi tinggi dan memudahkan penglihatan operator dalam kondisi minim cahaya.')
ap('')
ap('Kontur desain yang menonjol:')
abb('Konsistensi Visual:', 'Seluruh elemen menggunakan bahasa desain yang sama: border rounded (6-12px), background gelap transparan, aksen cyan, font monospace untuk data.')
abb('Hierarki Informasi:', 'Data penting (GPS, kecepatan) disajikan lebih besar dan lebih terang. Label pendukung menggunakan warna muted (#64748B).')
abb('Feedback Visual:', 'Setiap interaksi memiliki feedback visual: perubahan warna, shadow glow, opacity, dan border thickness.')
abb('Efisiensi Layout:', 'Layout landscape 917x412px memaksimalkan ruang horizontal. Panel-panel dipisah dengan border halus dan konsisten.')
abb('Sistem Warna Fungsional:', 'Hijau=baik/aktif, Merah=error/stop, Kuning=peringatan, Cyan=informasi/netral. Setiap warna memiliki makna konsisten di seluruh antarmuka.')

output = r'C:\alhamdulillah\spedi\design\figma\Dokumentasi_Desain_Figma_SPEDI.docx'
doc.save(output)
print('SUCCESS: ' + output)
