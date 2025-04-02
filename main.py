import tkinter as tk
from tkinter.font import Font
from tkinter import filedialog
from tkinter import ttk
import os
import sys
import subprocess


class MainDisplay:
    BACKGROUND_COLOR = "#ffe4c4"

    def __init__(self):
        self.root = tk.Tk()
        self.set_layout()

    def __del__(self):
        pass

    def disp_input_folder(self):
        file_path = filedialog.askopenfilename(
            initialdir=os.path.join(os.getcwd(), 'input'),
            title="Select a file",
            filetypes=[("Excel Files", "*.xlsx*")]
        )
        if file_path:
            print(f"Selected file: {file_path}")

    def disp_output_folder(self):
        dir_path = os.path.join(os.getcwd(), 'output')
        if not os.path.exists(dir_path):
            print(f"Folder not found: {dir_path}")
            return
        subprocess.Popen(f'explorer "{dir_path}"')

    def set_center_position(
        self,
        window_width: int = 700,
        window_height: int = 400
    ):
        ww = self.root.winfo_screenwidth()
        lw = window_width
        wh = self.root.winfo_screenheight()
        lh = window_height
        self.root.geometry(
            str(lw)
            + "x"
            + str(lh)
            + "+"
            + str(int(ww / 2 - lw / 2))
            + "+"
            + str(int(wh / 2 - lh / 2))
        )
        self.set_icon()

    def resource_path(self, relative_path):
        if hasattr(sys, '_MEIPASS'):
            return os.path.join(sys._MEIPASS, relative_path)
        return os.path.join(os.path.abspath("."), relative_path)

    def set_icon(self):
        self.root.iconbitmap(default=self.resource_path('favicon.ico'))

    def disp_window_title(self):
        self.root.title("Chemical Search")

    def set_layout(self):
        self.set_center_position(window_width=750, window_height=125)
        self.root.resizable(width=False, height=False)
        self.root.configure(bg=self.BACKGROUND_COLOR)
        self.disp_window_title()

        font = Font(family="Meiryo UI", size=11)

        self.btn1 = tk.Button(text="Execute", command=lambda: self.start())
        self.btn1.configure(font=font, bg="#ffff7a")
        self.btn1.place(x=20, y=20, width=80, height=60)

        self.btn2 = tk.Button(text="Cancel", command=lambda: self.stop())
        self.btn2.configure(font=font, bg="#ffff7a")
        self.btn2.place(x=110, y=20, width=80, height=60)

        font = Font(family="Meiryo UI", size=10)
        self.combo = ttk.Combobox(
            self.root, font=font, state="readonly", values=[
                "IQVIA",
                "Chemnet(CN)",
                "Chemnet(EN)",
                "Chemblink"
            ]
        )
        self.combo.current(0)
        self.combo.place(x=200, y=20, width=530, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.btn_input_files = tk.Button(
            text="Select Files", command=lambda: self.disp_input_folder()
        )
        self.btn_input_files.configure(
            font=font,
            bg="floralwhite",
            relief=tk.GROOVE
        )
        self.btn_input_files.place(x=200, y=55, width=130, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.btn_output_files = tk.Button(
            text="Export", command=lambda: self.disp_output_folder()
        )
        self.btn_output_files.configure(
            font=font,
            bg="floralwhite",
            relief=tk.GROOVE
        )
        self.btn_output_files.place(x=610, y=55, width=120, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.txt_result = tk.Text(self.root)
        self.txt_result.configure(state=tk.DISABLED, font=font)
        self.txt_result.place(x=20, y=90, width=710, height=25)
        self.set_result('Please click the "Execute" button.')

        self.set_button_normal()

        self.root.mainloop()

    def set_result(self, text):
        self.txt_result["state"] = tk.NORMAL
        self.txt_result.delete("1.0", tk.END)
        self.txt_result.insert("1.0", text)
        self.txt_result["state"] = tk.DISABLED
        self.root.update_idletasks()

    def set_button_normal(self):
        self.btn1["state"] = tk.NORMAL
        self.btn2["state"] = tk.DISABLED
        self.btn1.configure(bg="#ffff7a")
        self.btn2.configure(bg="lightgray")


def main():
    MainDisplay()  # Instantiate the class


if __name__ == "__main__":
    main()
