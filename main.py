import tkinter as tk

# Oyun alanı
WIDTH = 500
HEIGHT = 400
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 15
BALL_RADIUS = 10
BALL_SPEED_X = 5
BALL_SPEED_Y = -5
PADDLE_SPEED = 20

class PingPongGame:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="orange")
        self.canvas.pack()

        # Skor
        self.score = 0
        self.score_text = self.canvas.create_text(10, 10, anchor="nw",
                                                  fill="white", font=("Arial", 14),
                                                  text=f"Score: {self.score}")

        # Paddle
        self.paddle = self.canvas.create_rectangle(
            WIDTH//2 - PADDLE_WIDTH//2, HEIGHT - 30,
            WIDTH//2 + PADDLE_WIDTH//2, HEIGHT - 30 + PADDLE_HEIGHT,
            fill="black"
        )

        # Top
        self.ball = self.canvas.create_oval(
            WIDTH//2 - BALL_RADIUS, HEIGHT//2 - BALL_RADIUS,
            WIDTH//2 + BALL_RADIUS, HEIGHT//2 + BALL_RADIUS,
            fill="blue"
        )

        self.ball_dx = BALL_SPEED_X
        self.ball_dy = BALL_SPEED_Y

        # Tuşlar
        root.bind("<Left>", self.move_left)
        root.bind("<Right>", self.move_right)

        self.update_game()

    def move_left(self, event):
        x1, y1, x2, y2 = self.canvas.coords(self.paddle)
        if x1 > 0:
            self.canvas.move(self.paddle, -PADDLE_SPEED, 0)

    def move_right(self, event):
        x1, y1, x2, y2 = self.canvas.coords(self.paddle)
        if x2 < WIDTH:
            self.canvas.move(self.paddle, PADDLE_SPEED, 0)

    def update_game(self):
        # Topu hareket ettir
        self.canvas.move(self.ball, self.ball_dx, self.ball_dy)
        x1, y1, x2, y2 = self.canvas.coords(self.ball)

        # Duvar çarpması
        if x1 <= 0 or x2 >= WIDTH:
            self.ball_dx = -self.ball_dx
        if y1 <= 0:
            self.ball_dy = -self.ball_dy

        # Paddle çarpması
        paddle_coords = self.canvas.coords(self.paddle)
        if y2 >= paddle_coords[1] and x2 >= paddle_coords[0] and x1 <= paddle_coords[2]:
            self.ball_dy = -self.ball_dy
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")

        # Alt duvar → oyun biter
        if y2 >= HEIGHT:
            self.canvas.create_text(WIDTH//2, HEIGHT//2, fill="red",
                                    font=("Arial", 36, "bold"),
                                    text=f"GAME OVER\nScore: {self.score}")
        else:
            self.root.after(20, self.update_game)

# Tkinter başlat
root = tk.Tk()
root.title("Ping Pong")
game = PingPongGame(root)
root.mainloop()