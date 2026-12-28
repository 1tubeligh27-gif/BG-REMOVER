import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import rembg


def selection():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")]
    )
    if file_path:
        iimg.delete(0, tk.END)
        iimg.insert(0, file_path)


def iprocessing():
    i_path = iimg.get()
    if not i_path:
        messagebox.showwarning("Warning", "Please select an image first.")
        return

    process_btn.config(state="disabled", text="Processing...")
    page.update()

    try:
        img = Image.open(i_path)
        output = rembg.remove(img)

        
        global result_image
        result_image = output

        preview = output.copy()
        preview.thumbnail((300, 300))
        photo = ImageTk.PhotoImage(preview)
        resulttext.config(image=photo, text="")
        resulttext.image = photo

        save_btn.config(state="normal")
        messagebox.showinfo("Done", "Background removed! Click Save to store it.")
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        process_btn.config(state="normal", text="Remove Background")


def save_result():
    if result_image is None:
        messagebox.showwarning("Warning", "No result to save yet.")
        return

    saveimg = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )
    if saveimg:
        result_image.save(saveimg)
        messagebox.showinfo("Saved", "Image saved successfully!")


page = tk.Tk()
page.title("BACKGROUND REMOVER")
page.geometry("600x750")
page.config(bg="#0a0a0a")

result_image = None
Ins = tk.Label(
    page,
    text=(
        "THIS IS A SIMPLE BACKGROUND REMOVER\n\n"
        "1:CLICK ON BROWSE AND SELECT THE IMAGE\n\n"
        "2:THIS SOFTWARE WILL TRY TO REMOVE BG AND WILL PROVIDE A PREVIEW\n\n"
        "3:SAVE IT BY CLICKING ON THE SAVE BUTTON"
    ),
    justify="left"
    
)
Ins.pack(pady=10)


text = tk.Label(
    page, text="UPLOAD THE IMAGE TO REMOVE BACKGROUND \n" 
    "ONLY .png .jpg .jpeg .webp ",
    bg="#0a0a0a", fg="#39FF14", font=("Segoe UI", 12, "bold"),
)
text.pack(pady=10)

iimg = tk.Entry(page, width=50, bg="#111111", fg="#39FF14",
                insertbackground="#39FF14")
iimg.pack(pady=5)

select_btn = tk.Button(
    page, text="Browse", command=selection,
    bg="#39FF14", fg="#000000", activebackground="#2ecc10",
    relief="flat", padx=10, pady=5,
)
select_btn.pack(pady=5)

process_btn = tk.Button(
    page, text="Remove Background", command=iprocessing,
    bg="#FF10F0", fg="#000000", activebackground="#cc0dc0",
    relief="flat", padx=10, pady=5,
)
process_btn.pack(pady=15)

resultboxx = tk.Frame(
    page, bg="#1a1a1a", width=320, height=320,
    highlightbackground="#39FF14", highlightthickness=2,
)
resultboxx.pack(pady=10)
resultboxx.pack_propagate(False)

resulttext = tk.Label(
    resultboxx, text="HERE IS THE RESULT",
    bg="#1a1a1a", fg="#666666", font=("Segoe UI", 10),
)
resulttext.pack(expand=True, fill="both")

save_btn = tk.Button(
    page, text="Save Result", command=save_result,
    bg="#00FFFF", fg="#000000", activebackground="#00cccc",
    relief="flat", padx=10, pady=5, state="disabled",
)
save_btn.pack(pady=10)

page.mainloop()