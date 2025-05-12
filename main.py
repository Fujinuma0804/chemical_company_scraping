import pip_system_certs.wrapt_requests
import csv
import tkinter as tk
from tkinter.font import Font
from tkinter import filedialog
from tkinter import ttk
import os
from core.by import By
from core.app_state import State
from core.casno_list import CasnoList
from scraper.scraper import Scraper
from settings_dialog import SettingsDialog


class MainDisplay:

    file_path = "./input/casno_list.xlsx"
    BACKGROUND_COLOR = "#ffe4c4"

    def __init__(self):
        self.root = tk.Tk()
        self.state = State.INITIAL
        self.set_layout()

    def __del__(self):
        pass

    def callback_scraper(self, result):
        print(result)
        self.set_result(f"{self.combo.get()}:{result}")
        if result == "Completed!!!":
            self.state = State.FINISH
            self.set_state()

    def start(self):
        self.state = State.RUNNING
        self.set_state()
        cl = CasnoList(file_url=self.file_path)
        if self.combo.get() == "All":
            casno_list = cl.get_all_casno_list()
        else:
            casno_list = cl.get_casno_list(self.combo.get())
        scraper = Scraper(
            casno_list=casno_list,
            target_name=self.combo.get(),
            cb=self.callback_scraper,
        )
        self.scrape_data = scraper.start()

    def stop(self):
        self.state = State.FINISH
        self.set_state()

    def disp_settings(self):
        sd = SettingsDialog()
        sd.show(self, self.root)

    def disp_input_folder(self):
        self.file_path = filedialog.askopenfilename(
            initialdir=os.path.join(os.getcwd(), "input"),
            title="Select a file",
            filetypes=[("Excel Files", "*.xlsx*")],
        )
        if self.file_path:
            print(f"Selected file: {self.file_path}")
            self.state = State.IMPORT
            self.set_state()

    def disp_output_folder(self):
        if file_path := filedialog.asksaveasfilename(
            initialdir=os.path.join(os.getcwd(), "output"),
            title="Save CSV File",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
        ):
            try:
                with open(file_path, "w", newline="", encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    # Get the header from scraper.all_data if available, otherwise use a default
                    header = [
                        "By",
                        "CAS",
                        "Main Name",
                        "Sub Name",
                        "Company",
                        "Country",
                        "Phone",
                        "Email",
                        "Website",
                    ]
                    writer.writerow(header)
                    # Write the data rows, skipping the header if it was taken from all_data
                    for row in self.scrape_data[0 if self.scrape_data else 0:]:
                        writer.writerow(row)
                self.set_result(f"CSV file saved to: {file_path}")
            except Exception as e:
                self.set_result(f"Error saving CSV: {e}")
        else:
            self.set_result("CSV file save cancelled.")

        self.state = State.EXPORT
        self.set_state()

    def set_center_position(self, window_width: int = 700, window_height: int = 400):
        # sourcery skip: move-assign-in-block, use-fstring-for-concatenation

        ww = self.root.winfo_screenwidth()
        wh = self.root.winfo_screenheight()
        lh = window_height
        lw = window_width
        self.root.geometry(
            (f"{lw}x{lh}+{int(ww / 2 - lw / 2)}" + "+") + str(int(wh / 2 - lh / 2))
        )

    def disp_window_title(self):
        self.root.title("Chemical Search")

    def set_layout(self):
        self.set_center_position(window_width=750, window_height=125)
        self.root.resizable(width=False, height=False)
        self.root.configure(bg=self.BACKGROUND_COLOR)
        self.disp_window_title()

        font = Font(family="Meiryo UI", size=11)

        self.btn_excute = tk.Button(text="Execute", command=lambda: self.start())
        self.btn_excute.configure(font=font)
        self.btn_excute.place(x=20, y=20, width=80, height=60)

        self.btn_cancel = tk.Button(text="Cancel", command=lambda: self.stop())
        self.btn_cancel.configure(font=font)
        self.btn_cancel.place(x=110, y=20, width=80, height=60)

        font = Font(family="Meiryo UI", size=10)
        self.combo = ttk.Combobox(
            self.root,
            font=font,
            state="readonly",
            values=[
                By.SITE_NAME_ALL,
                By.SITE_NAME_IQVIA,
                By.SITE_NAME_CHEME,
                By.SITE_NAME_ECHEM,
                By.SITE_NAME_ECHA,
            ],
        )
        self.combo.current(0)
        self.combo.place(x=200, y=20, width=530, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.btn_input_files = tk.Button(
            text="Select Files", command=lambda: self.disp_input_folder()
        )
        self.btn_input_files.configure(font=font, bg="floralwhite", relief=tk.GROOVE)
        self.btn_input_files.place(x=200, y=55, width=130, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.btn_output_files = tk.Button(
            text="Export", command=lambda: self.disp_output_folder()
        )
        self.btn_output_files.configure(font=font, bg="floralwhite", relief=tk.GROOVE)
        self.btn_output_files.place(x=610, y=55, width=120, height=25)

        self.btn_settings = tk.Button(
            text="Settings", command=lambda: self.disp_settings()
        )
        self.btn_settings.configure(font=font, bg="#ffff7a", relief=tk.GROOVE)
        self.btn_settings.place(x=480, y=55, width=120, height=25)

        font = Font(family="Meiryo UI", size=10)
        self.txt_result = tk.Text(self.root)
        self.txt_result.configure(state=tk.DISABLED, font=font)
        self.txt_result.place(x=20, y=90, width=710, height=25)
        self.set_result('Please click the "Execute" button.')

        self.set_state()

        self.root.mainloop()

    def set_result(self, text):
        self.txt_result["state"] = tk.NORMAL
        self.txt_result.delete("1.0", tk.END)
        self.txt_result.insert("1.0", text)
        self.txt_result["state"] = tk.DISABLED
        self.root.update_idletasks()

    def set_state(self):
        if self.state == State.INITIAL:
            self.btn_excute["state"] = tk.NORMAL
            self.btn_excute.configure(bg="#ffff7a")
            self.btn_cancel["state"] = tk.DISABLED
            self.btn_cancel.configure(bg="lightgray")
            self.btn_input_files["state"] = tk.NORMAL
            self.btn_input_files.configure(bg="#ffff7a")
            self.btn_output_files["state"] = tk.DISABLED
            self.btn_output_files.configure(bg="lightgray")
        if self.state == State.IMPORT:
            self.btn_excute["state"] = tk.NORMAL
            self.btn_excute.configure(bg="#ffff7a")
            self.btn_output_files["state"] = tk.DISABLED
            self.btn_output_files.configure(bg="lightgray")
        if self.state == State.RUNNING:
            self.btn_excute["state"] = tk.DISABLED
            self.btn_excute.configure(bg="lightgray")
            self.btn_cancel["state"] = tk.NORMAL
            self.btn_cancel.configure(bg="#ffff7a")
            self.btn_input_files["state"] = tk.DISABLED
            self.btn_input_files.configure(bg="lightgray")
            self.btn_output_files["state"] = tk.DISABLED
            self.btn_output_files.configure(bg="lightgray")
        if self.state == State.FINISH:
            self.btn_excute["state"] = tk.NORMAL
            self.btn_excute.configure(bg="#ffff7a")
            self.btn_cancel["state"] = tk.DISABLED
            self.btn_cancel.configure(bg="lightgray")
            self.btn_input_files["state"] = tk.NORMAL
            self.btn_input_files.configure(bg="#ffff7a")
            self.btn_output_files["state"] = tk.NORMAL
            self.btn_output_files.configure(bg="#ffff7a")
        if self.state == State.EXPORT:
            self.btn_input_files["state"] = tk.NORMAL
            self.btn_input_files.configure(bg="#ffff7a")
            self.btn_excute["state"] = tk.NORMAL
            self.btn_excute.configure(bg="#ffff7a")
            self.btn_output_files["state"] = tk.DISABLED
            self.btn_output_files.configure(bg="lightgray")


def main():
    MainDisplay()  # Instantiate the class


if __name__ == "__main__":
    main()
