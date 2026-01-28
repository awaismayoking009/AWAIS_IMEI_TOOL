import tkinter as tk
from tkinter import ttk

# مین ونڈو کی سیٹنگ
root = tk.Tk()
root.title("AWAIS CYBER FINDER - Professional Edition")
root.geometry("800x500")
root.configure(bg="#0a0a0a") # ڈارک ہیکنگ تھیم

# ٹائٹل لیبل
title_label = tk.Label(root, text="AWAIS CYBER FINDER", font=("Courier", 30, "bold"), fg="#00ff00", bg="#0a0a0a")
title_label.pack(pady=20)

# لائیو لاگ اسکرین (ٹرمینل)
log_area = tk.Text(root, height=15, width=80, bg="#1a1a1a", fg="#00ff00", font=("Consolas", 10))
log_area.pack(pady=10)
log_area.insert(tk.END, "[SYSTEM] AWAIS CYBER FINDER is starting...\n")
log_area.insert(tk.END, "[INFO] Ready for Connection...\n")

root.mainloop()
