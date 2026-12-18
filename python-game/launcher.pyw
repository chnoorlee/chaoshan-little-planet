"""Two independent local sessions. Game code is loaded only on demand."""
import ctypes
import os
import sys
from concurrent.futures import ThreadPoolExecutor
import tkinter as tk
from tkinter import filedialog, messagebox

import game
import resources

PAPER = "#FAF2DC"
INK = "#37271D"
RUST = "#992D23"
TEAL = "#195955"
GOLD = "#BC8742"

# 双击 PLAY.cmd 会打开这个窗口。界面布局可以先略过，点击按钮后从 launch 开始看。
class Launcher:
    def __init__(self, root):
        self.root = root
        self.hosts = {}  # 按版本保存已启动的服务，再次点击可以复用。
        self.assets = None
        self.buttons = []
        self.worker = ThreadPoolExecutor(max_workers=1)
        self.note = tk.StringVar(value="两个版本的存档各自独立。玩游戏时，请别关掉这个窗口。")
        root.title("潮汕小星球   ·   选择游戏版本")
        root.configure(bg=PAPER)
        root.resizable(False, False)
        root.protocol("WM_DELETE_WINDOW", self.close)
        k = min(root.winfo_fpixels("1i") / 96, root.winfo_screenwidth() / 930,
                root.winfo_screenheight() / 600)
        def px(value):
            return round(k * value)

        def font(n, bold=False):
            return ("Microsoft YaHei UI", -px(n), "bold" if bold else "normal")

        top = tk.Canvas(root, bg=PAPER, width=px(820), height=px(188),
                        bd=0, highlightthickness=0)
        top.pack()
        def ink(draw, *xy, **kw):
            draw(*map(px, xy), **kw)
        for y in (18,22):
            ink(top.create_line, 30,y,790,y, fill=GOLD)
        for x in (84,145,675,736):
            y = 77 if x in (84,736) else 51
            ink(top.create_line, x,22,x,y+63, fill=RUST, width=px(2))
            ink(top.create_rectangle, x-10,y-3,x+10,y+48, fill=GOLD, outline="")
            ink(top.create_oval, x-21,y,x+21,y+45, fill=RUST, outline=RUST)
            ink(top.create_oval, x-12,y,x+12,y+45, outline="#E38043", width=px(1.2))
            ink(top.create_line, x-21,y+23,x+21,y+23,fill="#F4CB74",width=px(2))
        ink(top.create_text, 410,52,text="正 月  ·  营 老 爷  ·  晴",font=font(14,True),fill=RUST)
        ink(top.create_text, 410,106,text="潮汕小星球",font=("KaiTi",-px(55),"bold"),fill=INK)
        ink(top.create_text, 410,157,text="C H A O S H A N    /    L I T T L E    P L A N E T",
            font=("Consolas",-px(14),"bold"),fill="#774821")

        choices = tk.Frame(root, bg=PAPER)
        choices.pack(pady=(px(4),px(21)))
        for i,(edition,color,tag,title,sub,button) in enumerate((
            ("html", RUST, "01    HTML   /   JAVASCRIPT", "网页原版", "在浏览器标签页里玩原版游戏", "打开网页版"),
            ("python", TEAL, "02    PYTHON   /   WEBGL", "Python 版", "优先用独立窗口，玩法由 Python 控制", "启动 Python 版"))):
            box = tk.Frame(choices, bg="#FFFCF3", highlightbackground="#D3BE93",
                           highlightthickness=1, padx=px(24), pady=px(19))
            box.grid(row=0,column=i,padx=px(10))
            def label(text,face,tint):
                tk.Label(box,text=text,bg="#FFFCF3",fg=tint,font=face,anchor="w",
                         padx=0,pady=0).pack(fill="x")
            label(tag,("Consolas",-px(15),"bold"),color)
            label(title,font(25,True),INK)
            label(sub,font(15), "#664D36")
            strip = tk.Frame(box,width=px(300),height=px(19),bg="#FFFCF3")
            strip.pack()
            btn = tk.Button(box,text=button,command=lambda key=edition: self.launch(key),  # 用默认参数记住当前按钮的版本。
                            font=font(17,True),bg=color,fg="white",activebackground=INK,
                            activeforeground="white",cursor="hand2",relief="flat",borderwidth=0,pady=px(10))
            btn.pack(fill="x")
            self.buttons.append(btn)
            btn.bind("<Return>",lambda event: event.widget.invoke())
            if edition == "python":
                btn.focus_set()
        tk.Label(root, text="原作  Maker Jackie     /     Game Jam Edition     /     本地课堂演示",
                 font=font(13), fg="#785835", bg=PAPER).pack(pady=(0,px(16)))
        tk.Label(root,textvariable=self.note,bg="#ECE0C6",fg=INK,font=font(14),
                 pady=px(12)).pack(fill="x")
        root.update_idletasks()
        x=(root.winfo_screenwidth()-root.winfo_reqwidth())//2
        y=(root.winfo_screenheight()-root.winfo_reqheight())//2
        root.geometry(f"+{max(x,0)}+{max(y,0)}")
    # 首次点击先读取本地资源，缺文件时再让玩家选择下载或导入。
    def launch(self, edition):
        if self.assets is None:
            try:
                self.assets = game.original_files()
            except FileNotFoundError:
                choice = messagebox.askyesnocancel(
                    "首次运行 · 准备游戏资源",
                    "要从 GitHub 下载游戏资源吗？仅供本地演示，请遵守原作 NOTICE.md。\n\n"
                    "选“是”下载指定版本（约 28 MB）\n"
                    "选“否”导入电脑里已有的游戏压缩包\n"
                    "选“取消”返回启动器", parent=self.root)
                if choice is None:
                    return
                source = None
                if not choice:
                    source = filedialog.askopenfilename(
                        parent=self.root, title="选择原版 test_local.zip 或仓库的 ZIP 压缩包",
                        filetypes=[("ZIP", "*.zip")])
                    if not source:
                        return
                self.prepare(edition, "game", source)
                return
            except Exception as exc:
                messagebox.showerror("无法读取原作资源", str(exc), parent=self.root)
                return
        self.start_game(edition)
    # 把下载与校验交给后台线程，避免窗口在等待期间卡住。
    def prepare(self, edition, kind, source=None):
        for button in self.buttons:
            button.configure(state="disabled")
        self.note.set("正在准备并校验资源，请稍候…")
        job = self.worker.submit(resources.install, kind, source)

        def done():
            if not job.done():
                self.root.after(150, done)  # 150 毫秒后再检查一次，期间窗口仍能响应操作。
                return
            for button in self.buttons:
                button.configure(state="normal")
            try:
                data = job.result()
            except Exception as exc:
                self.note.set("资源准备失败，请查看错误提示后重试。")
                messagebox.showerror("未能准备资源", str(exc), parent=self.root)
                return
            if kind == "game":
                self.assets = data
            self.start_game(edition)

        self.root.after(150, done)
    # 先启动本地服务，再打开它提供的网址。关闭启动器时，close 会停止这些服务。
    def start_game(self, edition):
        try:
            if edition not in self.hosts:
                try:
                    server = game.Host(edition, assets=self.assets)
                except FileNotFoundError as exc:
                    if edition == "python" and "runtime" in str(exc):
                        if messagebox.askyesno("Python 运行环境", "还需要 Pyodide 才能运行 Python 版。现在从 GitHub 发布页下载并校验吗？", parent=self.root):
                            self.prepare(edition, "runtime")
                        return
                    raise
                except OSError as exc:
                    if exc.errno not in (48, 98, 10048):
                        raise
                    server = game.Host(edition, port=0, assets=self.assets)  # 端口被占用，传 0 让系统分配。
                server.start()
                self.hosts[edition] = server
            server = self.hosts[edition]
            if server.server_port == game.PORT[edition]:
                self.note.set("游戏已启动。玩完再关这个窗口，以免游戏无法继续加载。")
            else:
                self.note.set("默认端口已被占用，已改用临时端口。这次的存档和原来的分开保存。")
            game.open_window(server.url, desktop=edition == "python")
        except Exception as exc:
            messagebox.showerror("无法启动游戏", str(exc),parent=self.root)

    def close(self):
        self.worker.shutdown(wait=False, cancel_futures=True)
        for host in self.hosts.values():
            host.stop()
        self.root.destroy()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        game.main()
        raise SystemExit
    if os.name=="nt":
        ctypes.windll.user32.SetProcessDPIAware()
    root = tk.Tk()
    root.withdraw()
    app = Launcher(root)
    root.deiconify()
    root.mainloop()  # 等待点击、键盘和关闭窗口等事件。
