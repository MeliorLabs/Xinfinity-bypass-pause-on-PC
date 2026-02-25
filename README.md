# Xfinity Bypass Pause on PC — Unpause Internet & Resume WiFi Access

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

Bypass Xfinity WiFi pause on your PC by changing your network identity. This tool randomizes your MAC address and hostname so your router sees your computer as a brand new device — instantly unpausing your internet connection.

## How It Works

When Xfinity pauses your device, it identifies your PC by its **MAC address** and **hostname**. This script changes both, making your computer appear as a completely new device on the network.

1. Detects all active physical network adapters
2. Generates and applies a random MAC address via Windows Registry
3. Restarts each adapter to apply the new MAC
4. Randomizes the computer hostname
5. Your PC reconnects as a new device — pause bypassed

## Quick Start

### Prerequisites

- Windows 10 / 11
- Python 3.6 or higher
- Administrator privileges

### Run

```bash
python network_identity_changer.py
```

The script auto-elevates to administrator if needed. After completion, **restart your PC** and reconnect to WiFi.

## Features

| Feature | Description |
|---|---|
| MAC Address Spoofing | Randomizes MAC on all active physical adapters |
| Hostname Randomization | Generates a new DESKTOP-XXXXXXX style PC name |
| Auto Admin Elevation | Requests administrator privileges automatically |
| Adapter Auto-Detection | Finds and targets only active network interfaces |
| Registry-Level Changes | Modifies Windows Registry for persistent MAC changes |

## FAQ

### Does this work with Xfinity xFi parental controls?
Yes. Xfinity xFi identifies devices by MAC address and hostname. Changing both makes your PC appear as a new unpaused device.

### Do I need to restart my computer?
Yes. The hostname change requires a full system restart. The MAC address change takes effect after the adapter restarts (handled automatically).

### Will this work on WiFi and Ethernet?
Yes. The script detects and modifies all active physical network adapters including WiFi and Ethernet.

### Is this permanent?
The MAC address change persists until you change it again or reset the adapter driver. The hostname change is permanent until manually changed.

## Disclaimer

This tool modifies system network configuration. Use it responsibly and in compliance with your network administrator's policies and applicable terms of service.