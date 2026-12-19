# SPEDI Editable Figma Package

Paket ini merekonstruksi antarmuka SPEDI sebagai SVG ber-layer yang dapat
diimpor dan diedit di Figma.

## Cara impor

1. Buka file Figma baru.
2. Drag ketiga file SVG ke canvas Figma:
   - `spedi-manual-editable.svg`
   - `spedi-grid-editable.svg`
   - `spedi-components-editable.svg`
3. Pilih hasil impor lalu gunakan **Ungroup** bila ingin mengedit layer lebih
   dalam.
4. Jadikan grup layar sebagai Frame dan komponen berulang sebagai Component.

Semua label, waypoint, garis rute, tombol, dan panel tetap berupa teks atau
shape/vector. Background peta pada layar Grid memakai tile OpenStreetMap asli
area Sungai Musi dan ditanam langsung ke SVG sebagai raster agar ikut terimpor
ke Figma.

## Design tokens

| Token | Value |
|---|---|
| Canvas | `917 x 412` Android landscape |
| Font UI | `Inter`, fallback `Arial` |
| Font data | `Roboto Mono`, fallback `monospace` |
| Background | `#020617` |
| Surface | `#071426` / `#0F172A` |
| Border | `#164E63` |
| Cyan primary | `#22D3EE` |
| Cyan muted | `#67E8F9` |
| Blue | `#3B82F6` |
| Green | `#10B981` |
| Amber | `#F59E0B` |
| Red | `#EF4444` |
| Text muted | `#64748B` |

## Struktur layar

- **Manual:** layout Android landscape dengan joystick kiri/kanan dan radar/GPS
  di tengah.
- **Grid:** layout Android landscape dengan route planner kiri, editable vector
  overlay di atas peta asli Sungai Musi, dan action controls kanan.
- **Components:** token desain, tombol, status, telemetry, joystick, visual
  navigasi Manual terbaru, sensor chips, serta overlay Grid untuk peta Sungai
  Musi.
