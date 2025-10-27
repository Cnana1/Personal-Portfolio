from tkinter import *
from tkinter import ttk
import random

# Attempt to import winsound; define a fallback if unavailable
try:
    import winsound
    def beep_success():
        winsound.MessageBeep(winsound.MB_ICONASTERISK)
    def beep_error():
        winsound.MessageBeep(winsound.MB_ICONHAND)
except ImportError:
    # On non-Windows systems, do nothing instead of playing sound
    def beep_success():
        pass
    def beep_error():
        pass

# ---------------- Functions ---------------- #

def submit(event=None):
    global score, questions_answered
    if timer_running:
        user_answer = answer_var.get()
        if user_answer.isdigit() or (user_answer.startswith('-') and user_answer[1:].isdigit()):
            user_answer = int(user_answer)
            correct_answer = calculate_correct_answer()
            submitted_answers.append(user_answer)
            correct_answers.append(correct_answer)
            questions_answered += 1

            if user_answer == correct_answer:
                feedback_var.set(f"✅ Correct! {current_a} {symbol_for_operation()} {current_b} = {correct_answer}")
                feedback_label.config(foreground="green")
                beep_success()
                score += 1
            else:
                feedback_var.set(f"❌ Incorrect! {current_a} {symbol_for_operation()} {current_b} = {correct_answer}")
                feedback_label.config(foreground="red")
                beep_error()

            score_label.config(text=f"Score: {score}/{questions_answered}")
            answer_var.set('')
            generate_question()
        else:
            feedback_var.set("Please enter a valid number.")
            feedback_label.config(foreground="orange")

def timer(time_left):
    global timer_running
    if timer_running:
        if time_left >= 0:
            timer_label.config(text=f"Time left: {time_left} seconds")
            root.after(1000, timer, time_left - 1)
        else:
            timer_label.config(text="Time's up!")
            timer_running = False
            disable_game()
            display_results()

def toggle_timer(reset=False):
    global timer_running
    if reset or not timer_running:
        timer_running = not timer_running
        if timer_running:
            start_button.config(text="Stop Timer")
            submit_button.state(["!disabled"])
            answer_entry.state(["!disabled"])
            operations_combo.config(state="disabled")
            time_entry.state(["disabled"])
            try:
                total_time = int(time_var.get())
            except ValueError:
                total_time = 60
            timer(total_time)
            generate_question()
        else:
            disable_game()
    else:
        timer_running = False
        disable_game()

def disable_game():
    start_button.config(text="Start Timer")
    submit_button.state(["disabled"])
    answer_entry.state(["disabled"])
    operations_combo.config(state="readonly")
    time_entry.state(["!disabled"])
    timer_label.config(text="Time left: 60 seconds")
    feedback_var.set("")
    feedback_label.config(foreground="black")
    result_label.config(text="")

def generate_question():
    global current_a, current_b, operation
    current_a = random.randint(0, 12)
    current_b = random.randint(0, 12)
    operation = operations_var.get()
    if operation == "Addition":
        question_var.set(f"What is {current_a} + {current_b}?")
    elif operation == "Subtraction":
        question_var.set(f"What is {current_a} - {current_b}?")
    elif operation == "Multiplication":
        question_var.set(f"What is {current_a} * {current_b}?")
    elif operation == "Division":
        while current_b == 0 or current_a % current_b != 0:
            current_a = random.randint(0, 12)
            current_b = random.randint(1, 12)
        question_var.set(f"What is {current_a} / {current_b}?")

def calculate_correct_answer():
    if operation == "Addition":
        return current_a + current_b
    elif operation == "Subtraction":
        return current_a - current_b
    elif operation == "Multiplication":
        return current_a * current_b
    elif operation == "Division":
        return current_a // current_b

def symbol_for_operation():
    return {'Addition': '+', 'Subtraction': '-', 'Multiplication': '*', 'Division': '/'}[operation]

def display_results():
    correct_count = sum(1 for x, y in zip(submitted_answers, correct_answers) if x == y)
    total_count = len(submitted_answers)
    percent_correct = (correct_count / total_count) * 100 if total_count > 0 else 0
    result_label.config(
        text=f"You got {percent_correct:.2f}% correct!\nCorrect Answers: {correct_count}\nTotal Questions: {total_count}"
    )
    try_again_button.state(["!disabled"])
    details_button.state(["!disabled"])

    # Save results to file
    with open("arithmetic_results.txt", "a") as file:
        file.write(f"Score: {correct_count}/{total_count} ({percent_correct:.2f}%)\n")

