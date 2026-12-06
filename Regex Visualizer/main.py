import tkinter as tk
import re

def highlight_matches():
    clear_highlights()

    pattern = pattern_entry.get()
    text = text_widget.get("1.0", tk.END)

    try:
        for match in re.finditer(pattern, text):
            start, end = match.span()
            start_idx = index_from_pos(start, text)
            end_idx = index_from_pos(end, text)
            text_widget.tag_add("highlight", start_idx, end_idx)
        error_label.config(text="")
    except re.error as e:
        error_label.config(text=f"Invalid regex: {e}")

def clear_highlights():
    text_widget.tag_remove("highlight", "1.0", tk.END)

def index_from_pos(pos, text):
    line = text.count("\n", 0, pos) + 1
    col = pos - text.rfind("\n", 0, pos) - 1
    return f"{line}.{col}"

root = tk.Tk()
root.title("Regex Visualizer")

tk.Label(root, text="Regex Pattern:").pack(anchor="w", padx=5, pady=5)

pattern_entry = tk.Entry(root, width=50)
pattern_entry.pack(padx=5, pady=5, fill="x")

error_label = tk.Label(root, text="", foreground="red")
error_label.pack(padx=5, pady=5)

tk.Label(root, text="Sample Text:").pack(anchor="w", padx=5, pady=5)

text_widget = tk.Text(root, wrap="word", height=15)
text_widget.pack(padx=5, pady=5, fill="both", expand=True)

tk.Button(root, text="Highlight Matches", command=highlight_matches).pack(side="left", padx=5, pady=5)
tk.Button(root, text="Clear Highlights", command=clear_highlights).pack(side="left", padx=5, pady=5)

text_widget.tag_configure("highlight", background="yellow")

root.mainloop()






# import tkinter as tk
# import re



# def highlight_matches():
#     clear_highlights()

#     pattern = pattern_entry.get()
#     text = text_widget.get("1.0", tk.END)

#     try:
#         for match in re.finditer(pattern, text):
#             start, end = match.span()
#             start_idx = index_from_pos(start, text)
#             end_idx = index_from_pos(end, text)
#             text_widget.tag_add("highlight", start_idx, end_idx)
#         error_label.config(text="")
#     except re.error as e:
#         error_label.config(text=f"Invalid regex: {e}")


# # def highlight_matches():
# #     pattern = pattern_entry.get()
# #     text = text_widget.get("1.0", tk.END)

# #     for match in re.finditer(pattern, text):
# #         print(match.group(), match.span())

# # def highlight_matches():
# #     pattern = pattern_entry.get()
# #     text = text_widget.get("1.0", tk.END)

# #     print(pattern, text)


# def index_from_pos(pos, text):
#     line = text.count("\n", 0, pos) + 1
#     col = pos - text.rfind("\n", 0, pos) - 1
#     return f"{line}.{col}"


# def clear_highlights():
#     text_widget.tag_remove("highlight", "1.0", tk.END)


# root = tk.Tk()
# root.title("Regex Visualizer")

# tk.Label(root, text="Regex Pattern:").pack()

# pattern_entry = tk.Entry(root, width=50)
# pattern_entry.pack()


# error_label = tk.Label(root, text="", foreground="red")
# error_label.pack()


# tk.Label(root, text="Sample Text:").pack()

# text_widget = tk.Text(root, height=15)
# text_widget.pack()


# tk.Button(root, text="Highlight Matches", command=highlight_matches).pack()
# tk.Button(root, text="Clear Highlights", command=clear_highlights).pack()

# # tk.Button(root, text="Clear Highlights", command=None).pack()

# text_widget.tag_configure("highlight", background="yellow")

# root.mainloop()








