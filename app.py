from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# --- DATA DUMMY ---
data_anggota = [
    {"id": 1, "nama": "Arif", "nim": "230411100001", "prodi": "Teknik Informatika", "jabatan": "Ketum", "status": "Aktif"},
    {"id": 2, "nama": "Budi", "nim": "230411100002", "prodi": "Sistem Informasi", "jabatan": "Sekjen", "status": "Aktif"},
    {"id": 3, "nama": "Citra", "nim": "230411100003", "prodi": "Manajemen", "jabatan": "Bendahara", "status": "Aktif"},
    {"id": 4, "nama": "Diana", "nim": "230411100004", "prodi": "Ilmu Komunikasi", "jabatan": "Kadep", "status": "Aktif"},
    {"id": 5, "nama": "Eko", "nim": "230411100005", "prodi": "Teknik Elektro", "jabatan": "Anggota", "status": "Aktif"},
    {"id": 6, "nama": "Faisal", "nim": "230411100006", "prodi": "Teknik Informatika", "jabatan": "Anggota", "status": "Aktif"},
    {"id": 7, "nama": "Gita", "nim": "230411100007", "prodi": "Sistem Informasi", "jabatan": "Anggota", "status": "Non-Aktif"}
]

data_kas = [
    {"id": 1, "tanggal": "2023-10-01", "jenis": "Pemasukan", "nominal": 500000, "keterangan": "Iuran Anggota Bulan Oktober"},
    {"id": 2, "tanggal": "2023-10-05", "jenis": "Pengeluaran", "nominal": 150000, "keterangan": "Konsumsi Rapat Rutin"}
]

# ==========================================
# MODUL ANGGOTA (PENGURUS)
# ==========================================

@app.route('/')
def index():
    return render_template('index.html', anggota=data_anggota)

@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    if request.method == 'POST':
        id_baru = max([a['id'] for a in data_anggota]) + 1 if data_anggota else 1
        data_anggota.append({
            "id": id_baru,
            "nama": request.form['nama'],
            "nim": request.form['nim'],
            "prodi": request.form['prodi'],
            "jabatan": request.form['jabatan'],
            "status": request.form['status']
        })
        return redirect(url_for('index'))
    return render_template('tambah.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    anggota = next((a for a in data_anggota if a['id'] == id), None)
    if request.method == 'POST':
        if anggota:
            anggota['nama'] = request.form['nama']
            anggota['nim'] = request.form['nim']
            anggota['prodi'] = request.form['prodi']
            anggota['jabatan'] = request.form['jabatan']
            anggota['status'] = request.form['status']
        return redirect(url_for('index'))
    return render_template('edit.html', anggota=anggota)

@app.route('/hapus/<int:id>')
def hapus(id):
    global data_anggota
    data_anggota = [a for a in data_anggota if a['id'] != id]
    return redirect(url_for('index'))

# ==========================================
# MODUL KAS ORGANISASI
# ==========================================

@app.route('/kas')
def kas_index():
    total_pemasukan = sum(k['nominal'] for k in data_kas if k['jenis'] == 'Pemasukan')
    total_pengeluaran = sum(k['nominal'] for k in data_kas if k['jenis'] == 'Pengeluaran')
    saldo = total_pemasukan - total_pengeluaran
    return render_template('kas_index.html', kas=data_kas, pemasukan=total_pemasukan, pengeluaran=total_pengeluaran, saldo=saldo)

@app.route('/kas/tambah', methods=['GET', 'POST'])
def kas_tambah():
    if request.method == 'POST':
        id_baru = max([k['id'] for k in data_kas]) + 1 if data_kas else 1
        data_kas.append({
            "id": id_baru,
            "tanggal": request.form['tanggal'],
            "jenis": request.form['jenis'],
            "nominal": int(request.form['nominal']),
            "keterangan": request.form['keterangan']
        })
        return redirect(url_for('kas_index'))
    return render_template('kas_tambah.html')

@app.route('/kas/edit/<int:id>', methods=['GET', 'POST'])
def kas_edit(id):
    kas_item = next((k for k in data_kas if k['id'] == id), None)
    if request.method == 'POST':
        if kas_item:
            kas_item['tanggal'] = request.form['tanggal']
            kas_item['jenis'] = request.form['jenis']
            kas_item['nominal'] = int(request.form['nominal'])
            kas_item['keterangan'] = request.form['keterangan']
        return redirect(url_for('kas_index'))
    return render_template('kas_edit.html', kas=kas_item)

@app.route('/kas/hapus/<int:id>')
def kas_hapus(id):
    global data_kas
    data_kas = [k for k in data_kas if k['id'] != id]
    return redirect(url_for('kas_index'))


if __name__ == '__main__':
    app.run(debug=True)