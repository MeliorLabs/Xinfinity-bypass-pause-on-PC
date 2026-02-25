# Network Identity Changer

A Windows utility for changing MAC addresses and hostname to resolve network connectivity issues.

## Features

- **MAC Address Spoofing**: Randomizes network adapter MAC addresses
- **Hostname Change**: Generates random Windows-style computer names
- **Administrator Privileges**: Auto-elevation for required permissions
- **Active Adapter Detection**: Targets only active physical network adapters
- **Registry Modification**: Direct Windows registry manipulation for MAC changes

## Requirements

- Windows operating system
- Administrator privileges
- Python 3.6 or higher

## Usage

1. Run the script as administrator
2. The utility will automatically detect active network adapters
3. MAC addresses will be randomized for all active adapters
4. Computer hostname will be changed to a random name
5. Restart your computer to complete the process

```bash
python network_identity_changer.py
```

## Technical Details

- Uses Windows PowerShell commands for adapter management
- Modifies registry entries for MAC address changes
- Generates locally administered MAC addresses for compatibility
- Creates random DESKTOP-style hostnames

## Security Notice

This tool modifies system network configuration. Use responsibly and ensure you understand the implications of changing network identifiers.