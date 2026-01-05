import tkinter as tk
import math

class AnimasiGMB:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulasi Gerak Melingkar Beraturan")
        
        # Pengaturan Ukuran Layar
        self.width = 500
        self.height = 500
        self.canvas = tk.Canvas(root, width=self.width, height=self.height, bg='white')
        self.canvas.pack()
        
        # Parameter Fisika
        self.cx = self.width // 2  # Pusat X
        self.cy = self.height // 2 # Pusat Y
        self.r = 180               # Jari-jari (R)
        self.omega = 2             # Kecepatan sudut (derajat per frame)
        self.sudut = 0             # Posisi sudut awal (theta_0)
        
        # Menggambar Lingkaran Lintasan
        self.canvas.create_oval(self.cx-self.r, self.cy-self.r, 
                                 self.cx+self.r, self.cy+self.r, outline="gray")
        
        # Membuat Objek Jarum
        self.jarum = self.canvas.create_line(self.cx, self.cy, self.cx, self.cy-self.r, 
                                             fill='blue', width=4, arrow=tk.LAST)
        
        # Menampilkan info teks
        self.teks_info = self.canvas.create_text(50, 20, anchor="nw", text="")
        
        self.update_animasi()

    def update_animasi(self):
        # 1. Update Posisi Sudut (Kinematika GMB: theta = omega * t)
        self.sudut = (self.sudut + self.omega) % 360
        
        # 2. Konversi ke Radian (dikurangi 90 agar mulai dari angka 12)
        theta_rad = math.radians(self.sudut - 90)
        
        # 3. Hitung koordinat Kartesius ujung jarum
        x_ujung = self.cx + self.r * math.cos(theta_rad)
        y_ujung = self.cy + self.r * math.sin(theta_rad)
        
        # 4. Perbarui Grafis Jarum
        self.canvas.coords(self.jarum, self.cx, self.cy, x_ujung, y_ujung)
        
        # 5. Perbarui Teks Info
        info = f"Sudut: {self.sudut}°\nKecepatan Sudut: {self.omega} deg/frame"
        self.canvas.itemconfig(self.teks_info, text=info)
        
        # 6. Loop Animasi (tiap 20 milidetik)
        self.root.after(20, self.update_animasi)

if __name__ == "__main__":
    root = tk.Tk()
    app = AnimasiGMB(root)
    root.mainloop()

