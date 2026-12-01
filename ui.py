from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image

from logic import PhraseCraftManager


class PhraseCraftGUI(ctk.CTk):
    FONTS = {
        "body": ("Segoe UI", 12, "normal"),
        "subheading": ("Segoe UI", 14, "normal"),
        "heading": ("Segoe UI", 22, "bold"),
        "button": ("Segoe UI", 12, "bold"),
        "chip": ("Segoe UI", 12, "bold"),
    }
    COLORS = {
        "background": "#F3F7FD",
        "card": "#FFFFFF",
        "stats": "#EAF2FF",
        "title": "#243B5A",
        "text": "#344B69",
        "muted": "#687B96",
        "primary": "#6B9FE8",
        "hover": "#548DDF",
        "border": "#C9DCF5",
        "chip": "#EAF2FF",
        "disabled": "#EEF2F7",
    }

    def __init__(self, manager: PhraseCraftManager):
        super().__init__()
        self.manager, self.session = manager, None
        self.selected_words, self.history, self.total_points = [], [], 0
        self.asset_dir = Path(__file__).resolve().parent / "assets"
        self.images = {}
        for key in ("mulai", "survival", "star", "trophy"):
            p = self.asset_dir / f"{key}.png"
            if p.exists():
                self.images[key] = ctk.CTkImage(
                    Image.open(p), size=(36, 36)
                )

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        self.title("PhraseCraft | Aplikasi Menyusun Kata")
        self.geometry("1080x790")
        self.minsize(820, 680)
        self.configure(fg_color=self.COLORS["background"])
        self.root = ctk.CTkFrame(self, fg_color="transparent")
        self.root.pack(fill="both", expand=True, padx=30, pady=24)
        self.show_start_screen()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def card(self, parent, color=None, **kw):
        return ctk.CTkFrame(
            parent,
            fg_color=color or self.COLORS["card"],
            corner_radius=16,
            border_width=1,
            border_color=self.COLORS["border"],
            **kw,
        )

    def label(self, parent, text, size=12, bold=False, color=None, **kw):
        return ctk.CTkLabel(
            parent,
            text=text,
            font=ctk.CTkFont(
                family=self.FONTS["heading" if bold else "body"][0],
                size=size,
                weight=self.FONTS["heading" if bold else "body"][2],
            ),
            text_color=color or self.COLORS["text"],
            **kw,
        )

    def button(self, parent, text, command, primary=False, image=None, width=150):
        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            image=image,
            compound="left",
            width=width,
            height=44,
            corner_radius=12,
            border_width=1,
            border_color=(
                self.COLORS["primary"] if primary else self.COLORS["border"]
            ),
            fg_color=self.COLORS["primary"] if primary else "white",
            hover_color=self.COLORS["hover"] if primary else self.COLORS["stats"],
            text_color="white" if primary else self.COLORS["title"],
            font=ctk.CTkFont(
                family=self.FONTS["button"][0],
                size=self.FONTS["button"][1],
                weight=self.FONTS["button"][2],
            ),
        )

    def header(self):
        row = ctk.CTkFrame(self.root, fg_color="transparent")
        row.pack(fill="x", pady=(0, 20))
        mark = self.card(row, self.COLORS["primary"])
        mark.pack(side="left", padx=(0, 14))
        self.label(mark, "P", 24, True, "white", width=54, height=54).pack(
            padx=3, pady=3
        )
        box = ctk.CTkFrame(row, fg_color="transparent")
        box.pack(side="left")
        self.label(box, "PhraseCraft", 24, True, self.COLORS["title"]).pack(
            anchor="w"
        )
        self.label(
            box,
            "Susun kalimat bahasa Inggris, satu kata demi satu kata.",
            11,
            color=self.COLORS["muted"],
        ).pack(anchor="w")

    def show_start_screen(self, preferred_level=None):
        self.clear()
        self.header()
        card = self.card(self.root)
        card.pack(fill="x", padx=150, pady=8)
        self.label(card, "Siap untuk bermain?", 22, True, self.COLORS["title"]).pack(
            pady=(26, 4)
        )
        self.label(
            card,
            "Pilih topik dan mode untuk memulai tantanganmu.",
            12,
            color=self.COLORS["muted"],
        ).pack(pady=(0, 20))
        self.label(card, "TOPIK / LEVEL", 11, True, self.COLORS["title"]).pack(
            anchor="w", padx=34
        )
        levels = list(self.manager.levels)
        self.level_var = ctk.StringVar(
            value=(
                preferred_level
                if preferred_level in levels
                else (levels[0] if levels else "")
            )
        )
        self.level_menu = ctk.CTkOptionMenu(
            card,
            values=levels,
            variable=self.level_var,
            width=520,
            height=44,
            corner_radius=10,
            fg_color=self.COLORS["stats"],
            button_color=self.COLORS["primary"],
            button_hover_color=self.COLORS["hover"],
            text_color=self.COLORS["title"],
            font=ctk.CTkFont(family="Segoe UI", size=12),
        )
        self.level_menu.pack(fill="x", padx=34, pady=(6, 18))
        self.label(card, "MODE PERMAINAN", 11, True, self.COLORS["title"]).pack(
            anchor="w", padx=34
        )
        self.mode_var = ctk.StringVar(value="Normal")
        self.mode = ctk.CTkSegmentedButton(
            card,
            values=["Normal", "Survival"],
            variable=self.mode_var,
            selected_color=self.COLORS["primary"],
            selected_hover_color=self.COLORS["hover"],
            unselected_color="white",
            text_color=self.COLORS["title"],
            font=ctk.CTkFont(family="Segoe UI", size=12),
        )
        self.mode.pack(fill="x", padx=34, pady=(8, 26))
        row = ctk.CTkFrame(self.root, fg_color="transparent")
        row.pack(pady=14)
        self.button(
            row, "Mulai Main", self.start_game, True, self.images.get("mulai"), 180
        ).pack(side="left", padx=7)
        self.button(
            row, "+  Tambah Materi", self.open_add_question_modal, width=190
        ).pack(side="left", padx=7)

    def start_game(self):
        self.session = self.manager.create_session(self.mode_var.get())
        if not self.session.start_level(self.level_var.get()):
            messagebox.showwarning("Peringatan", "Level tidak tersedia.")
            return
        self.show_game_screen()

    def show_game_screen(self):
        self.clear()
        self.selected_words = []
        self.history = []
        if self.session.is_game_over():
            return self.show_result_screen()
        top = ctk.CTkFrame(self.root, fg_color="transparent")
        top.pack(fill="x", pady=(0, 14))
        self.button(top, "←  Menu", self.show_start_screen, width=110).pack(
            side="left"
        )
        stats = self.card(top)
        stats.pack(side="right", padx=5)
        self.label(
            stats,
            f"{self.session.current_level}  |  SOAL "
            f"{self.session.current_index + 1}/{len(self.session.questions)}",
            12,
            True,
            self.COLORS["title"],
        ).pack(side="left", padx=14, pady=10)
        self.label(
            stats,
            f"★ {self.session.score} poin"
            + (
                f"   Nyawa: {self.session.lives}"
                if self.session.mode == "Survival"
                else ""
            ),
            12,
            True,
            self.COLORS["title"],
        ).pack(side="left", padx=12)
        q = self.card(self.root, self.COLORS["stats"])
        q.pack(fill="x", pady=(0, 17))
        self.label(
            q,
            self.session.get_current_question()["clue"],
            20,
            True,
            self.COLORS["title"],
            wraplength=900,
        ).pack(pady=22)
        self.label(self.root, "KALIMATMU", 11, True, self.COLORS["title"]).pack(
            anchor="w", pady=(0, 6)
        )
        self.answer = self.card(self.root)
        self.answer.pack(fill="x", pady=(0, 16))
        self.answer_chips = ctk.CTkFrame(self.answer, fg_color="transparent")
        self.answer_chips.pack(fill="x", padx=12, pady=14)
        self.render_answer()
        self.label(
            self.root, "PILIH POTONGAN KATA", 11, True, self.COLORS["title"]
        ).pack(anchor="w", pady=(0, 6))
        words = ctk.CTkScrollableFrame(
            self.root,
            height=150,
            fg_color="white",
            corner_radius=14,
            border_width=1,
            border_color=self.COLORS["border"],
        )
        words.pack(fill="x", pady=(0, 16))
        self.word_buttons = []
        for i, w in enumerate(self.session.get_shuffled_words()):
            b = ctk.CTkButton(
                words,
                text=w,
                width=max(70, len(w) * 10 + 25),
                height=40,
                corner_radius=10,
                border_width=1,
                border_color=self.COLORS["border"],
                fg_color=self.COLORS["chip"],
                hover_color=self.COLORS["border"],
                text_color=self.COLORS["title"],
                font=ctk.CTkFont(
                    family=self.FONTS["chip"][0],
                    size=self.FONTS["chip"][1],
                    weight=self.FONTS["chip"][2],
                ),
            )
            b.configure(
                command=lambda word=w, btn=b: self.pick_word(word, btn)
            )
            b.grid(row=i // 6, column=i % 6, padx=5, pady=5)
            self.word_buttons.append(b)
        actions = ctk.CTkFrame(self.root, fg_color="transparent")
        actions.pack(fill="x")
        self.button(
            actions, "↻ Reset Susunan", self.show_game_screen, width=165
        ).pack(side="left")
        self.undo_button = self.button(
            actions, "↶ Undo", self.undo_last_word, width=110
        )
        self.undo_button.configure(state="disabled")
        self.undo_button.pack(side="left", padx=8)
        self.button(
            actions,
            "Periksa Jawaban",
            self.submit_answer,
            True,
            self.images.get("star"),
            180,
        ).pack(side="right")

    def pick_word(self, word, button):
        self.selected_words.append(word)
        self.history.append((word, button))
        button.configure(
            state="disabled",
            fg_color=self.COLORS["disabled"],
            border_color=self.COLORS["border"],
            text_color=self.COLORS["muted"],
        )
        self.undo_button.configure(state="normal")
        self.render_answer()

    def undo_last_word(self):
        if not self.history:
            return
        _, b = self.history.pop()
        self.selected_words.pop()
        b.configure(
            state="normal",
            fg_color=self.COLORS["chip"],
            border_color=self.COLORS["border"],
            text_color=self.COLORS["title"],
        )
        self.undo_button.configure(
            state="normal" if self.history else "disabled"
        )
        self.render_answer()

    def render_answer(self):
        for child in self.answer_chips.winfo_children():
            child.destroy()
        if not self.selected_words:
            self.label(
                self.answer_chips,
                "Pilihan kata akan muncul di sini.",
                12,
                color=self.COLORS["muted"],
            ).pack(anchor="w", padx=8, pady=6)
            return
        for word in self.selected_words:
            ctk.CTkLabel(
                self.answer_chips,
                text=word,
                corner_radius=9,
                border_width=1,
                border_color=self.COLORS["border"],
                fg_color=self.COLORS["chip"],
                text_color=self.COLORS["title"],
                font=ctk.CTkFont(
                    family="Segoe UI", size=12, weight="bold"
                ),
                padx=14,
                pady=7,
            ).pack(side="left", padx=4, pady=3)

    def submit_answer(self):
        if not self.selected_words:
            messagebox.showinfo(
                "Info", "Pilih minimal satu kata terlebih dahulu."
            )
            return
        before = self.session.score
        ok, msg = self.session.check_answer(self.selected_words)
        if ok:
            self.total_points += self.session.score - before
        (messagebox.showinfo if ok else messagebox.showwarning)(
            "Hebat!" if ok else "Coba Lagi", msg
        )
        self.show_game_screen()

    def show_result_screen(self):
        self.clear()
        trophy = self.images.get("trophy")
        if trophy:
            ctk.CTkLabel(self.root, text="", image=trophy).pack(pady=(42, 8))
        self.label(self.root, "Level Selesai!", 30, True, self.COLORS["title"]).pack(
            pady=6
        )
        self.label(
            self.root,
            "Hebat! Kamu berhasil menyelesaikan level ini.",
            15,
            color=self.COLORS["text"],
        ).pack(pady=(0, 22))
        stats = self.card(self.root, self.COLORS["stats"])
        stats.pack(fill="x", padx=60, pady=10)
        for i, (name, val) in enumerate(
            (
                ("Skor Akhir", self.session.score),
                ("Poin Didapat", f"+{self.session.score}"),
                ("Total Poin", self.total_points),
            )
        ):
            cell = ctk.CTkFrame(stats, fg_color="transparent")
            cell.grid(row=0, column=i, sticky="nsew", padx=16, pady=22)
            stats.grid_columnconfigure(i, weight=1)
            self.label(cell, name, 12, color=self.COLORS["muted"]).pack()
            self.label(cell, str(val), 23, True, self.COLORS["title"]).pack(
                pady=4
            )
        row = ctk.CTkFrame(self.root, fg_color="transparent")
        row.pack(pady=20)
        self.button(
            row, "Main Lagi", self.start_game, True, self.images.get("mulai"), 180
        ).pack(side="left", padx=7)
        self.button(
            row, "Kembali ke Menu", self.show_start_screen, width=200
        ).pack(side="left", padx=7)

    def open_add_question_modal(self):
        modal = ctk.CTkToplevel(self)
        modal.title("Tambah Materi | PhraseCraft")
        modal.geometry("520x470")
        modal.configure(fg_color=self.COLORS["background"])
        modal.transient(self)
        modal.grab_set()
        form = self.card(modal)
        form.pack(fill="both", expand=True, padx=18, pady=18)
        self.label(form, "Tambah Materi", 22, True, self.COLORS["title"]).pack(
            pady=(20, 14)
        )
        fields = []
        for title, hint in (
            ("NAMA LEVEL / KATEGORI", self.level_var.get()),
            ("PETUNJUK BAHASA INDONESIA", "Contoh: Saya membaca buku"),
            ("KALIMAT BAHASA INGGRIS", "Contoh: I read a book"),
        ):
            self.label(form, title, 10, True, self.COLORS["title"]).pack(
                anchor="w", padx=30, pady=(7, 4)
            )
            e = ctk.CTkEntry(
                form,
                height=38,
                placeholder_text=hint if len(fields) > 0 else "",
                border_color=self.COLORS["border"],
                fg_color="white",
                text_color=self.COLORS["title"],
            )
            if not fields:
                e.insert(0, hint)
            e.pack(fill="x", padx=30)
            fields.append(e)

        def save():
            ok, msg = self.manager.add_question(*(e.get() for e in fields))
            if not ok:
                messagebox.showwarning("Belum tersimpan", msg, parent=modal)
                return
            messagebox.showinfo("Materi tersimpan", msg, parent=modal)
            level = fields[0].get()
            modal.destroy()
            self.show_start_screen(level)

        row = ctk.CTkFrame(form, fg_color="transparent")
        row.pack(fill="x", padx=30, pady=18)
        self.button(row, "Batal", modal.destroy, width=110).pack(
            side="right", padx=6
        )
        self.button(row, "Simpan Materi", save, True, width=160).pack(
            side="right"
        )
