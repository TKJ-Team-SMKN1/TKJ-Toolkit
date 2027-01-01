# TKJ Network Toolkit

Toolkit jaringan modular yang dikembangkan oleh **TKJ-Team-SMKN1** untuk pembelajaran, praktik networking, diagnostik, dan utilitas jaringan.

English: [README.md](README.md)

## Status proyek

- **Versi:** V1.1.0
- **Modul saat ini:** IPv4 Calculator dan IPv6 Calculator
- **Status:** Development

## Fitur

### IPv4 Calculator

- Validasi alamat IPv4 dan prefix CIDR
- Perhitungan subnet mask, network address, dan broadcast address
- First dan last usable host
- Jumlah usable host dan total alamat IPv4
- Penanganan kasus khusus IPv4, termasuk /31 dan /32
- Konstruksi jaringan internal bersama agar perhitungan konsisten

### IPv6 Calculator

- Validasi alamat IPv6 dan keluaran terkompresi yang ternormalisasi
- Validasi CIDR dari /0 hingga /128, dengan atau tanpa slash di awal
- Perhitungan network address IPv6
- Perhitungan total alamat IPv6
- First dan last usable host serta jumlah usable host
- Penanganan eksplisit untuk jaringan point-to-point /127 dan single-address /128

IPv6 tidak menggunakan subnet mask desimal bertitik atau broadcast address. Untuk prefix hingga /126, subnet-router anycast address dikecualikan dari rentang usable host. Alamat scoped seperti `fe80::1%eth0` ditolak karena bukan input network prefix.

## Arsitektur

```text
Toolkit-TKJ/
├── GUI/              # Antarmuka grafis PyQt6 dengan tab
├── IPv4/             # Validasi dan perhitungan IPv4
├── IPv4-Dev/         # Automated test IPv4
├── IPv6/             # Validasi dan perhitungan IPv6
├── IPv6-Dev/         # Automated test IPv6
├── requirements.txt
├── requirements-dev.txt
├── requirements-alpine.txt
├── pytest.ini
├── README.md
├── README-ID.md
├── VERSION.md
└── LICENSE
```

Kedua tab GUI menggunakan fungsi dari package masing-masing. Logika perhitungan tidak diduplikasi di layer antarmuka.

## Requirements

- Python 3
- Linux atau environment Python yang kompatibel
- PyQt6 untuk antarmuka grafis

Dependency Python dipisahkan:

- `requirements.txt` — dependency runtime standar
- `requirements-dev.txt` — dependency development dan testing
- `requirements-alpine.txt` — dependency Python untuk Alpine Linux, dengan PyQt6 diinstall melalui `apk`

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

Aplikasi memerlukan graphical display server. Jendela utama menyediakan tab terpisah **IPv4 Calculator** dan **IPv6 Calculator**.

## Development dan testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Jalankan perintah dari root repository. `pytest.ini` menggunakan mode import `importlib` agar modul test dengan nama yang sama di direktori IPv4 dan IPv6 dapat dikumpulkan bersama.

## Scope dan roadmap

V1 berfokus pada kalkulasi IPv4 dan IPv6. VLSM, utilitas DNS, diagnostik jaringan, dan analisis packet/protocol masih merupakan area pengembangan mendatang, bukan fitur yang sudah tersedia.

## Versioning

Informasi versi dipelihara pada `VERSION.md` dengan format MAJOR.MINOR.PATCH.

## Lisensi

Proyek ini menggunakan **Apache License, Version 2.0**. Lihat [LICENSE](LICENSE) untuk teks lisensi lengkap. Lisensi berlaku untuk kode yang dikembangkan khusus dalam proyek ini; dependency dan aset pihak ketiga tetap mengikuti lisensi serta pemberitahuan masing-masing.

Dikembangkan oleh **TKJ-Team-SMKN1**.
