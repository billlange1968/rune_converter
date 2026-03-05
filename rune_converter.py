"""
WRL
2026-03-05

English to Runes Converter - A Python GUI Application
Converts English text to Elder Futhark runes using tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox

# Elder Futhark rune mapping
RUNE_MAP = {
    'A': 'ᚨ', 'B': 'ᛒ', 'C': 'ᚲ', 'D': 'ᛞ', 'E': 'ᛖ',
    'F': 'ᚠ', 'G': 'ᚷ', 'H': 'ᚺ', 'I': 'ᛁ', 'J': 'ᛃ',
    'K': 'ᚲ', 'L': 'ᛚ', 'M': 'ᛗ', 'N': 'ᚾ', 'O': 'ᛟ',
    'P': 'ᛈ', 'Q': 'ᚲ', 'R': 'ᚱ', 'S': 'ᛊ', 'T': 'ᛏ',
    'U': 'ᚢ', 'V': 'ᚹ', 'W': 'ᚹ', 'X': 'ᚲᛊ', 'Y': 'ᛇ',
    'Z': 'ᛉ',
    '0': '᛬', '1': 'ᚠ', '2': 'ᚢ', '3': 'ᚦ', '4': 'ᚨ',
    '5': 'ᚱ', '6': 'ᚲ', '7': 'ᚷ', '8': 'ᚹ', '9': 'ᚺ',
    ' ': ' ', '.': '᛫', ',': '᛫', '!': '᛫', '?': '᛫',
    '-': '᛬', ':': '᛬', ';': '᛬',
}

# Reverse map for runes back to English (approximate)
REVERSE_RUNE_MAP = {
    'ᚨ': 'A', 'ᛒ': 'B', 'ᚲ': 'K', 'ᛞ': 'D', 'ᛖ': 'E',
    'ᚠ': 'F', 'ᚷ': 'G', 'ᚺ': 'H', 'ᛁ': 'I', 'ᛃ': 'J',
    'ᛚ': 'L', 'ᛗ': 'M', 'ᚾ': 'N', 'ᛟ': 'O', 'ᛈ': 'P',
    'ᚱ': 'R', 'ᛊ': 'S', 'ᛏ': 'T', 'ᚢ': 'U', 'ᚹ': 'W',
    'ᛇ': 'Y', 'ᛉ': 'Z', ' ': ' ', '᛫': '.', '᛬': '-',
}


def english_to_runes(text):
    """Convert English text to Elder Futhark runes."""
    result = []
    for char in text.upper():
        result.append(RUNE_MAP.get(char, char))
    return ''.join(result)


def runes_to_english(text):
    """Convert Elder Futhark runes back to English (approximate)."""
    result = []
    for char in text:
        result.append(REVERSE_RUNE_MAP.get(char, char))
    return ''.join(result)


class RuneConverterApp:
    """Main application class for the Rune Converter GUI."""

    def __init__(self, root):
        self.root = root
        self.root.title("⚔ Elder Futhark Rune Converter ⚔")
        self.root.geometry("750x680")
        self.root.resizable(True, True)
        self.root.configure(bg="#1a1a2e")

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self._configure_styles()
        self._build_ui()

    def _configure_styles(self):
        """Set up custom ttk styles for a dark Norse theme."""
        self.style.configure("Title.TLabel",
                             background="#1a1a2e", foreground="#e6c65a",
                             font=("Segoe UI", 20, "bold"))
        self.style.configure("Sub.TLabel",
                             background="#1a1a2e", foreground="#8888aa",
                             font=("Segoe UI", 9))
        self.style.configure("Section.TLabel",
                             background="#1a1a2e", foreground="#c0c0d0",
                             font=("Segoe UI", 11, "bold"))
        self.style.configure("Rune.TLabel",
                             background="#16213e", foreground="#e6c65a",
                             font=("Segoe UI Symbol", 13))
        self.style.configure("Action.TButton",
                             font=("Segoe UI", 11, "bold"),
                             padding=(16, 8))
        self.style.map("Action.TButton",
                       background=[("active", "#e6c65a"), ("!active", "#c9a836")],
                       foreground=[("active", "#1a1a2e"), ("!active", "#1a1a2e")])
        self.style.configure("Small.TButton",
                             font=("Segoe UI", 9),
                             padding=(8, 4))
        self.style.configure("TFrame", background="#1a1a2e")

    def _build_ui(self):
        """Construct all UI elements."""
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Title ---
        ttk.Label(main_frame, text="ᚠ Elder Futhark Rune Converter ᚠ",
                  style="Title.TLabel").pack(pady=(0, 2))
        ttk.Label(main_frame, text="Translate English text into ancient Norse runes",
                  style="Sub.TLabel").pack(pady=(0, 14))

        # --- Input Section ---
        ttk.Label(main_frame, text="English Text", style="Section.TLabel").pack(anchor="w")
        self.input_text = tk.Text(main_frame, height=5, wrap=tk.WORD,
                                  font=("Consolas", 13),
                                  bg="#16213e", fg="#e0e0e0",
                                  insertbackground="#e6c65a",
                                  selectbackground="#e6c65a",
                                  selectforeground="#1a1a2e",
                                  relief="flat", padx=10, pady=8)
        self.input_text.pack(fill=tk.X, pady=(4, 8))
        self.input_text.bind("<KeyRelease>", self._on_key_release)

        # --- Buttons ---
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=6)

        ttk.Button(btn_frame, text="▼  Convert to Runes  ▼",
                   style="Action.TButton",
                   command=self._convert_to_runes).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(btn_frame, text="▲  Convert to English  ▲",
                   style="Action.TButton",
                   command=self._convert_to_english).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_frame, text="Clear",
                   style="Small.TButton",
                   command=self._clear_all).pack(side=tk.RIGHT, padx=(6, 0))
        ttk.Button(btn_frame, text="Copy Runes",
                   style="Small.TButton",
                   command=self._copy_runes).pack(side=tk.RIGHT, padx=6)

        # --- Output Section ---
        ttk.Label(main_frame, text="Runes", style="Section.TLabel").pack(anchor="w", pady=(8, 0))
        self.output_text = tk.Text(main_frame, height=5, wrap=tk.WORD,
                                   font=("Segoe UI Symbol", 18),
                                   bg="#16213e", fg="#e6c65a",
                                   insertbackground="#e6c65a",
                                   selectbackground="#e6c65a",
                                   selectforeground="#1a1a2e",
                                   relief="flat", padx=10, pady=8)
        self.output_text.pack(fill=tk.X, pady=(4, 12))

        # --- Reference Chart ---
        ttk.Label(main_frame, text="Rune Reference Chart",
                  style="Section.TLabel").pack(anchor="w", pady=(4, 4))

        chart_frame = tk.Frame(main_frame, bg="#16213e", padx=10, pady=10)
        chart_frame.pack(fill=tk.X)

        cols = 9
        for idx, (letter, rune) in enumerate(
                [(k, v) for k, v in RUNE_MAP.items() if k.isalpha()]):
            row, col = divmod(idx, cols)
            cell = tk.Frame(chart_frame, bg="#16213e", padx=4, pady=2)
            cell.grid(row=row, column=col, sticky="nsew")
            tk.Label(cell, text=rune, font=("Segoe UI Symbol", 16),
                     bg="#16213e", fg="#e6c65a").pack()
            tk.Label(cell, text=letter, font=("Consolas", 9),
                     bg="#16213e", fg="#8888aa").pack()

        for c in range(cols):
            chart_frame.columnconfigure(c, weight=1)

    # ---- Actions ----

    def _on_key_release(self, event=None):
        """Live-convert as the user types."""
        text = self.input_text.get("1.0", tk.END).strip()
        self.output_text.delete("1.0", tk.END)
        if text:
            self.output_text.insert("1.0", english_to_runes(text))

    def _convert_to_runes(self):
        """Convert the English input to runes."""
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showinfo("Info", "Please enter some English text first.")
            return
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", english_to_runes(text))

    def _convert_to_english(self):
        """Convert runes in the output box back to English."""
        runes = self.output_text.get("1.0", tk.END).strip()
        if not runes:
            messagebox.showinfo("Info", "Please enter some runes in the output box first.")
            return
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", runes_to_english(runes))

    def _copy_runes(self):
        """Copy the rune output to the clipboard."""
        runes = self.output_text.get("1.0", tk.END).strip()
        if runes:
            self.root.clipboard_clear()
            self.root.clipboard_append(runes)
            messagebox.showinfo("Copied", "Runes copied to clipboard!")

    def _clear_all(self):
        """Clear both text boxes."""
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = RuneConverterApp(root)
    root.mainloop()
