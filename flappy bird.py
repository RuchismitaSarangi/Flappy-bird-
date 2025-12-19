import tkinter as tk
import random

class FlappyBirdGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Flappy Bird - Tkinter Edition")
        self.root.resizable(False, False)

        # Game settings
        self.canvas_width = 400
        self.canvas_height = 500
        self.gravity = 2
        self.jump_strength = -15
        self.pipe_speed = -5
        self.pipe_gap = 150
        self.pipe_width = 80

        self.bird_velocity = 0
        self.score = 0
        self.pipes = []
        self.is_game_running = False

        # Set up canvas
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="#70c5ce")
        self.canvas.pack()

        # Bird (initial placeholder)
        self.bird = self.canvas.create_oval(50, 200, 80, 230, fill="yellow", outline="orange", width=2)

        # Score text
        self.score_text = self.canvas.create_text(200, 30, text="Score: 0", fill="white", font=("Arial", 20, "bold"))

        # Control buttons
        self.control_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.control_frame.pack(pady=10)

        self.start_btn = tk.Button(self.control_frame, text="Start Game", font=("Arial", 12), bg="#28a745", fg="white",
                                   width=12, command=self.start_game)
        self.start_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = tk.Button(self.control_frame, text="Stop Game", font=("Arial", 12), bg="#dc3545", fg="white",
                                  width=12, command=self.stop_game, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=10)

        # Bind key
        self.root.bind("<space>", self.flap)

    def start_game(self):
        """Starts a new game."""
        self.reset_game()
        self.is_game_running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.update_game()

    def stop_game(self):
        """Stops the current game."""
        self.is_game_running = False
        self.canvas.create_text(self.canvas_width / 2, self.canvas_height / 2,
                                text="Game Stopped", font=("Arial", 24, "bold"),
                                fill="orange", tags="stopped")
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")

    def reset_game(self):
        """Resets everything to a clean state."""
        self.canvas.delete("all")
        self.bird = self.canvas.create_oval(50, 200, 80, 230, fill="yellow", outline="orange", width=2)
        self.score_text = self.canvas.create_text(200, 30, text="Score: 0", fill="white", font=("Arial", 20, "bold"))
        self.bird_velocity = 0
        self.score = 0
        self.pipes.clear()

    def create_pipe(self):
        """Creates a new top and bottom pipe pair."""
        x = self.canvas_width + 100
        gap_start = random.randint(100, self.canvas_height - 200)

        top = self.canvas.create_rectangle(x, 0, x + self.pipe_width, gap_start,
                                           fill="#3cb043", outline="#145a32", width=3)
        bottom = self.canvas.create_rectangle(x, gap_start + self.pipe_gap, x + self.pipe_width, self.canvas_height,
                                              fill="#3cb043", outline="#145a32", width=3)
        self.pipes.append((top, bottom))

    def move_pipes(self):
        """Moves pipes and handles off-screen deletion and scoring."""
        new_pipes = []
        for top, bottom in self.pipes:
            self.canvas.move(top, self.pipe_speed, 0)
            self.canvas.move(bottom, self.pipe_speed, 0)

            x1, _, x2, _ = self.canvas.coords(top)
            if x2 > 0:
                new_pipes.append((top, bottom))
            else:
                self.canvas.delete(top)
                self.canvas.delete(bottom)
                self.score += 1
                self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
        self.pipes = new_pipes

    def flap(self, event=None):
        """Makes the bird flap upward."""
        if self.is_game_running:
            self.bird_velocity = self.jump_strength

    def check_collision(self):
        """Checks if the bird hits anything or goes out of bounds."""
        bx1, by1, bx2, by2 = self.canvas.coords(self.bird)
        if by2 >= self.canvas_height or by1 <= 0:
            return True

        for top, bottom in self.pipes:
            tx1, ty1, tx2, ty2 = self.canvas.coords(top)
            bx_center = (bx1 + bx2) / 2
            by_center = (by1 + by2) / 2
            if tx1 < bx_center < tx2 and (by_center < ty2 or by_center > self.canvas.coords(bottom)[1]):
                return True
        return False

    def update_game(self):
        """Main game update loop."""
        if not self.is_game_running:
            return

        self.bird_velocity += self.gravity
        self.canvas.move(self.bird, 0, self.bird_velocity)

        self.move_pipes()

        # Create new pipes as needed
        if not self.pipes or self.canvas.coords(self.pipes[-1][0])[0] < self.canvas_width - 200:
            self.create_pipe()

        if self.check_collision():
            self.game_over()
            return

        self.root.after(30, self.update_game)

    def game_over(self):
        """Ends the game due to collision."""
        self.is_game_running = False
        self.canvas.create_text(self.canvas_width / 2, self.canvas_height / 2,
                                text="Game Over", font=("Arial", 32, "bold"), fill="red")
        self.canvas.create_text(self.canvas_width / 2, self.canvas_height / 2 + 50,
                                text=f"Score: {self.score}", font=("Arial", 20), fill="white")
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")


# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = FlappyBirdGame(root)
    root.mainloop()
