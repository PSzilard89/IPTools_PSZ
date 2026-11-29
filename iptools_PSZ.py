import tkinter as tk
import ipaddress
import random


def analyze_ip_PSZ(ip, prefix):
    address = ipaddress.ip_address(ip.strip())
    prefix = prefix.strip()
    if address.version != 4 or not prefix.isdecimal():
        raise ValueError("Érvénytelen adat")
    interface = ipaddress.ip_interface(f"{address}/{int(prefix)}")
    network = ipaddress.ip_network(interface, strict=False)
    if network.prefixlen < 31:
        first = network[1]
        last = network[-2]
        broadcast = network.broadcast_address
    else:
        first = network[0]
        last = network[-1]
        broadcast = "Nincs külön broadcast cím"
    return (
        f"IP-cím: {address}\n"
        f"Hálózat: {network}\n"
        f"Maszk: {network.netmask}\n"
        f"Broadcast: {broadcast}\n"
        f"Címek száma: {network.num_addresses}\n"
        f"Használható tartomány: {first} - {last}"
    )


class IPToolsPSZ:
    def __init__(self, root):
        root.title("IPTools")
        root.geometry("480x400")
        tk.Label(root, text="IPv4-cím").pack(pady=5)
        self.ip = tk.Entry(root, width=30)
        self.ip.pack()
        self.ip.insert(0, "192.168.1.10")
        tk.Label(root, text="Prefix (0-32)").pack(pady=5)
        self.prefix = tk.Entry(root, width=10)
        self.prefix.pack()
        self.prefix.insert(0, "24")
        tk.Button(root, text="Elemzés", command=self.analyze).pack(pady=5)
        tk.Button(root, text="Minta", command=self.example).pack(pady=5)
        tk.Button(root, text="Törlés", command=self.clear).pack(pady=5)
        self.result = tk.Label(root, text="", justify="left")
        self.result.pack(pady=10)

    def analyze(self):
        try:
            result = analyze_ip_PSZ(self.ip.get(), self.prefix.get())
            self.result.config(text=result)
        except ValueError:
            self.result.config(text="Érvénytelen IP-cím vagy prefix!")

    def example(self):
        self.clear()
        number = random.randint(1, 254)
        self.ip.insert(0, f"192.168.1.{number}")
        self.prefix.insert(0, "24")

    def clear(self):
        self.ip.delete(0, tk.END)
        self.prefix.delete(0, tk.END)
        self.result.config(text="")
