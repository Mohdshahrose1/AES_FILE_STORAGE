# 🔐 AES File Storage System

## Overview
This project is a secure file storage system built with Python,
using AES-256 encryption via the `cryptography` module.
It allows users to encrypt and decrypt files, store metadata,
and verify file integrity using SHA-256 hashes
all through a command-line interface.

## Features
- AES-256 encryption and decryption using Fernet
- Metadata logging: filename, timestamp, SHA-256 hash
- Integrity verification to detect tampering
- CLI menu for user interaction
- Modular and extensible codebase

## Technologies Used
- Python 3.x
- `cryptography` (Fernet)
- `hashlib`
- CMD-based interface
