"""設定ダイアログ"""

import re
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
        self.set_center_position(window_width=500, window_height=200)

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

        IP = keyring.get_password(MyBy.CONFIG_PROXY, MyBy.PROXY_IP)
        proxy_ip = IP if IP is not None else "0.0.0.0"

        PORT = keyring.get_password(MyBy.CONFIG_PROXY, MyBy.PROXY_PORT)
        proxy_port = PORT if PORT is not None else "0000"

        # Admin_Info = keyring.get_password(MyBy.CONFIG_PROXY, username)
        # proxy_admin = Admin_Info if Admin_Info is not None else "@satellite"

        # p_pw = keyring.get_password(MyBy.CONFIG_PROXY, username)
        # proxy_pw = p_pw if p_pw is not None else "satellite"

        self.txt_ip, self.txt_port = self.disp_proxy(
            x=10, y=60, label_text="Proxy", IP=proxy_ip, PORT=proxy_port
        )

        self.disp_button_save()

    def disp_button_save(self, x: int = 200, y: int = 150):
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
        if not re.match(r'^(\w|\.|\_|\-)+[@](\w|\_|\-|\.)+[.]\w{2,3}$', iqvia_username):
            messagebox.showerror(title="Save", message="Please enter valid IQVIA ID")
            return
        iqvia_password = self.txt_iqvia_pass.get()
        if iqvia_password is None or iqvia_password == "":
            messagebox.showerror(
                title="Save", message="Please enter the IQVIA PASSWORD"
            )
            return
        txt_ip = self.txt_ip.get()
        if txt_ip is None or txt_ip == "":
            messagebox.showerror(
                title="Save", message="Please enter the Proxy HTTP"
            )
            return

        txt_port = self.txt_port.get()
        if txt_port is None or txt_port == "":
            messagebox.showerror(
                title="Save", message="Please enter the Proxy HTTPS"
            )
            return
        # txt_pw = self.txt_pw.get()
        # if txt_pw is None or txt_pw == "":
        #     messagebox.showerror(
        #         title="Save", message="Please enter the Proxy Password"
        #     )
        #     return
        # txt_admin = self.txt_admin.get()
        # if txt_admin is None or txt_admin == "":
        #     messagebox.showerror(
        #         title="Save", message="Please enter the Proxy Admin"
        #     )
        #     return

        # 保存
        self.config.set_certification_id(MyBy.CONFIG_IQVIA, iqvia_username)
        self.config.save()

        # 資格情報保存（資格情報マネージャーで確認可能）
        keyring.set_password(MyBy.CONFIG_IQVIA, iqvia_username, iqvia_password)
        keyring.set_password(MyBy.CONFIG_PROXY, MyBy.PROXY_IP, txt_ip)
        keyring.set_password(MyBy.CONFIG_PROXY, MyBy.PROXY_PORT, txt_port)
        # keyring.set_password(MyBy.CONFIG_IQVIA, iqvia_username, iqvia_password)
        # keyring.set_password(MyBy.CONFIG_PROXY, txt_ip, txt_post, txt_admin, txt_pw)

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
        width = 45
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

    def disp_proxy(
        self, x: int, y: int, label_text: str, IP: str, PORT: str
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
        width = 45
        label = ttk.Label(self.dlg, text="HTTP")
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

        # label = ttk.Label(self.dlg, text="ID")
        # label.configure(font=font)
        # label.place(x=x, y=y+40, width=width, height=25)

        x += width + BRANK
        txt_ip = self._extracted_from_disp_proxy_(IP, font)
        width = 120
        txt_ip = tk.Entry(master=self.dlg)
        if IP is not None:
            txt_ip.insert(0, IP)
        txt_ip.configure(font=font)
        txt_ip.place(x=x, y=y, width=width, height=25)

        # txt_admin = self._extracted_from_disp_proxy_(Admin, font)
        # txt_admin = tk.Entry(master=self.dlg)
        # if Admin is not None:
        #     txt_admin.insert(0, Admin)
        # txt_admin.configure(font=font)
        # txt_admin.place(x=x, y=y+40, width=width, height=25)

        x += width + (BRANK * 2)
        width = 80
        label = ttk.Label(self.dlg, text="HTTPS")
        label.configure(font=font)
        label.place(x=x, y=y, width=width, height=25)

        # label = ttk.Label(self.dlg, text="Password")
        # label.configure(font=font)
        # label.place(x=x, y=y+40, width=width, height=25)

        x += width + BRANK
        width = 120
        txt_port = tk.Entry(master=self.dlg)
        if PORT is not None:
            txt_port.insert(0, PORT)
        txt_port.configure(font=font)
        txt_port.place(x=x, y=y, width=width, height=25)

        # txt_pw = tk.Entry(master=self.dlg, show="*")
        # if PW is not None:
        #     txt_pw.insert(0, PW)
        # txt_pw.configure(font=font)
        # txt_pw.place(x=x, y=y+40, width=width, height=25)

        return txt_ip, txt_port

    # TODO Rename this here and in `disp_proxy`
    def _extracted_from_disp_proxy_(self, arg0, font):
        result = tk.Entry(master=self.dlg)
        #        txt_id.insert(1.0, id)
        if arg0 is not None:
            result.insert(0, arg0)
        result.configure(font=font)
        return result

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
