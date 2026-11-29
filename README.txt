IPTools – IPv4 hálózatelemző
Készítette:
[Patocskai Szilárd] (PSZ)

Feladat leírása:
A grafikus alkalmazás IPv4-cím és CIDR-prefix alapján meghatározza a hálózatot, a maszkot, a broadcast címet, a címek számát és a használható címtartományt. 
A Minta gomb véletlenszerű helyi IP-címet állít elő, a Törlés gomb üríti a mezőket. Hibás bemenet esetén hibaüzenet jelenik meg. /31 és /32 esetén nincs külön broadcast cím.

Modulok és függvények:
Tanult modul: `random` – `randint()`.
Bemutatandó modul: `ipaddress` – `ip_address()`, `ip_interface()`, `ip_network()`.
Grafikai modul: `tkinter` – `Tk()`, `Label()`, `Entry()`, `Button()`; `title()`, `geometry()`, `pack()`, `insert()`, `get()`, `delete()`, `config()`, `mainloop()` metódusok.
Saját modul: `iptools_PSZ` – `analyze_ip_PSZ()`.

Osztályok
`IPToolsPSZ`: a grafikus felület és az eseménykezelés. Metódusai: `__init__()`, `analyze()`, `example()`, `clear()`.

Futtatás
Python 3, Tkinter támogatással.
```bash
python main.py
```