# import tkinter as tk
# import random

# secret = random.randint(1,100)
# attempts=0

# def check_guess():
#     global attempts
#     guess=int(entry.get())
#     attempts += 1

#     if guess == secret:
#         result.config(text="Right Guess " + str(attempts) + " tries" )
#     elif guess < secret:
#         result.config(text="Too Low")
#     else:
#         result.config(text="Too High")
#     entry.delete(0,tk.END)

    
# root=tk.Tk()
# root.title("Number Guessing Game")
# root.geometry("350x250")

# label = tk.Label(root, text="Guess the number (1-100)", font=("Arial",14))
# label.pack(pady=15)

# entry = tk.Entry(root, font=("Arial",14), justify ="center")
# entry.pack()

# button = tk.Button(root, text="Guess", command=check_guess)
# button.pack(pady=15)

# result = tk.Label(root, text="", font =("Arial",11))
# result.pack()

# root.mainloop()


import tkinter as tk
import random

secret=random.randint(1,100)
attempts=0


def check_guess():
    global attempts
    attempts +=1
    guess = int(entry.get())

    if guess == secret :
        result.config(text="Right Guess "+ str(attempts)+ " tries")
        button.config(state="disabled")
    elif attempts >= 7:
        result.config(text="GAME OVER , the number was "+ str(secret))   
        button.config(state="disabled")
    elif guess < secret :
        result.config(text="Too low")
    else:
        result.config(text="Too High")
    entry.delete(0,tk.END)

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("350x250")

label = tk.Label(root, font=("Arial",14), text = "Guess the number (1-100)")
label.pack(pady=15)

entry = tk.Entry(root, font=("Arial",11), justify="center")
entry.pack()

button = tk.Button(root , text ="Guess", command= check_guess)
button.pack(pady=15)

result = tk.Label(root, text="", font = ("Arial",11))
result.pack()

root.mainloop()