# TKJ Network Toolkit

A modular networking toolkit developed by **TKJ-Team-SMKN1** for learning, practical networking, diagnostics, and network-related utilities.

Bahasa Indonesia: [README-ID.md](README-ID.md)

## Project status

- **Version:** V1.0.0
- **Current module:** IPv4 Calculator
- **Status:** Development

## Features — IPv4 Calculator

- IPv4 address and CIDR validation
- Subnet mask, network address, and broadcast address
- First and last usable host
- Usable host count and total IPv4 address count
- Standard IPv4 edge-case handling, including /31 and /32

## Architecture

```text
Toolkit-TKJ/
├── GUI/              # PyQt6 graphical interface
├── IPv4/             # IPv4 validation and calculation logic
├── IPv4-Dev/         # Automated tests
├── requirements.txt
├── requirements-dev.txt
├── requirements-alpine.txt
├── README.md
├── README-ID.md
├── VERSION.md
└── LICENSE
```

The GUI consumes functions from the IPv4 package; calculation logic is not duplicated in the interface layer.

## Requirements

- Python 3
- Linux or another compatible Python environment
- PyQt6 for the graphical interface

Python dependencies are listed separately:
- `requirements.txt` — standard runtime dependencies
- `requirements-dev.txt` — development and testing dependencies
- `requirements-alpine.txt` — Alpine Linux Python dependencies

## Installation

### Standard Linux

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

A graphical display server is required to run the GUI.

## Development and tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Run commands from the repository root.

## Scope and roadmap

V1 focuses on IPv4 calculations. IPv6, VLSM, DNS utilities, network diagnostics, and packet/protocol analysis are future development areas and are not represented as implemented features.

## Versioning

Version information is maintained in `VERSION.md` and follows MAJOR.MINOR.PATCH.

## License

This project is licensed under the **Apache License, Version 2.0**. See [LICENSE](LICENSE) for the complete terms. The license applies to project-authored code; third-party dependencies and assets retain their respective licenses and notices.

Developed by **TKJ-Team-SMKN1**.
