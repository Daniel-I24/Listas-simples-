import tkinter as tk
from tkinter import messagebox
from services.task_service import TaskService
from models.task_node import TaskNode

COLORS = {
    "bg":              "#F5F0E8",
    "surface":         "#FDFAF5",
    "header_bg":       "#1C1008",
    "header_text":     "#F5F0E8",
    "counter_text":    "#A89070",
    "border":          "#D6C9B0",
    "text_primary":    "#1C1008",
    "text_muted":      "#8C7A60",
    "entry_bg":        "#FDFAF5",
    "entry_focus":     "#6B4C2A",
    "btn_add_bg":      "#6B4C2A",
    "btn_add_fg":      "#FDFAF5",
    "btn_add_hover":   "#4A3018",
    "btn_done_bg":     "#D6C9B0",
    "btn_done_fg":     "#1C1008",
    "btn_del_bg":      "#FDFAF5",
    "btn_del_fg":      "#7A2020",
    "task_done_bg":    "#E8DCC8",
    "task_done_fg":    "#4A3018",
    "task_pending_bg": "#FDFAF5",
    "task_pending_fg": "#1C1008",
    "divider":         "#E8DCC8",
}

FONT = "Georgia"
SANS = "Helvetica Neue"


class GUI:
    def __init__(self):
        self._service = TaskService()
        self._root = tk.Tk()
        self._root.title("Task Manager")
        self._root.geometry("520x620")
        self._root.resizable(False, False)
        self._root.configure(bg=COLORS["bg"])
        self._build_ui()

    def _build_ui(self) -> None:
        self._build_header()
        self._build_input_section()
        self._build_action_buttons()
        self._build_task_list()
        self._build_footer()

    def _build_header(self) -> None:
        header = tk.Frame(self._root, bg=COLORS["header_bg"])
        header.pack(fill="x")

        inner = tk.Frame(header, bg=COLORS["header_bg"])
        inner.pack(fill="x", padx=28, pady=18)

        left = tk.Frame(inner, bg=COLORS["header_bg"])
        left.pack(side="left")

        tk.Label(
            left,
            text="✦  TASK MANAGER",
            font=(FONT, 14, "bold"),
            bg=COLORS["header_bg"],
            fg=COLORS["header_text"]
        ).pack(anchor="w")

        tk.Label(
            left,
            text="keep your day organized",
            font=(SANS, 9),
            bg=COLORS["header_bg"],
            fg=COLORS["counter_text"]
        ).pack(anchor="w", pady=(2, 0))

        right = tk.Frame(inner, bg=COLORS["header_bg"])
        right.pack(side="right")

        self._counter_label = tk.Label(
            right,
            text="0 / 0",
            font=(FONT, 20, "bold"),
            bg=COLORS["header_bg"],
            fg=COLORS["header_text"]
        )
        self._counter_label.pack(anchor="e")

        tk.Label(
            right,
            text="done",
            font=(SANS, 9),
            bg=COLORS["header_bg"],
            fg=COLORS["counter_text"]
        ).pack(anchor="e")

    def _build_input_section(self) -> None:
        frame = tk.Frame(self._root, bg=COLORS["bg"], pady=20, padx=28)
        frame.pack(fill="x")

        tk.Label(
            frame,
            text="NEW TASK",
            font=(SANS, 8),
            bg=COLORS["bg"],
            fg=COLORS["text_muted"],
            pady=4
        ).pack(anchor="w")

        entry_outer = tk.Frame(
            frame,
            bg=COLORS["border"],
            padx=1,
            pady=1
        )
        entry_outer.pack(fill="x")

        self._entry_frame = tk.Frame(entry_outer, bg=COLORS["entry_bg"])
        self._entry_frame.pack(fill="x")

        self._entry = tk.Entry(
            self._entry_frame,
            font=(FONT, 13),
            bg=COLORS["entry_bg"],
            fg=COLORS["text_primary"],
            relief="flat",
            insertbackground=COLORS["text_primary"],
            bd=10
        )
        self._entry.pack(fill="x")
        self._entry.bind("<FocusIn>",  self._on_entry_focus)
        self._entry.bind("<FocusOut>", self._on_entry_blur)
        self._entry.bind("<Return>",   lambda e: self._handle_add())

    def _build_action_buttons(self) -> None:
        frame = tk.Frame(self._root, bg=COLORS["bg"], padx=28, pady=4)
        frame.pack(fill="x")

        add_btn = tk.Button(
            frame,
            text="＋  Add Task",
            command=self._handle_add,
            font=(SANS, 11, "bold"),
            bg=COLORS["btn_add_bg"],
            fg=COLORS["btn_add_fg"],
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            activebackground=COLORS["btn_add_hover"],
            activeforeground=COLORS["btn_add_fg"],
            bd=0
        )
        add_btn.pack(side="left", padx=(0, 8))
        add_btn.bind("<Enter>", lambda e: e.widget.config(bg=COLORS["btn_add_hover"]))
        add_btn.bind("<Leave>", lambda e: e.widget.config(bg=COLORS["btn_add_bg"]))

        done_btn = tk.Button(
            frame,
            text="✓  Complete",
            command=self._handle_complete,
            font=(SANS, 11),
            bg=COLORS["btn_done_bg"],
            fg=COLORS["btn_done_fg"],
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=10,
            activebackground=COLORS["border"],
            activeforeground=COLORS["text_primary"],
            bd=0
        )
        done_btn.pack(side="left", padx=(0, 8))
        done_btn.bind("<Enter>", lambda e: e.widget.config(bg=COLORS["border"]))
        done_btn.bind("<Leave>", lambda e: e.widget.config(bg=COLORS["btn_done_bg"]))

        del_btn = tk.Button(
            frame,
            text="✕  Delete",
            command=self._handle_delete,
            font=(SANS, 11),
            bg=COLORS["btn_del_bg"],
            fg=COLORS["btn_del_fg"],
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=10,
            highlightbackground=COLORS["border"],
            highlightthickness=1,
            activebackground="#FCF0F0",
            activeforeground=COLORS["btn_del_fg"],
            bd=0
        )
        del_btn.pack(side="left")
        del_btn.bind("<Enter>", lambda e: e.widget.config(bg="#FCF0F0"))
        del_btn.bind("<Leave>", lambda e: e.widget.config(bg=COLORS["btn_del_bg"]))

    def _build_task_list(self) -> None:
        wrapper = tk.Frame(self._root, bg=COLORS["bg"], padx=28, pady=16)
        wrapper.pack(fill="both", expand=True)

        header_row = tk.Frame(wrapper, bg=COLORS["bg"])
        header_row.pack(fill="x", pady=(0, 8))

        tk.Label(
            header_row,
            text="TASKS",
            font=(SANS, 8),
            bg=COLORS["bg"],
            fg=COLORS["text_muted"]
        ).pack(side="left")

        self._task_count_label = tk.Label(
            header_row,
            text="",
            font=(SANS, 8),
            bg=COLORS["bg"],
            fg=COLORS["text_muted"]
        )
        self._task_count_label.pack(side="right")

        list_outer = tk.Frame(
            wrapper,
            bg=COLORS["border"],
            padx=1,
            pady=1
        )
        list_outer.pack(fill="both", expand=True)

        list_inner = tk.Frame(list_outer, bg=COLORS["surface"])
        list_inner.pack(fill="both", expand=True)

        self._listbox = tk.Listbox(
            list_inner,
            font=(FONT, 12),
            bg=COLORS["surface"],
            fg=COLORS["text_primary"],
            relief="flat",
            bd=0,
            selectbackground=COLORS["divider"],
            selectforeground=COLORS["text_primary"],
            activestyle="none",
            highlightthickness=0,
            borderwidth=0
        )
        scrollbar = tk.Scrollbar(
            list_inner,
            orient="vertical",
            command=self._listbox.yview
        )
        self._listbox.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self._listbox.pack(fill="both", expand=True)

    def _build_footer(self) -> None:
        tk.Label(
            self._root,
            text="press enter to add  ·  type exact title to complete or delete",
            font=(SANS, 8),
            bg=COLORS["bg"],
            fg=COLORS["text_muted"],
            pady=8
        ).pack(side="bottom")

        tk.Frame(
            self._root,
            bg=COLORS["divider"],
            height=1
        ).pack(fill="x", side="bottom")

    def _on_entry_focus(self, event) -> None:
        self._entry_frame.master.configure(bg=COLORS["entry_focus"])

    def _on_entry_blur(self, event) -> None:
        self._entry_frame.master.configure(bg=COLORS["border"])

    def _get_entry_value(self) -> str:
        return self._entry.get().strip()

    def _clear_entry(self) -> None:
        self._entry.delete(0, tk.END)

    def _refresh_list(self) -> None:
        self._listbox.delete(0, tk.END)
        tasks: list[TaskNode] = self._service.list_tasks()

        for node in tasks:
            if node.completed:
                self._listbox.insert(tk.END, f"   ✦  {node.title}")
                self._listbox.itemconfig(
                    self._listbox.size() - 1,
                    fg=COLORS["task_done_fg"],
                    bg=COLORS["task_done_bg"]
                )
            else:
                self._listbox.insert(tk.END, f"   ◦  {node.title}")
                self._listbox.itemconfig(
                    self._listbox.size() - 1,
                    fg=COLORS["task_pending_fg"],
                    bg=COLORS["task_pending_bg"]
                )

        total = len(tasks)
        done  = sum(1 for n in tasks if n.completed)
        self._counter_label.config(text=f"{done} / {total}")
        self._task_count_label.config(
            text=f"{total} item{'s' if total != 1 else ''}"
        )

    def _handle_add(self) -> None:
        title = self._get_entry_value()
        if not title:
            messagebox.showwarning("Warning", "Please enter a task title.")
            return
        self._service.add_task(title)
        self._clear_entry()
        self._refresh_list()

    def _handle_complete(self) -> None:
        title = self._get_entry_value()
        if not title:
            messagebox.showwarning("Warning", "Please enter the task title to complete.")
            return
        success = self._service.complete_task(title)
        if success:
            self._clear_entry()
            self._refresh_list()
        else:
            messagebox.showerror("Not found", f"Task '{title}' not found.")

    def _handle_delete(self) -> None:
        title = self._get_entry_value()
        if not title:
            messagebox.showwarning("Warning", "Please enter the task title to delete.")
            return
        success = self._service.delete_task(title)
        if success:
            self._clear_entry()
            self._refresh_list()
        else:
            messagebox.showerror("Not found", f"Task '{title}' not found.")

    def run(self) -> None:
        self._root.mainloop()