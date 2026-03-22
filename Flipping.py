import tkinter as tk

class FlipCard:
    def __init__(self, root):
        self.root = root
        self.root.title("Flipping Card")

        self.is_front = True

        self.card = tk.Label(
            root,
            text="Front Side",
            font=("Arial", 24),
            width=15,
            height=5,
            bg="skyblue"
        )
        self.card.pack(pady=50)

        self.card.bind("<Button-1>", self.flip)

    def flip(self, event=None):
        self.animate_shrink()

    def animate_shrink(self):
        current_width = self.card.winfo_width()

        if current_width > 10:
            self.card.config(width=int(current_width / 20))
            self.root.after(10, self.animate_shrink)
        else:
            self.switch_side()
            self.animate_expand()

    def animate_expand(self):
        current_width = self.card.winfo_width()

        if current_width < 300:
            self.card.config(width=int(current_width / 10) + 1)
            self.root.after(10, self.animate_expand)
        else:
            self.card.config(width=15)

    def switch_side(self):
        if self.is_front:
            self.card.config(text="Back Side", bg="lightgreen")
        else:
            self.card.config(text="Front Side", bg="skyblue")

        self.is_front = not self.is_front


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x300")
    app = FlipCard(root)
    root.mainloop()
