# TKJ Network Toolkit

A modular networking toolkit developed by **TKJ-Team-SMKN1** for learning, practical networking, diagnostics, and network-related utilities.

Bahasa Indonesia: [README-ID.md](README-ID.md)

## Project status

- **Version:** V1.1.0
- **Current modules:** IPv4 Calculator and IPv6 Calculator
- **Status:** Development

## Features

### IPv4 Calculator

- IPv4 address and CIDR validation
- Subnet mask, network address, and broadcast address
- First and last usable host
- Usable host count and total IPv4 address count
- Standard IPv4 edge-case handling, including /31 and /32
- Shared internal network construction to keep calculations consistent

### IPv6 Calculator

- IPv6 address validation and normalized compressed output
- CIDR validation from /0 through /128, with or without a leading slash
- IPv6 network address calculation
- Total IPv6 address count
- First and last usable host and usable host count
- Explicit handling for /127 point-to-point and /128 single-address networks

IPv6 does not use a dotted-decimal subnet mask or broadcast addresses. For prefixes up to /126, the subnet-router anycast address is excluded from the usable host range. Scoped addresses such as `fe80::1%eth0` are rejected because they are not network-prefix inputs.

## Architecture

```text
Toolkit-TKJ/
├── GUI/              # PyQt6 tabbed graphical interface
├── IPv4/             # IPv4 validation and calculation logic
├── IPv4-Dev/         # IPv4 automated tests
├── IPv6/             # IPv6 validation and calculation logic
├── IPv6-Dev/         # IPv6 automated tests
├── requirements.txt
├── requirements-dev.txt
├── requirements-alpine.txt
├── pytest.ini
├── README.md
├── README-ID.md
├── VERSION.md
└── LICENSE
```

Both GUI tabs consume functions from their respective packages. Calculation logic is not duplicated in the interface layer.

## Requirements

- Python 3
- Linux or another compatible Python environment
- PyQt6 for the graphical interface

Python dependencies are listed separately:

- `requirements.txt` — standard runtime dependencies
- `requirements-dev.txt` — development and testing dependencies
- `requirements-alpine.txt` — Python dependencies for Alpine Linux, with PyQt6 installed by `apk`

## Installation

### Linux general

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

The application requires a graphical display server. The main window provides separate **IPv4 Calculator** and **IPv6 Calculator** tabs.

## Development and testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Run commands from the repository root. `pytest.ini` uses the `importlib` import mode so equally named test modules in the IPv4 and IPv6 test directories can be collected together.

## Scope and roadmap

V1 focuses on IPv4 and IPv6 calculations. VLSM, DNS utilities, network diagnostics, and packet/protocol analysis remain future development areas and are not represented as implemented features.

## Versioning

Version information is maintained in `VERSION.md` and follows MAJOR.MINOR.PATCH.

## License

This project is licensed under the **Apache License, Version 2.0**. See [LICENSE](LICENSE) for the complete terms. The license applies to project-authored code; third-party dependencies and assets retain their respective licenses and notices.

Developed by **TKJ-Team-SMKN1**.
