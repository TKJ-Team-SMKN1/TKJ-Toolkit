# Version Information

## Project

TKJ Network Toolkit

## Current Version

V1.1.0

## Current Modules

IPv4 Calculator and IPv6 Calculator

## Status

Development Release

---

## V1.1.0 Scope

V1.1.0 modernizes the IPv4 internals and introduces the initial IPv6 module.

IPv4 improvements:

- Shared internal network construction
- Consistent validation and calculation behavior
- Expanded CIDR validation tests

IPv6 capabilities:

- IPv6 address validation and normalization
- CIDR validation from /0 through /128
- Network address calculation
- Total address calculation
- First and last usable host calculation
- Explicit /127 and /128 handling

The graphical interface provides separate IPv4 and IPv6 tabs using PyQt6.

---

## Compatibility

The project is intended to support Linux environments with distribution-specific handling for system dependencies.

Python dependencies are separated from system packages to improve portability across Linux distributions.

Alpine Linux uses its native package manager for PyQt6 installation where required.

---

## Versioning Scheme

TKJ Network Toolkit uses:

MAJOR.MINOR.PATCH

### MAJOR

Incremented for major architectural changes, incompatible changes, or major project milestones.

### MINOR

Incremented when new backward-compatible functionality or toolkit modules are introduced.

### PATCH

Incremented for bug fixes, corrections, and small improvements.

---

## Release Policy

A version should represent functionality that has been implemented and tested.

Experimental or incomplete features should not be treated as part of a stable release.

---

## Development Direction

The current release establishes IPv4 and IPv6 calculation foundations.

Future releases may introduce additional networking modules, including VLSM, DNS utilities, diagnostics, packet analysis, and other networking tools.

---

## Organization

TKJ-Team-SMKN1
