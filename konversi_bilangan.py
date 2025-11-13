import tkinter as tk
from tkinter import ttk, messagebox

# --- Fungsi konversi ---
def konversi():
    try:
        # Mengambil nilai input dan basis asal
        nilai_input = entry_nilai.get().strip()
        basis_asal = combo_asal.get()

        # Validasi Input
        if not nilai_input:
            messagebox.showwarning("Peringatan", "Masukkan nilai terlebih dahulu!")
            return

        if not basis_asal:
            messagebox.showwarning("Peringatan", "Pilih basis asal!")
            return

        # Konversi nilai ke desimal terlebih dahulu
        if basis_asal == "Desimal":
            desimal = int(nilai_input)
        elif basis_asal == "Biner":
            desimal = int(nilai_input, 2)
        elif basis_asal == "Oktal":
            desimal = int(nilai_input, 8)
        elif basis_asal == "Heksadesimal":
            desimal = int(nilai_input, 16)
        
        # Konversi ke basis lain dan menampilkan hasil
        hasil_desimal.set(str(desimal))
        hasil_biner.set(bin(desimal)[2:]) # [2:] menghilangkan "0b"
        hasil_oktal.set(oct(desimal)[2:])  # [2:] menghilangkan "0o"
        hasil_heksa.set(hex(desimal)[2:].upper()) # [2:] menghilangkan "0x" dan UPPERCASE

    except ValueError:
        messagebox.showerror("Error", "Input tidak valid untuk basis yang dipilih!")

# --- Fungsi reset ---
def reset():
    entry_nilai.delete(0, tk.END)
    combo_asal.set("")
    hasil_desimal.set("")
    hasil_biner.set("")
    hasil_oktal.set("")
    hasil_heksa.set("")

# --- Membuat jendela utama ---
root = tk.Tk()
root.title("Konversi Bilangan")
root.geometry("400x400")
root.resizable(False, False) # Tidak bisa diubah ukurannya

# Judul
judul = tk.Label(root, text="Aplikasi Konversi Bilangan", font=("Arial", 16, "bold"))
judul.pack(pady=10)

# Frame Input
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

# Label dan Entry Nilai Input
tk.Label(frame_input, text="Masukkan Nilai:").grid(row=0, column=0, padx=5, pady=5)
entry_nilai = tk.Entry(frame_input, width=20, font=("Arial", 12))
entry_nilai.grid(row=0, column=1, padx=5, pady=5)

# Label dan Combobox Basis Asal
tk.Label(frame_input, text="Basis Asal:").grid(row=1, column=0, padx=5, pady=5)
combo_asal = ttk.Combobox(frame_input, 
    values=["Desimal", "Biner", "Oktal", "Heksadesimal"], 
    state="readonly", 
    width=17)
combo_asal.grid(row=1, column=1, padx=5, pady=5)

# Frame Tombol
frame_tombol = tk.Frame(root)
frame_tombol.pack(pady=10)

# Tombol Konversi
btn_konversi = tk.Button(frame_tombol, text="Konversi", command=konversi, 
    width=10, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
btn_konversi.grid(row=0, column=0, padx=5)

# Tombol Reset
btn_reset = tk.Button(frame_tombol, text="Reset", command=reset, 
    width=10, bg="#f44336", fg="white", font=("Arial", 10, "bold"))
btn_reset.grid(row=0, column=1, padx=5)

# Frame Hasil Konversi
frame_hasil = tk.Frame(root)
frame_hasil.pack(pady=10)

# Variabel hasil
hasil_desimal = tk.StringVar()
hasil_biner = tk.StringVar()
hasil_oktal = tk.StringVar()
hasil_heksa = tk.StringVar()

# Tampilan Hasil
tk.Label(frame_hasil, text="Desimal:", width=12, anchor="w").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame_hasil, textvariable=hasil_desimal, width=25, state="readonly").grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_hasil, text="Biner:", width=12, anchor="w").grid(row=1, column=0, padx=5, pady=5)
tk.Entry(frame_hasil, textvariable=hasil_biner, width=25, state="readonly").grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_hasil, text="Oktal:", width=12, anchor="w").grid(row=2, column=0, padx=5, pady=5)
tk.Entry(frame_hasil, textvariable=hasil_oktal, width=25, state="readonly").grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame_hasil, text="Heksadesimal:", width=12, anchor="w").grid(row=3, column=0, padx=5, pady=5)
tk.Entry(frame_hasil, textvariable=hasil_heksa, width=25, state="readonly").grid(row=3, column=1, padx=5, pady=5)

# Footer
footer = tk.Label(root, text="Dibuat dengan Python Tkinter", 
    font=("Arial", 9, "italic"), fg="gray")
footer.pack(side="bottom", pady=10)

# --- Jalankan jendela utama ---
root.mainloop()