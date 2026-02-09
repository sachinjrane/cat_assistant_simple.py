# cat_assistant_simple.py
import tkinter as tk

class CatAssistant:
    def __init__(self, image_path="cat.png"):
        self.root = tk.Tk()
        self.root.overrideredirect(True)            # no window frame
        self.root.attributes("-topmost", True)      # always on top

        # Load image (Tk supports PNG/GIF)
        self.img = tk.PhotoImage(file=image_path)
        self.label = tk.Label(self.root, image=self.img, bd=0)
        self.label.pack()

        # Window size and initial position
        w, h = self.img.width(), self.img.height()
        self.root.geometry(f"{w}x{h}+100+100")

        # Behavior state
        self.follow_enabled = True
        self.dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        self.target_x = 100
        self.target_y = 100

        # Bind mouse events
        self.label.bind("<ButtonPress-1>", self.on_press)
        self.label.bind("<B1-Motion>", self.on_drag)
        self.label.bind("<ButtonRelease-1>", self.on_release)
        self.label.bind("<Double-Button-1>", self.on_double)
        self.label.bind("<Button-3>", self.on_right_click)  # right-click menu

        # Create right-click menu
        self.menu = tk.Menu(self.root, tearoff=0)
        self.menu.add_command(label="Toggle Follow", command=self.toggle_follow)
        self.menu.add_command(label="Quit", command=self.quit)

        # Start the update loop
        self.update_loop()

    def on_press(self, event):
        self.dragging = True
        x = self.root.winfo_x()
        y = self.root.winfo_y()
        self.drag_offset_x = event.x_root - x
        self.drag_offset_y = event.y_root - y

    def on_drag(self, event):
        if self.dragging:
            new_x = event.x_root - self.drag_offset_x
            new_y = event.y_root - self.drag_offset_y
            self.root.geometry(f"+{new_x}+{new_y}")

    def on_release(self, event):
        self.dragging = False

    def on_double(self, event):
        self.follow_enabled = not self.follow_enabled

    def on_right_click(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)

    def toggle_follow(self):
        self.follow_enabled = not self.follow_enabled

    def quit(self):
        self.root.destroy()

    def update_loop(self):
        if not self.dragging and self.follow_enabled:
            px = self.root.winfo_pointerx()
            py = self.root.winfo_pointery()
            self.target_x = px - self.img.width() // 2
            self.target_y = py - int(self.img.height() * 0.85)
            cur_x = self.root.winfo_x()
            cur_y = self.root.winfo_y()
            dx = self.target_x - cur_x
            dy = self.target_y - cur_y
            step = 0.20
            if abs(dx) > 1 or abs(dy) > 1:
                new_x = int(cur_x + dx * step)
                new_y = int(cur_y + dy * step)
                self.root.geometry(f"+{new_x}+{new_y}")
        self.root.after(20, self.update_loop)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CatAssistant("cat.png")
    app.run()
