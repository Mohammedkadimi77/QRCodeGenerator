# main.py
# A simple QR code generator GUI application using Tkinter and qrcode library.
import tkinter as tk
from tkinter import messagebox, filedialog
import qrcode
from PIL import Image, ImageTk
import os
class QRCodeApp:
# Initialize the main application window
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
# Set up the GUI components
        self.label = tk.Label(root, text="Enter text or URL:")
        self.label.pack(pady=10)
# Input field for text or URL
        self.entry = tk.Entry(root, width=50)
        self.entry.pack(pady=10)
# Button to generate QR code
        self.generate_button = tk.Button(root, text="Generate QR Code", command=self.generate_qr_code)
        self.generate_button.pack(pady=10)
# Button to save the generated QR code
        self.save_button = tk.Button(root, text="Save QR Code", command=self.save_qr_code, state=tk.DISABLED)
        self.save_button.pack(pady=10)
# Canvas to display the QR code
        self.canvas = tk.Canvas(root, width=300, height=300)
        self.canvas.pack(pady=10)
# Variable to hold the generated QR code image
        self.qr_image = None
# Method to generate the QR code
    def generate_qr_code(self):
        # Get the input text or URL
        content = self.entry.get().strip()
        if content:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(content)
            qr.make(fit=True)

            self.qr_image = qr.make_image(fill_color="black", back_color="white")
            self.display_qr_code()
            self.save_button.config(state=tk.NORMAL)
        else:
            messagebox.showwarning("Input Error", "Please enter some text or URL to generate a QR code.")
# Method to display the generated QR code on the canvas
    def display_qr_code(self):
        tk_image = ImageTk.PhotoImage(self.qr_image.resize((300, 300)))
        self.canvas.create_image(150, 150, image=tk_image)
        self.canvas.image = tk_image  # Keep a reference to avoid garbage collection
# Method to save the generated QR code to a file
    def save_qr_code(self):
        # Save the generated QR code to a file
        if self.qr_image is None:
            messagebox.showwarning("Save Error", "No QR code to save. Please generate one first.")
            return
# Open a file dialog to choose the save location
        file_path = filedialog.asksaveasfilename(defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
        # Save the QR code image
        if file_path:
            self.qr_image.save(file_path)
            messagebox.showinfo("Save Successful", f"QR code saved to {os.path.basename(file_path)}")
# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeApp(root)
    root.mainloop()