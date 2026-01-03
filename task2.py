import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image

class ImageEncryptor:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Image Encryption Tool")
        self.root.geometry("500x350")

        self.image_path = StringVar()
        self.key = IntVar()

        self.build_ui()

    def build_ui(self):
        Label(self.root, text="Image Encryption using Pixel Manipulation",
              font=("Arial", 14, "bold")).pack(pady=10)

        Entry(self.root, textvariable=self.image_path, width=50).pack()
        Button(self.root, text="Browse Image", command=self.browse).pack(pady=5)

        Label(self.root, text="Encryption Key (1-255)").pack()
        Entry(self.root, textvariable=self.key).pack()

        Button(self.root, text="Encrypt Image", command=self.encrypt).pack(pady=10)
        Button(self.root, text="Decrypt Image", command=self.decrypt).pack()

    def browse(self):
        self.image_path.set(filedialog.askopenfilename())

    def process_image(self, mode):
        try:
            img = Image.open(self.image_path.get())
            pixels = img.load()
            width, height = img.size
            k = self.key.get()

            if k < 1 or k > 255:
                raise ValueError("Invalid Key")

            for x in range(width):
                for y in range(height):
                    r, g, b = pixels[x, y]

                    # XOR encryption
                    r ^= k
                    g ^= k
                    b ^= k

                    # Pixel swapping logic
                    pixels[x, y] = (g, b, r)

            output = f"{mode}_output.png"
            img.save(output)
            messagebox.showinfo("Success", f"{mode.capitalize()} Completed\nSaved as {output}")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def encrypt(self):
        self.process_image("encrypted")

    def decrypt(self):
        self.process_image("decrypted")

root = Tk()
ImageEncryptor(root)
root.mainloop()
