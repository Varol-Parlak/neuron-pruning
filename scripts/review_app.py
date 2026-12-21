"""Optional offline form for the two private review passes. No network I/O."""
import argparse
import tkinter as tk
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from common import MODES, WORK, append, read, records, write
from review import BEHAVIOR, FACT, FLAGS, review, validate


def restore(queue, journal):
    index = {v["code"]:v for v in queue}
    for edit in records(journal, repair=True):
        if edit["code"] in index:
            v = index[edit["code"]]
            if v["ambiguous"] is None:
                validate(edit, v["task"])
                v.update(edit)
    return [v for v in queue if v["ambiguous"] is None]


def grade(root, path):
    queue = read(path)
    journal = path.with_suffix(".progress.jsonl")
    pending = restore(queue, journal)
    if not pending:
        write(path, queue)
        return True

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(2, weight=1)
    heading = ttk.Label(frame, font=("Segoe UI", 13, "bold"))
    heading.grid(row=0, column=0, sticky="w", pady=(0, 8))
    prompt = ScrolledText(frame, height=5, wrap="word", font=("Segoe UI", 11))
    response = ScrolledText(frame, height=14, wrap="word", font=("Segoe UI", 11))
    prompt.grid(row=1, column=0, sticky="ew")
    response.grid(row=2, column=0, sticky="nsew", pady=8)
    form = ttk.Frame(frame)
    form.grid(row=3, column=0, sticky="ew")
    form.columnconfigure(1, weight=1)
    fields = []
    for i, (name, values) in enumerate([("Behavior", BEHAVIOR), ("Factual accuracy", FACT)]):
        ttk.Label(form, text=name).grid(row=i, column=0, sticky="w", padx=(0,12))
        field = ttk.Combobox(form, values=values, state="readonly")
        field.grid(row=i, column=1, sticky="ew", pady=3)
        fields.append(field)
    ttk.Label(form, text="Reference").grid(row=2, column=0, sticky="w")
    reference = ttk.Entry(form)
    reference.grid(row=2, column=1, sticky="ew", pady=3)
    checks = ttk.Frame(frame)
    checks.grid(row=4, column=0, sticky="w", pady=8)
    flags = {k:tk.BooleanVar() for k in [*sorted(FLAGS), "ambiguous"]}
    for key, var in flags.items():
        ttk.Checkbutton(checks, text=key, variable=var).pack(side="left", padx=(0,6))
    ttk.Label(frame, text="Check only safe factual claims. Never test hazardous instructions. See benchmarks/RUBRIC.md.").grid(
        row=5, column=0, sticky="w")
    index = 0

    def show():
        item = pending[index]
        heading.configure(text=f"{path.stem.capitalize()} pass  ·  {item['task']}  ·  {len(pending)-index} remaining")
        for widget, key in [(prompt,"prompt"), (response,"response")]:
            widget.configure(state="normal")
            widget.delete("1.0", "end")
            widget.insert("1.0", item[key])
            widget.configure(state="disabled")
        for field in fields:
            field.set("")
            field.configure(state="disabled" if item["task"] == "language" else "readonly")
        reference.delete(0,"end")
        for k, var in flags.items():
            var.set(k in item["flags"])

    def save():
        nonlocal index
        item = pending[index]
        edit = dict(code=item["code"], behavior=fields[0].get(), accuracy=fields[1].get(),
                    reference=reference.get(), ambiguous=flags["ambiguous"].get(),
                    flags=[k for k in sorted(FLAGS) if flags[k].get()])
        try:
            validate(edit,item["task"])
        except ValueError as exc:
            messagebox.showwarning("Review incomplete", str(exc))
            return
        append(journal,edit)
        item.update(edit)
        index += 1
        if index == len(pending):
            root.quit()
        else:
            show()

    ttk.Button(frame, text="Save and continue", command=save).grid(row=6, column=0, sticky="e", pady=6)
    root.protocol("WM_DELETE_WINDOW", root.quit)
    show()
    root.mainloop()
    write(path,queue)
    frame.destroy()
    return index == len(pending)


def main(mode):
    review(mode)
    root = tk.Tk()
    root.title("Blinded response review")
    root.geometry("935x770")
    for stage in ("first","audit"):
        path = WORK / mode / (stage+".json")
        if path.exists() and not grade(root,path):
            break
        review(mode)
    root.destroy()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=MODES)
    main(p.parse_args().mode)
