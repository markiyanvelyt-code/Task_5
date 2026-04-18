import tkinter as tk
import webbrowser


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Перехід на сайт")

        # --- поле для сайту ---
        tk.Label(root, text="Введіть URL сайту:").pack()
        self.url_entry = tk.Entry(root, width=50)
        self.url_entry.pack()

        # --- поле для слова ---
        tk.Label(root, text="Введіть слово (необов’язково):").pack()
        self.word_entry = tk.Entry(root, width=50)
        self.word_entry.pack()

        # --- кнопка пошуку ---
        tk.Button(root, text="Пошук", command=self.open_site).pack(pady=10)

    def open_site(self):
        url = self.url_entry.get()

        if not url:
            return

        # якщо користувач не ввів http
        if not url.startswith("http"):
            url = "https://" + url

        webbrowser.open(url)


# --- запуск ---
root = tk.Tk()
app = App(root)
root.mainloop()