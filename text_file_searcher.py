# Note: tkinter might not be available in certain restricted environments.
try:
    import os
    import subprocess
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    from datetime import datetime
except ModuleNotFoundError as e:
    raise ImportError("Required module 'tkinter' is not available. This application requires a GUI environment with tkinter installed.") from e


class TextFileSearcher:
    def __init__(self, root):
        self.root = root
        self.root.title("Text File Searcher")
        self.file_paths = []
        self.highlighted_files = set()
        self.current_search_string = ""
        self.encoding_cache = {}

        # Accent color state
        self.accent_color = "#2f6fed"  # default blue

        # Metadata
        self.build_number = "1.2.0"
        self.version = "Release 1.2"
        self.build_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.author = "Hexatech Solutions"

        # Window layout
        self.root.geometry("900x550")
        self.root.minsize(750, 450)
        self.root.grid_rowconfigure(4, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        # Styles
        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass  # fallback

        self.base_bg = "#f4f6fb"
        self.base_fg = "#333333"
        self.header_color = "#1f3b73"
        self.list_bg = "#ffffff"
        self.list_fg = "#333333"

        self.setup_styles()
        self.setup_gui()
        self.setup_context_menu()
        self.setup_menu_bar()
        self.apply_accent()

    def setup_styles(self):
        self.root.configure(bg=self.base_bg)

        self.style.configure("TFrame", background=self.base_bg)
        self.style.configure("TLabel", background=self.base_bg, foreground=self.base_fg, font=("Segoe UI", 10))
        self.style.configure(
            "Header.TLabel",
            background=self.base_bg,
            foreground=self.header_color,
            font=("Segoe UI", 16, "bold"),
        )
        self.style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

    def apply_accent(self):
        if hasattr(self, "results_listbox"):
            self.results_listbox.config(
                bg=self.list_bg,
                fg=self.list_fg,
                selectbackground=self.accent_color,
                selectforeground="#ffffff",
                highlightbackground=self.accent_color,
                highlightcolor=self.accent_color,
            )

        if hasattr(self, "editor"):
            self.editor.config(insertbackground=self.accent_color)

    def set_accent(self, color_hex):
        self.accent_color = color_hex
        self.apply_accent()

    def setup_gui(self):
        # Header
        header_frame = ttk.Frame(self.root, padding=(10, 10, 10, 5))
        header_frame.grid(row=0, column=0, columnspan=3, sticky="ew")
        self.header_label = ttk.Label(
            header_frame,
            text="Text File Searcher",
            style="Header.TLabel",
        )
        self.header_label.pack(side=tk.LEFT)
        ttk.Label(
            header_frame,
            text=" • Quickly search and edit .txt files",
            font=("Segoe UI", 10),
        ).pack(side=tk.LEFT, padx=(5, 0))

        # Folder path row
        ttk.Label(self.root, text="Folder Path:").grid(row=1, column=0, padx=10, pady=6, sticky="e")
        self.folder_path = tk.StringVar()
        ttk.Entry(self.root, textvariable=self.folder_path, width=55).grid(
            row=1, column=1, padx=5, pady=6, sticky="we"
        )
        ttk.Button(self.root, text="Browse", command=self.browse_folder).grid(
            row=1, column=2, padx=10, pady=6
        )

        # Search string row
        ttk.Label(self.root, text="Search String:").grid(row=2, column=0, padx=10, pady=6, sticky="e")
        self.search_string = tk.StringVar()
        ttk.Entry(self.root, textvariable=self.search_string, width=55).grid(
            row=2, column=1, padx=5, pady=6, sticky="we"
        )

        # Buttons row
        button_frame = ttk.Frame(self.root)
        button_frame.grid(row=3, column=1, pady=8)
        ttk.Button(button_frame, text="Search", command=self.search_files).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save Results", command=self.save_results).pack(side=tk.LEFT, padx=5)

        # Results list with scrollbar
        list_frame = ttk.Frame(self.root, padding=(10, 5, 10, 10))
        list_frame.grid(row=4, column=0, columnspan=3, sticky="nsew")
        self.root.grid_rowconfigure(4, weight=1)

        self.results_listbox = tk.Listbox(
            list_frame,
            width=70,
            height=15,
            selectmode=tk.EXTENDED,
            activestyle="none",
            bd=0,
            highlightthickness=1,
            relief="solid",
            font=("Segoe UI", 10),
        )
        self.results_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.results_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.results_listbox.config(yscrollcommand=scrollbar.set)

        self.results_listbox.bind("<Double-Button-1>", self.handle_double_click)

    def setup_context_menu(self):
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Copy Selected", command=lambda: self.copy_to_clipboard("single"))
        self.context_menu.add_command(label="Copy Multiple Selected", command=lambda: self.copy_to_clipboard("multiple"))
        self.context_menu.add_command(label="Copy All", command=lambda: self.copy_to_clipboard("all"))
        self.results_listbox.bind("<Button-3>", self.show_context_menu)

    def setup_menu_bar(self):
        menubar = tk.Menu(self.root)

        # Theme / Accent menu
        theme_menu = tk.Menu(menubar, tearoff=0)
        accent_submenu = tk.Menu(theme_menu, tearoff=0)
        accent_submenu.add_command(label="Blue", command=lambda: self.set_accent("#2f6fed"))
        accent_submenu.add_command(label="Green", command=lambda: self.set_accent("#1c9b5f"))
        accent_submenu.add_command(label="Purple", command=lambda: self.set_accent("#6c4edb"))
        theme_menu.add_cascade(label="Accent Color", menu=accent_submenu)
        menubar.add_cascade(label="Theme", menu=theme_menu)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Build Details", command=self.show_build_details)
        menubar.add_cascade(label="Help", menu=help_menu)

        # About menu
        about_menu = tk.Menu(menubar, tearoff=0)
        about_menu.add_command(label="How to Use", command=self.show_how_to_use)
        about_menu.add_command(label="App Summary", command=self.show_app_summary)
        menubar.add_cascade(label="About", menu=about_menu)

        self.root.config(menu=menubar)

    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.folder_path.set(folder_selected)

    def search_files(self):
        self.file_paths = []
        self.highlighted_files = set()
        folder_path = self.folder_path.get().strip()
        self.current_search_string = self.search_string.get().strip()

        if not folder_path or not self.current_search_string:
            messagebox.showerror("Error", "Please provide valid inputs")
            return

        self.results_listbox.delete(0, tk.END)

        txt_files = []
        try:
            for root_dir, _, files in os.walk(folder_path):
                for file in files:
                    if file.lower().endswith(".txt"):
                        txt_files.append(os.path.join(root_dir, file))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scan folder: {str(e)}")
            return

        found_files = []
        for file_path in txt_files:
            content, encoding = self.read_file_with_fallback(file_path)
            if content and self.current_search_string.lower() in content.lower():
                found_files.append(os.path.basename(file_path))
                self.file_paths.append(file_path)
                self.encoding_cache[file_path] = encoding

        if found_files:
            for f in found_files:
                self.results_listbox.insert(tk.END, f)
        else:
            messagebox.showinfo("Result", "No matches found")

    def read_file_with_fallback(self, file_path):
        encodings = ['utf-8', 'latin-1']
        for enc in encodings:
            try:
                with open(file_path, 'r', encoding=enc) as f:
                    return f.read(), enc
            except UnicodeDecodeError:
                continue
            except Exception as e:
                print(f"Error reading {file_path}: {str(e)}")
                return None, None
        return None, None

    def handle_double_click(self, event):
        selected_index = self.results_listbox.curselection()
        if not selected_index:
            return

        selected_index = selected_index[0]
        file_path = self.file_paths[selected_index]

        if file_path not in self.highlighted_files:
            self.highlight_file_in_explorer(file_path)
            self.highlighted_files.add(file_path)
        else:
            self.open_editable_file(file_path)

    def highlight_file_in_explorer(self, file_path):
        if os.path.exists(file_path):
            try:
                subprocess.Popen(f'explorer /select,"{os.path.normpath(file_path)}"')
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file location: {str(e)}")
        else:
            messagebox.showerror("Error", "File not found")

    def open_editable_file(self, file_path):
        content, _ = self.read_file_with_fallback(file_path)
        if not content:
            messagebox.showerror("Error", "Could not read file content")
            return

        edit_window = tk.Toplevel(self.root)
        edit_window.title(f"Editing: {os.path.basename(file_path)}")
        edit_window.geometry("900x650")
        edit_window.configure(bg=self.base_bg)

        text_frame = ttk.Frame(edit_window, padding=10)
        text_frame.pack(fill=tk.BOTH, expand=True)

        text_scroll = ttk.Scrollbar(text_frame)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.editor = tk.Text(
            text_frame,
            wrap=tk.WORD,
            yscrollcommand=text_scroll.set,
            font=("Consolas", 11),
            bg=self.list_bg,
            fg=self.list_fg,
            insertbackground=self.accent_color,
            relief="flat",
            padx=8,
            pady=8,
        )
        self.editor.pack(fill=tk.BOTH, expand=True)
        text_scroll.config(command=self.editor.yview)

        self.editor.insert(tk.END, content)
        self.highlight_search_terms()
        self.apply_accent()  # make sure accent is applied to editor

        edit_window.protocol("WM_DELETE_WINDOW", lambda: self.save_and_close(file_path, edit_window))

    def highlight_search_terms(self):
        self.editor.tag_configure("highlight", background="yellow")
        start = "1.0"
        while True:
            pos = self.editor.search(self.current_search_string, start, stopindex=tk.END, nocase=True)
            if not pos:
                break
            end = f"{pos}+{len(self.current_search_string)}c"
            self.editor.tag_add("highlight", pos, end)
            start = end

    def save_and_close(self, file_path, window):
        content = self.editor.get("1.0", tk.END)
        try:
            with open(file_path, "w", encoding=self.encoding_cache.get(file_path, "utf-8")) as f:
                f.write(content)
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save file:\n{str(e)}")
        window.destroy()

    def save_results(self):
        files = [self.results_listbox.get(i) for i in range(self.results_listbox.size())]
        if not files:
            messagebox.showwarning("Save Error", "No results to save")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if save_path:
            try:
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(files))
                messagebox.showinfo("Success", "Results saved successfully")
            except Exception as e:
                messagebox.showerror("Save Error", f"Could not save file:\n{str(e)}")

    def show_context_menu(self, event):
        self.context_menu.post(event.x_root, event.y_root)

    def copy_to_clipboard(self, mode):
        self.root.clipboard_clear()
        if mode == "single":
            selected = self.results_listbox.curselection()
            if selected:
                self.root.clipboard_append(self.results_listbox.get(selected[0]))
        elif mode == "multiple":
            selected = self.results_listbox.curselection()
            self.root.clipboard_append("\n".join(self.results_listbox.get(i) for i in selected))
        elif mode == "all":
            self.root.clipboard_append(
                "\n".join(self.results_listbox.get(i) for i in range(self.results_listbox.size()))
            )

    def show_build_details(self):
        about_window = tk.Toplevel(self.root)
        about_window.title("Build Information")
        about_window.geometry("340x230")
        about_window.configure(bg=self.base_bg)

        main = ttk.Frame(about_window, padding=15)
        main.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main, text="Text File Searcher", style="Header.TLabel").pack(pady=(0, 8))

        details = (
            f"Version: {self.version}\n"
            f"Build: {self.build_number}\n"
            f"Build Date: {self.build_date}\n"
            f"Author: {self.author}"
        )
        ttk.Label(main, text=details, justify=tk.LEFT).pack(pady=10)
        ttk.Button(main, text="OK", command=about_window.destroy).pack(pady=(5, 0))

    # ---------- Themed info windows (no beep) ----------
    def show_themed_text_window(self, title, text):
        """Reusable themed window for 'How to Use' and 'App Summary' (no beep)."""
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("650x450")
        win.configure(bg=self.base_bg)

        frame = ttk.Frame(win, padding=15)
        frame.pack(fill=tk.BOTH, expand=True)

        # Title label
        ttk.Label(frame, text=title, style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        # Text area with scrollbar
        text_frame = ttk.Frame(frame)
        text_frame.pack(fill=tk.BOTH, expand=True)

        scroll = ttk.Scrollbar(text_frame)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

        txt = tk.Text(
            text_frame,
            wrap=tk.WORD,
            yscrollcommand=scroll.set,
            font=("Segoe UI", 10),
            bg=self.list_bg,
            fg=self.list_fg,
            relief="flat",
            padx=8,
            pady=8,
            highlightthickness=1,
            highlightbackground=self.accent_color,
            highlightcolor=self.accent_color,
        )
        txt.pack(fill=tk.BOTH, expand=True)
        scroll.config(command=txt.yview)

        txt.insert("1.0", text)
        txt.config(state="disabled")

        # Close button
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=(10, 0), anchor="e")
        ttk.Button(btn_frame, text="Close", command=win.destroy).pack()

    def show_how_to_use(self):
        instructions = (
            "How to Use Text File Searcher\n\n"
            "1. Click 'Browse' and choose a folder that contains .txt files.\n"
            "2. Type the text you want to search for in the 'Search String' box.\n"
            "3. Click 'Search' to scan all .txt files in the folder and subfolders.\n"
            "4. Matching files will appear in the results list.\n"
            "5. Double-click a result once to open its location in File Explorer.\n"
            "6. Double-click the same result again to open the file in an editor.\n"
            "   - All matching text will be highlighted in yellow.\n"
            "7. Edit the file as needed, then close the editor window to save changes.\n"
            "8. Use 'Save Results' to export the list of matching file names to a .txt file.\n"
            "9. Right-click the results list to copy selected, multiple, or all filenames."
        )
        self.show_themed_text_window("How to Use", instructions)

    def show_app_summary(self):
        summary = (
            "What This App Does\n\n"
            "Text File Searcher scans through all .txt files in a selected folder and its subfolders.\n"
            "For each file, it tries different encodings (UTF-8 and Latin-1) so that it can safely\n"
            "read the content.\n\n"
            "If the search text you entered is found inside a file, the app:\n"
            "- Stores the full path and detected encoding of that file.\n"
            "- Shows the file name in the results list.\n\n"
            "When you double-click a result for the first time, the app highlights the file in\n"
            "Windows File Explorer. When you double-click the same result again, it opens a\n"
            "built-in text editor:\n"
            "- The editor displays the file content.\n"
            "- Every occurrence of your search string is highlighted in yellow.\n"
            "- When you close the editor window, any changes you made are saved back to the\n"
            "  original file using the stored encoding.\n\n"
            "You can also save the list of all matching file names to a .txt file and copy\n"
            "selected, multiple, or all results to the clipboard via the right-click menu."
        )
        self.show_themed_text_window("App Summary", summary)


if __name__ == "__main__":
    root = tk.Tk()
    app = TextFileSearcher(root)
    root.mainloop()
