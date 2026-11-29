# TKJ Network Toolkit

Toolkit jaringan modular yang dikembangkan oleh **TKJ-Team-SMKN1** untuk pembelajaran, praktik networking, diagnostik, dan utilitas jaringan.

English: [README.md](README.md)

## Status proyek

- **Versi:** V1.0.0
- **Modul saat ini:** IPv4 Calculator
- **Status:** Development

## Fitur — IPv4 Calculator

- Validasi alamat IPv4 dan prefix CIDR
- Perhitungan subnet mask, network address, dan broadcast address
- First dan last usable host
- Jumlah usable host dan total alamat IPv4
- Penanganan kasus khusus IPv4, termasuk /31 dan /32

## Arsitektur

```text
Toolkit-TKJ/
├── GUI/              # Antarmuka grafis PyQt6
├── IPv4/             # Validasi dan perhitungan IPv4
├── IPv4-Dev/         # Automated test
├── requirements.txt
├── requirements-dev.txt
├── requirements-alpine.txt
├── README.md
├── README-ID.md
├── VERSION.md
└── LICENSE
```

GUI menggunakan fungsi dari package IPv4; logika perhitungan tidak diduplikasi di layer antarmuka.

## Requirements

- Python 3
- Linux atau environment Python yang kompatibel
- PyQt6 untuk antarmuka grafis

Dependency Python dipisahkan:
- `requirements.txt` — dependency runtime standar
- `requirements-dev.txt` — dependency development dan testing
- `requirements-alpine.txt` — dependency Python Alpine Linux

## Instalasi

### Linux umum

```bash
python -m pip install -r requirements.txt
python -m GUI.main
```

### Alpine Linux

```bash
apk add py3-qt6
python -m pip install -r requirements-alpine.txt
python -m GUI.main
```

Aplikasi GUI memerlukan graphical display server.

## Development dan testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Jalankan perintah dari root repository.

## Scope dan roadmap

V1 berfokus pada kalkulasi IPv4. IPv6, VLSM, DNS utilities, network diagnostics, dan packet/protocol analysis masih merupakan area pengembangan mendatang, bukan fitur yang sudah tersedia.

## Versioning

Informasi versi dipelihara pada `VERSION.md` dengan format MAJOR.MINOR.PATCH.

## Lisensi

Proyek ini menggunakan **Apache License, Version 2.0**. Lihat [LICENSE](LICENSE) untuk teks lisensi lengkap. Lisensi berlaku untuk kode yang dikembangkan khusus dalam proyek ini; dependency dan aset pihak ketiga tetap mengikuti lisensi serta pemberitahuan masing-masing.

Dikembangkan oleh **TKJ-Team-SMKN1**.
