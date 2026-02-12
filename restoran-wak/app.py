from flask import Flask, render_template, request

import csv

app = Flask(__name__)

    # Menu dikelompokkan
menu = {
        "Minuman": {
            "kopi kapucino": 7000,
            "teh": 5000,
            "matcha": 20000,
            "milk shake": 15000,
            "thai tea": 13000,
            "green tea": 15000,
            "es jeruk": 10000,
            "jus alpukat": 15000,
            "matcha strawberry": 25000,
            "milo sirsak naga asli": 70000
        },
        "Makanan": {
            "pancake": 26000,
            "steak": 50000,
            "chicken katsu": 30000,
            "nasi goreng seafood": 25000,
            "pasta": 45000,
            "mie kering": 35000,
            "nasi kuning": 25000,
            "ayam geprek": 20000,
            "telur naga orak arik karbonara": 150000
        }
    }

@app.route('/')
def index():
    return render_template('index.html', menu=menu)

@app.route('/order', methods=['POST'])
def order():
    pesanan =[]
    total = 0

    for kategori, daftar in menu.items():
        for item, harga in daftar.items():
            jumlah_str = request.form.get(item)
            if jumlah_str:
                try:
                    jumlah = int(jumlah_str)
                    if jumlah <= 0:
                        continue
                except ValueError: #Kalau bukan angka, lanjut
                    continue

                #Perhitungan biaya total
                harga_total = harga * jumlah
                pesanan.append((item, jumlah, harga_total))
                total += harga_total
                
    # Simpan ke CSV
    with open("transaksi.csv", "a", newline="") as file:
        writer = csv.writer(file)
        for item, jumlah, harga_total in pesanan:
            writer.writerow([item, jumlah, harga_total])

    return render_template('index.html', menu=menu, pesanan=pesanan, total=total, sukses=True)

if __name__ == '__main__' :
    app.run(host="0.0.0.0", port=5000)