def show_detailed_results():
    results_window = Toplevel(root)
    results_window.title("Detailed Results")
    results_window.geometry("350x300")

    tree = ttk.Treeview(results_window, columns=("Your Answer", "Correct"), show="headings")
    tree.heading("Your Answer", text="Your Answer")
    tree.heading("Correct", text="Correct Answer")
    tree.column("Your Answer", anchor='center', width=150)
    tree.column("Correct", anchor='center', width=150)

    for user, correct in zip(submitted_answers, correct_answers):
        tree.insert("", "end", values=(user, correct))

    tree.pack(expand=True, fill="both")

def try_again():
    global submitted_answers, correct_answers, score, questions_answered
    submitted_answers = []
    correct_answers = []
    feedback_var.set("")
    result_label.config(text="")
    answer_var.set('')
    try_again_button.state(["disabled"])
    details_button.state(["disabled"])
    score = 0
    questions_answered = 0
    score_label.config(text="Score: 0")
    toggle_timer(reset=True)

# ---------------- UI Setup ---------------- #
root = Tk()
root.title("Arithmetic Practice Game")

# Window size and position
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = int(screen_width * 0.6)
window_height = int(screen_height * 0.7)
window_x = (screen_width // 2) - (window_width // 2)
window_y = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# Variables
answer_var = StringVar()
question_var = StringVar()
feedback_var = StringVar()
operations_var = StringVar()
time_var = StringVar(value="60")

timer_running = False
submitted_answers = []
correct_answers = []
current_a = 0
current_b = 0
operation = ""
score = 0
questions_answered = 0

# ---------------- Widgets ---------------- #
operations_label = ttk.Label(root, text="Choose Operation:")
operations_label.place(relx=0.05, rely=0.05)

operations_combo = ttk.Combobox(root, textvariable=operations_var,
                                values=["Addition", "Subtraction", "Multiplication", "Division"],
                                state="readonly", width=15)
operations_combo.place(relx=0.2, rely=0.05)
operations_combo.current(0)

time_label = ttk.Label(root, text="Set Time (seconds):")
time_label.place(relx=0.05, rely=0.1)
time_entry = ttk.Entry(root, textvariable=time_var, width=5)
time_entry.place(relx=0.2, rely=0.1)

score_label = ttk.Label(root, text="Score: 0", font=('calibre', 10, 'bold'))
score_label.place(relx=0.05, rely=0.15)

answer_label = ttk.Label(root, text='Answer:', font=('calibre', 10, 'bold'))
answer_label.place(relx=0.1, rely=0.25)
answer_entry = ttk.Entry(root, textvariable=answer_var, font=('calibre', 10, 'normal'))
answer_entry.place(relx=0.2, rely=0.25, width=100)
submit_button = ttk.Button(root, text="Submit", command=submit)
submit_button.place(relx=0.32, rely=0.25, width=80)

question_label = ttk.Label(root, textvariable=question_var, font=('Arial', 16, 'bold'))
question_label.place(relx=0.5, rely=0.25, anchor='center')

feedback_label = ttk.Label(root, textvariable=feedback_var, font=('calibre', 12, 'bold'))
feedback_label.place(relx=0.05, rely=0.35)

timer_label = ttk.Label(root, text='Time left: 60 seconds', font=('calibre', 10, 'bold'))
timer_label.place(relx=0.7, rely=0.05)
start_button = ttk.Button(root, text="Start Timer", command=toggle_timer)
start_button.place(relx=0.7, rely=0.1)

result_label = ttk.Label(root, text='', font=('calibre', 10, 'bold'))
result_label.place(relx=0.05, rely=0.45)

try_again_button = ttk.Button(root, text="Try Again", command=try_again)
try_again_button.place(relx=0.7, rely=0.15)
try_again_button.state(["disabled"])

details_button = ttk.Button(root, text="View Details", command=show_detailed_results)
details_button.place(relx=0.7, rely=0.2)
details_button.state(["disabled"])

# Key bindings and state setup
root.bind('<Return>', submit)
submit_button.state(["disabled"])
answer_entry.state(["disabled"])

root.mainloop()
