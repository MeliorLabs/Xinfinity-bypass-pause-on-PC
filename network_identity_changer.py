import os
import sys
import ctypes
import random
import string
import subprocess
import winreg
import time

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def generate_random_mac():
    valid_second_chars = ['2', '6', 'A', 'E']
    first_byte = random.choice('0123456789ABCDEF') + random.choice(valid_second_chars)
    
    mac = [first_byte]
    for _ in range(5):
        mac.append(''.join(random.choices('0123456789ABCDEF', k=2)))
        
    return ''.join(mac)

def get_network_adapters():
    cmd = [
        "powershell", 
        "-Command", 
        "Get-NetAdapter -Physical | Where-Object Status -eq 'Up' | Select-Object -ExpandProperty Name"
    ]
    try:
        output = subprocess.check_output(cmd, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        adapters = [line.strip() for line in output.split('\n') if line.strip()]
        return adapters
    except subprocess.CalledProcessError:
        return []

def get_adapter_registry_path(adapter_name):
    cmd = ["powershell", "-Command", f"(Get-NetAdapter -Name '{adapter_name}').InterfaceGuid"]
    try:
        guid = subprocess.check_output(cmd, text=True, creationflags=subprocess.CREATE_NO_WINDOW).strip()
    except:
        return None
        
    if not guid: 
        return None

    network_class_guid = r"SYSTEM\CurrentControlSet\Control\Class\{4D36E972-E325-11CE-BFC1-08002bE10318}"
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, network_class_guid)
        num_subkeys = winreg.QueryInfoKey(key)[0]
        
        for i in range(num_subkeys):
            subkey_name = winreg.EnumKey(key, i)
            try:
                subkey = winreg.OpenKey(key, subkey_name)
                net_cfg_id = winreg.QueryValueEx(subkey, "NetCfgInstanceId")[0]
                if net_cfg_id.upper() == guid.upper():
                    return f"{network_class_guid}\\{subkey_name}"
            except FileNotFoundError:
                continue
    except Exception as e:
        print(f"Registry error finding adapter: {e}")
        return None
        
    return None

def change_mac(adapter_name, new_mac):
    reg_path = get_adapter_registry_path(adapter_name)
    if not reg_path:
        return False
    
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, reg_path, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "NetworkAddress", 0, winreg.REG_SZ, new_mac)
        winreg.CloseKey(key)
        return True
    except Exception as e:
        print(f"Error setting registry value: {e}")
        return False

def restart_adapter(adapter_name):
    print(f"[*] Restarting adapter: {adapter_name}...")
    disable_cmd = ["powershell", "-Command", f"Disable-NetAdapter -Name '{adapter_name}' -Confirm:$false"]
    enable_cmd = ["powershell", "-Command", f"Enable-NetAdapter -Name '{adapter_name}' -Confirm:$false"]
    
    subprocess.run(disable_cmd, creationflags=subprocess.CREATE_NO_WINDOW)
    time.sleep(2)
    subprocess.run(enable_cmd, creationflags=subprocess.CREATE_NO_WINDOW)

def change_hostname(new_hostname):
    print(f"[*] Changing Computer Hostname to: {new_hostname}...")
    cmd = ["powershell", "-Command", f"Rename-Computer -NewName '{new_hostname}' -Force"]
    try:
        subprocess.run(cmd, check=True, creationflags=subprocess.CREATE_NO_WINDOW)
        return True
    except subprocess.CalledProcessError:
        return False

def generate_random_hostname():
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=7))
    return f"DESKTOP-{random_suffix}"

def main():
    if not is_admin():
        print("[!] This script requires Administrator privileges!")
        print("Attempting to elevate privileges...")
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        sys.exit()

    print("==================================================")
    print("      Deep PC change for Network Unpause Issue     ")
    print("==================================================")
    
    adapters = get_network_adapters()
    if not adapters:
        print("[!] No active physical network adapters found.")
        sys.exit(1)
    
    for adapter in adapters:
        new_mac = generate_random_mac()
        formatted_mac = ':'.join(new_mac[i:i+2] for i in range(0, 12, 2))
        print(f"\n[*] Target Adapter: {adapter}")
        print(f"[*] Spoofing MAC Address to: {formatted_mac}...")
        
        if change_mac(adapter, new_mac):
            restart_adapter(adapter)
            print("[+] MAC address successfully randomized and adapter restarted!")
        else:
            print("[-] Failed to modify adapter MAC.")
    
    print("\n[*] Randomizing system identity...")
    new_hostname = generate_random_hostname()
    if change_hostname(new_hostname):
         print(f"[+] PC Name successfully changed to {new_hostname}.")
         print("[!] A system restart is required for the new PC Name to take full effect.")
    else:
         print("[-] Failed to change PC Name.")
    
    print("\n==================================================")
    print("[SUCCESS] Process complete! Your PC identifiers have been solved.")
    print("To the router, this computer will now appear as a completely new device.")
    print("Please RESTART your computer and connect to the Wi-Fi network.")
    print("==================================================")
    
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()