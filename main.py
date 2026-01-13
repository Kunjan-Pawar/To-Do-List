import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Todo List App")

    tasks = []  # List of dicts: {'text': str, 'done': bool}

    def add_task():
        text = entry.get().strip()
        if text:
            tasks.append({'text': text, 'done': False})
            update_display()
            entry.delete(0, tk.END)

    def remove_checked():
        nonlocal tasks
        tasks = [t for t in tasks if not t['done']]
        update_display()

    def toggle_done(i, var):
        tasks[i]['done'] = var.get()
        update_display()

    def update_display():
        for widget in task_frame.winfo_children():
            widget.destroy()
        for i, task in enumerate(tasks):
            var = tk.BooleanVar(value=task['done'])
            cb = tk.Checkbutton(task_frame, text=task['text'], variable=var,
                                command=lambda i=i, var=var: toggle_done(i, var))
            if task['done']:
                cb.config(font=('TkDefaultFont', 10, 'overstrike'))
            cb.pack(anchor='w')

    # GUI Elements
    entry = tk.Entry(root, width=40)
    entry.pack(pady=10)

    add_btn = tk.Button(root, text="Add Task", command=add_task)
    add_btn.pack()

    remove_btn = tk.Button(root, text="Remove Checked Tasks", command=remove_checked)
    remove_btn.pack(pady=5)

    task_frame = tk.Frame(root)
    task_frame.pack(pady=10)

    update_display()
    root.mainloop()

if __name__ == "__main__":
    main()