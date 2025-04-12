"""設定ダイアログ"""

import tkinter as tk
import tkinter.ttk as ttk
from tkinter.font import Font
from tkinter import messagebox
from core.by import By as MyBy
from core.config import Config
import keyring


class SettingsDialog(object):

    master = None
    config = None

    def __init__(self):
        self.config = Config()

    def show(self, parent, master):

        """ダイアログの表示"""
        self.parent = parent
        self.master = master

        title = "Settings"

        self.dlg = tk.Toplevel()
        self.dlg.title(title)
        self.set_center_position(window_width=500, window_height=150)

        # モーダルにする設定
        self.dlg.grab_set()  # モーダルにする
        self.dlg.focus_set()  # フォーカスを新しいウィンドウをへ移す
        self.dlg.transient(master)  # タスクバーに表示しない

        config_username = self.config.get_certification_id(MyBy.CONFIG_IQVIA)
        username = config_username if config_username is not None else "mari.murata@agc.com"
        config_password = keyring.get_password(MyBy.CONFIG_IQVIA, username)
        password = config_password if config_password is not None else "Procure12@"

        self.txt_iqvia_id, self.txt_iqvia_pass = self.disp_certification(
            x=10, y=20, label_text="IQVIA", id=username, password=password
        )

        self.disp_button_save()

    def disp_button_save(self, x: int = 200, y: int = 100):
        """保存ボタン初期表示"""
        font = Font(family="Meiryo UI", size=12)
        self.btn_test_email = tk.Button(
            self.dlg, text="Save", command=lambda: self.click_btn_save()
        )
        self.btn_test_email.configure(font=font)
        self.btn_test_email.place(x=x, y=y, width=100, height=30)

    def click_btn_save(self):
        """保存ボタンクリック時処理"""

        # 入力チェック
        iqvia_username = self.txt_iqvia_id.get()
        if iqvia_username is None or iqvia_username == "":
            messagebox.showerror(title="Save", message="Please enter the IQVIA ID")
            return
        iqvia_password = self.txt_iqvia_pass.get()
        if iqvia_password is None or iqvia_password == "":
            messagebox.showerror(
                title="Save", message="Please enter the IQVIA PASSWORD"
            )
            return

        # 保存
        self.config.set_certification_id(MyBy.CONFIG_IQVIA, iqvia_username)
        self.config.save()

        # 資格情報保存（資格情報マネージャーで確認可能）
        keyring.set_password(MyBy.CONFIG_IQVIA, iqvia_username, iqvia_password)

        self.dlg.destroy()

        return

    def disp_certification(
        self, x: int, y: int, label_text: str, id: str, password: str
    ):

        BRANK = 10
        """ラベル表示"""
        font = Font(family="Meiryo UI", size=10, weight="bold")

        width = 80
        label = ttk.Label(self.dlg, text=label_text)
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

        font = Font(family="Meiryo UI", size=10)

        x += width
        width = 25
        label = ttk.Label(self.dlg, text="ID")
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

        x += width + BRANK
        width = 120
        txt_id = tk.Entry(master=self.dlg)
        #        txt_id.insert(1.0, id)
        if id is not None:
            txt_id.insert(0, id)
        txt_id.configure(font=font)
        txt_id.place(x=x, y=y, width=width, height=25)

        x += width + (BRANK * 2)
        width = 80
        label = ttk.Label(self.dlg, text="PASSWORD")
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

        x += width + BRANK
        width = 120
        txt_pass = tk.Entry(master=self.dlg, show="*")
        if password is not None:
            txt_pass.insert(0, password)
        txt_pass.configure(font=font)
        txt_pass.place(x=x, y=y, width=width, height=25)

        return txt_id, txt_pass

    def disp_label(self, x: int, y: int, text: str, width: int = 100):
        """ラベル表示"""
        font = Font(family="Meiryo UI", size=10)

        label = ttk.Label(self.dlg, text=text)
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

    def set_center_position(self, window_width: int = 300, window_height: int = 200):
        """ウィンドウを中央に表示"""
        ww = self.dlg.winfo_screenwidth()
        lw = window_width
        wh = self.dlg.winfo_screenheight()
        lh = window_height
        self.dlg.geometry(
            str(lw)
            + "x"
            + str(lh)
            + "+"
            + str(int(ww / 2 - lw / 2))
            + "+"
            + str(int(wh / 2 - lh / 2))
        )


def main():
    pass


if __name__ == "__main__":
    main()
