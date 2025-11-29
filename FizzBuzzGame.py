import tkinter as tk
import random

def show_menu():
    """Tampilkan menu aturan awal"""
    clear_screen()

    title = tk.Label(root, text="Aturan Bermain FizzBuzz", font=("Chewy", 22, "bold"),
                     bg=BG, fg="white")
    title.pack(pady=10)

    rules = (
        "1. Sistem akan menampilkan angka secara acak.\n"
        "2. Pilih jawaban yang sesuai:\n"
        "   - Fizz: Kelipatan 3\n"
        "   - Buzz: Kelipatan 5\n"
        "   - FizzBuzz: Kelipatan 3 dan 5\n"
        "   - Number: Selain itu\n"
        "3. Jika jawaban salah → Game Over.\n"
        "4. Anda bisa memilih mode dengan timer atau tanpa timer."
    )

    rules_label = tk.Label(root, text=rules, font=("Comic_Neue", 12), justify="left",
                           bg=BG, fg="#002366")
    rules_label.pack(pady=15)

    mode_label = tk.Label(root, text="Pilih Mode Permainan:", font=("Chewy", 16, "bold"),
                          bg=BG, fg="white")
    mode_label.pack(pady=10)

    btn_timer = tk.Button(root, text="Mode Dengan Timer (5 detik)",
                          font=("Grandstander", 14), width=28, bg="#1E90FF", fg="white",
                          command=lambda: start_game(timer_mode=True))
    btn_timer.pack(pady=5)

    btn_notimer = tk.Button(root, text="Mode Tanpa Timer",
                            font=("Grandstander", 14), width=28, bg="#5DADEC", fg="white",
                            command=lambda: start_game(timer_mode=False))
    btn_notimer.pack(pady=5)


def start_game(timer_mode):
    """Mulai game sesuai mode"""
    global score, running, use_timer, timer
    clear_screen()

    score = 0
    running = True
    use_timer = timer_mode

    setup_game_ui()

    if use_timer:
        timer = 5
        timer_label.config(text=f"Waktu: {timer}")
        countdown()

    start_round()


def setup_game_ui():
    """Tampilan UI saat permainan dimulai"""
    global number_label, score_label, correct_answer_label, timer_label, gameover_label

    # Judul
    title_label = tk.Label(root, text="GAME FIZZBUZZ", font=("Chewy", 22, "bold"),
                           bg=BG, fg="white")
    title_label.pack(pady=10)

    # Angka
    number_label = tk.Label(root, text="Mulai...", font=("Comic_Neue", 34, "bold"),
                            bg=BG, fg="#E0FFFF")
    number_label.pack(pady=20)

    # Timer (jika mode timer)
    timer_label = tk.Label(root, text="", font=("Comic_Neue", 16),
                           bg=BG, fg="white")
    timer_label.pack()

    # Skor
    score_label = tk.Label(root, text="Skor: 0", font=("Comic_Neue", 16),
                           bg=BG, fg="white")
    score_label.pack()

    # Jawaban benar
    correct_answer_label = tk.Label(root, text="", font=("Grandstander", 14, "italic"),
                                    bg=BG, fg="#002366")
    correct_answer_label.pack(pady=5)

    # Game Over
    gameover_label = tk.Label(root, text="", font=("Grandstander", 16, "bold"),
                              bg=BG, fg="#1E3A8A")
    gameover_label.pack(pady=10)

    # Tombol jawaban
    button_frame = tk.Frame(root, bg=BG)
    button_frame.pack(pady=20)

    btn("Fizz", button_frame, 0, 0)
    btn("Buzz", button_frame, 0, 1)
    btn("FizzBuzz", button_frame, 1, 0)
    btn("Number", button_frame, 1, 1)

    # Tombol kembali ke menu
    back_button = tk.Button(root, text="Kembali ke Menu", width=18, font=("Grandstander", 14),
                            bg="#00BFFF", fg="white", command=show_menu)
    back_button.pack(pady=10)


def btn(text, frame, r, c):
    tk.Button(frame, text=text, width=10, font=("Comic_Neue", 14),
              bg="#1E90FF", fg="white",
              command=lambda t=text: check_answer(t)
              ).grid(row=r, column=c, padx=10, pady=5)


# -------------------- Game Logic --------------------
def start_round():
    """Generate angka baru"""
    global current_number
    current_number = random.randint(1, 50)
    number_label.config(text=current_number)
    correct_answer_label.config(text="")


def check_answer(answer):
    """Cek jawaban pemain"""
    global score, running

    if not running:
        return

    correct = get_correct_answer()

    # Jawaban benar → lanjut
    if answer == correct:
        score += 1
        score_label.config(text=f"Skor: {score}")
        correct_answer_label.config(text=f"Jawaban Benar: {correct}")
        start_round()

        # Reset timer
        if use_timer:
            reset_timer()

    # Jawaban salah → Game Over
    else:
        end_game(correct)


def get_correct_answer():
    """Logika FizzBuzz"""
    if current_number % 3 == 0 and current_number % 5 == 0:
        return "FizzBuzz"
    elif current_number % 3 == 0:
        return "Fizz"
    elif current_number % 5 == 0:
        return "Buzz"
    else:
        return "Number"


# -------------------- Timer --------------------
def countdown():
    """Timer untuk mode dengan timer"""
    global timer, running
    if not running or not use_timer:
        return

    timer -= 1
    timer_label.config(text=f"Waktu: {timer}")

    if timer <= 0:
        end_game(get_correct_answer())
    else:
        root.after(1000, countdown)


def reset_timer():
    """Reset timer setiap jawaban benar"""
    global timer
    timer = 5
    timer_label.config(text=f"Waktu: {timer}")


# -------------------- End Game --------------------
def end_game(correct):
    global running
    running = False
    number_label.config(text="GAME OVER")
    correct_answer_label.config(text=f"Jawaban Benar: {correct}")
    gameover_label.config(text=f"Skor Akhir: {score}")


def clear_screen():
    """Hapus semua widget dari layar"""
    for widget in root.winfo_children():
        widget.destroy()


root = tk.Tk()
root.title("FizzBuzz - Menu Mode Timer / No Timer")
root.geometry("450x500")
BG = "#87CEEB"
root.configure(bg=BG)

show_menu()

root.mainloop()