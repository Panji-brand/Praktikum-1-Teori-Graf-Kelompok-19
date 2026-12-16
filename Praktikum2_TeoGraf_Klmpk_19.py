import random
import tkinter as tk

N = 8        # ukuran papan N x N
U = 70       # ukuran satu kotak (piksel)
GERAKAN = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

# ================= ALGORITMA =================
def tetangga(kotak):
    """Semua kotak tujuan yang sah dari satu kotak (gerakan huruf L)."""
    r, c = kotak
    return [(r + dr, c + dc) for dr, dc in GERAKAN
            if 0 <= r + dr < N and 0 <= c + dc < N]


def coba_tur(awal):
    """Satu percobaan: selalu pilih kotak dengan langkah lanjutan paling sedikit."""
    rute = [awal]
    while len(rute) < N * N:
        pilihan = [k for k in tetangga(rute[-1]) if k not in rute]
        if not pilihan:
            return None                       # buntu -> percobaan gagal
        rute.append(min(pilihan, key=lambda k: (
            sum(x not in rute for x in tetangga(k)),   # aturan Warnsdorff
            random.random())))                         # jika seri, pilih acak
    return rute


def cari_tur(awal, tertutup):
    """Ulangi percobaan sampai syarat terpenuhi.
    Closed tour: kotak terakhir harus bisa menyerang kotak awal."""
    while True:
        rute = coba_tur(awal)
        if rute and (not tertutup or awal in tetangga(rute[-1])):
            return rute


# ================= TAMPILAN =================
root = tk.Tk()
root.title("The Knight's Tour")
awal = (0, 0)
mode = tk.StringVar(value="open")
job = None
canvas = tk.Canvas(root, width=N * U, height=N * U)
canvas.pack()


def titik(k):
    """Ubah (baris, kolom) menjadi koordinat piksel di tengah kotak."""
    return k[1] * U + U // 2, k[0] * U + U // 2


def gambar_papan():
    canvas.delete("all")
    for r in range(N):
        for c in range(N):
            warna = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"
            canvas.create_rectangle(c * U, r * U, (c + 1) * U, (r + 1) * U,
                                    fill=warna, outline="")
    canvas.create_text(*titik(awal), text="♞", font=("Arial", 30))


def animasi(rute, i=2):
    """Gambar rute langkah demi langkah."""
    global job
    gambar_papan()
    for a, b in zip(rute[:i], rute[1:i]):
        canvas.create_line(*titik(a), *titik(b), fill="red", width=2)
    for n, k in enumerate(rute[:i], 1):
        canvas.create_text(*titik(k), text=str(n), font=("Arial", 9, "bold"))
    if i < len(rute):
        job = root.after(80, animasi, rute, i + 1)
    elif mode.get() == "closed":              # garis penutup ke kotak awal
        canvas.create_line(*titik(rute[-1]), *titik(rute[0]), fill="blue", dash=(4, 3))


def mulai():
    if job:
        root.after_cancel(job)
    animasi(cari_tur(awal, mode.get() == "closed"))


def pilih_awal(event):
    """Klik papan untuk memilih kotak awal."""
    global awal
    if job:
        root.after_cancel(job)
    awal = (event.y // U, event.x // U)
    gambar_papan()


canvas.bind("<Button-1>", pilih_awal)
tk.Radiobutton(root, text="Open tour", variable=mode, value="open").pack(side="left")
tk.Radiobutton(root, text="Closed tour", variable=mode, value="closed").pack(side="left")
tk.Button(root, text="Mulai", command=mulai).pack(side="right")
gambar_papan()
root.mainloop()