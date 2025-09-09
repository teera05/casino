import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter.messagebox import *
from pickle import *
from Users import *
import random
from functools import partial


current_user = None


def balance():
    balanceWindow = Toplevel()
    balanceWindow.geometry("450x300+500+200")
    balanceWindow.title("Баланс")
    balanceWindow.iconbitmap("images/cherry.ico")
    balanceWindow.configure(bg="#8B0000")
    balancelabel = Label(master=balanceWindow,text=f"Ваш баланс равен: ",font=("Arial", 16, "bold"),bg="#8B0000",fg="gold")
    balancelabel.grid(row=0, column=0, padx=5, pady=5)

    userbalancelabel = Label(master=balanceWindow, text=f"{current_user.balance:.2f} $", font=("Arial", 16, "bold"),bg="#8B0000", fg="white")
    userbalancelabel.grid(row=0, column=1, padx=5, pady=5)


    buttonsFrame = Frame(master=balanceWindow, bg="#8B0000")
    buttonsFrame.grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
    buttonsFrame.columnconfigure(0, weight=1)
    buttonsFrame.columnconfigure(1, weight=1)

    Label(master=balanceWindow, text="История пополнений:", font=("Arial", 14, "bold"), bg="#8B0000", fg="gold").grid(row=2,column=0)
    balancehistory = Listbox(master=balanceWindow, width=40, height=10, bg="white", fg="black")
    balancehistory.grid(row=3, column=0, padx=10, pady=5)

    def update_history_listbox():
        balancehistory.delete(0, END)
        for record in current_user.history:
            balancehistory.insert(END, record)

    update_history_listbox()







    def addbalance():
        addbalanceWindow = Toplevel()
        addbalanceWindow.geometry("400x200+500+200")
        addbalanceWindow.title("Пополнение баланса")
        addbalanceWindow.iconbitmap("images/cherry.ico")
        addbalanceWindow.configure(bg="#8B0000")


        Label(addbalanceWindow, text="Введите сумму:", font=("Arial", 14, "bold"), bg="#8B0000", fg="white").pack(pady=10)

        amountEntry = Entry(addbalanceWindow, font=("Arial", 14), bg="white", fg="black")
        amountEntry.pack(pady=5)

        def submit():
                try:
                    amount = float(amountEntry.get())
                    if amount>0:
                        current_user.balance += amount
                        current_user.history.append(f"+ {amount} $")

                        showinfo("Успех", f"Баланс пополнен на {amount}$")
                        addbalanceWindow.destroy()
                        userbalancelabel.config(text=f"{current_user.balance:.2f} $")
                        balance_var.set(f"Ваш баланс : {current_user.balance:.2f} $")
                        update_history_listbox()
                        saveUsers()
                    else:
                        showerror("Ошибка", "Введите корректное число")
                except ValueError:
                    showerror("Ошибка", "Введите число!")
        Button(master=addbalanceWindow, text="Пополнить", font=("Arial", 12, "bold"), bg="#B22222", fg="white",command=submit).pack(pady=10)

    def withdrawbalance():
        withdrawWindow = Toplevel()
        withdrawWindow.geometry("400x200+500+200")
        withdrawWindow.title("Вывод с баланса")
        withdrawWindow.iconbitmap("images/cherry.ico")
        withdrawWindow.configure(bg="#8B0000")

        Label(master=withdrawWindow, text="Введите сумму:", font=("Arial", 14, "bold"),bg="#8B0000", fg="white").pack(pady=10)

        amountEntry = Entry(withdrawWindow, font=("Arial", 14), bg="white", fg="black")
        amountEntry.pack(pady=5)

        def submitwithdraw():
            try:
                amount = float(amountEntry.get())
                if amount > 0 and amount <= current_user.balance:
                    current_user.balance -= amount
                    current_user.history.append(f"- {amount} $")
                    userbalancelabel.config(text=f"{current_user.balance:.2f} $")
                    balance_var.set(f"Ваш баланс : {current_user.balance:.2f} $")
                    update_history_listbox()
                    saveUsers()
                    withdrawWindow.destroy()
                    showinfo("Успех", f"С баланса выведено {amount} $")
                else:
                    showerror("Ошибка", "Введите корректное число (не больше баланса)")
            except ValueError:
                showerror("Ошибка", "Введите число!")

        Button(withdrawWindow, text="Вывести", font=("Arial", 12, "bold"),
               bg="#B22222", fg="white", command=submitwithdraw).pack(pady=10)

    addbalancebtn= Button(command=addbalance,master=buttonsFrame,text="Пополнить баланс",font=("Arial", 12, "bold"),width=16,height=1,background="#B22222",foreground="black")
    addbalancebtn.grid(row=0, column=0, padx=5,  sticky="ew")

    withdrawbalancebtn= Button(command=withdrawbalance,master=buttonsFrame,text="Вывести с баланса",font=("Arial", 12, "bold"),width=16,height=1,background="#B22222",foreground="black")
    withdrawbalancebtn.grid(row=0, column=1, padx=5, sticky="ew")






def slots():
    slotsWindow = Toplevel()
    slotsWindow.geometry("1000x800")
    slotsWindow.title("Слоты")
    slotsWindow.iconbitmap("images/cherry.ico")
    slotsWindow.configure(bg="#8B0000")

    headframe=Frame(master=slotsWindow,bg="gold", bd=5, relief="raised")
    headframe.pack(fill='x',pady=10)

    slotsLabel = Label(master=headframe,text=" Lucky7 ", font=("Impact", 40), background="#8B0000", fg="white")
    slotsLabel.pack(pady=15)

    slots_frame = Frame(master=slotsWindow, bg="#8B0000")
    slots_frame.pack(pady=100)
    cherry=PhotoImage(file="images/cherries.png")
    seven=PhotoImage(file="images/seven.png")
    lemon=PhotoImage(file="images/lemon.png")
    watermelon=PhotoImage(file='images/watermelon.png')
    bell=PhotoImage(file="images/bell.png")
    images = {
        "cherry": cherry,
        "lemon": lemon,
        "bell": bell,
        "watermelon": watermelon,
        "seven": seven
    }

    slot1_frame = Frame(slots_frame, bg="gold", bd=3, relief="raised")
    slot1_frame.grid(row=0, column=0, padx=10)
    slot2_frame = Frame(slots_frame, bg="gold", bd=3, relief="raised")
    slot2_frame.grid(row=0, column=1, padx=10)
    slot3_frame = Frame(slots_frame, bg="gold", bd=3, relief="raised")
    slot3_frame.grid(row=0, column=2, padx=10)

    slot1 = Label(master=slot1_frame, image=cherry)
    slot1.pack(padx=20, pady=20)

    slot2 = Label(master=slot2_frame, image=seven)
    slot2.pack(padx=20, pady=20)

    slot3 = Label(slot3_frame, image=lemon)
    slot3.pack(padx=20, pady=20)

    mainframe = Frame(master=slotsWindow, bg="#8B0000")
    mainframe.pack(pady=10, fill="x")

    slotbalance = Label(master=mainframe, text="Баланс:", bg="#8B0000", fg="gold",font=("Arial",22,"bold"))
    slotbalance.grid(row=0, column=0, sticky="w", padx=5)

    userbalancelabel = Label(master=mainframe, text=f"{current_user.balance:.2f} $", bg="#8B0000", fg="white",font=("Arial",22,"bold"))
    userbalancelabel.grid(row=0, column=1, sticky="w", padx=5)

    balancebetLabel=Label(master=mainframe, text="Ставка:", bg="#8B0000", fg="gold",font=("Arial",22,"bold"))
    balancebetLabel.grid(row=0,column=2,sticky='w',padx=80)

    balancebet= Entry(master=mainframe,width=10,font=("Arial",20))
    balancebet.grid(row=0,column=2,sticky='w',padx=200)

    win_label = Label(slotsWindow, text="", bg="#8B0000", fg="gold", font=("Arial", 18, "bold"))
    win_label.pack(pady=10)


    balancebet.insert(0, "10")
    symbols = ["cherry", "lemon", "watermelon","bell", "seven"]
    weights = [0.26, 0.26, 0.26,0.15, 0.07]

    koef = {
        "cherry": 2,
        "lemon": 2,
        "watermelon": 6,
        "seven": 15
    }

    def plus_bet():
        try:
            current = float(balancebet.get())
            balancebet.delete(0, END)
            balancebet.insert(0, str(current + 5))
        except ValueError:
            balancebet.delete(0, END)
            balancebet.insert(0, "10")

    def minus_bet():
        try:
            current = float(balancebet.get())
            current = max(10, current - 5)
            balancebet.delete(0, END)
            balancebet.insert(0, str(current))
        except ValueError:
            balancebet.delete(0, END)
            balancebet.insert(0, "10")

    def max_bet():
        balancebet.delete(0, END)
        balancebet.insert(0, str(int(current_user.balance)))


    btn_increase = Button(master=mainframe, text="+5", bg="#B22222", fg="white", font=("Arial", 14, "bold"),command=plus_bet)
    btn_increase.grid(row=1,column=2,sticky='w',padx=200)

    btn_decrease = Button(master=mainframe, text="-5", bg="#B22222", fg="white", font=("Arial", 14, "bold"),command=minus_bet)
    btn_decrease.grid(row=1, column=2,sticky='w', padx=240)

    btn_max = Button(master=mainframe, text="Макс", bg="#B22222", fg="white", font=("Arial", 14, "bold"),command=max_bet)
    btn_max.grid(row=1, column=2, sticky='w',padx=290)




    def spin():
        global current_user

        try:
            bet = float(balancebet.get())
        except:
            showerror("Ошибка", "Введите число в ставку")
            balancebet.delete(0, END)
            balancebet.insert(0, "10")

        if  bet<0:
            showerror("Ошибка", "Ставка должна быть больше 0")
            return

        if bet < 10:
            showerror("Ошибка","Минимальная ставка 10")
            balancebet.delete(0, END)
            balancebet.insert(0, "10")
        if current_user.balance < bet - 0.001:
            showerror("Нет средств", "Пополните баланс")
            return
        current_user.balance -= bet


        s1=random.choices(symbols,weights=weights)[0]
        s2=random.choices(symbols,weights=weights)[0]
        s3=random.choices(symbols,weights=weights)[0]

        slot1.config(image=images[s1])
        slot2.config(image=images[s2])
        slot3.config(image=images[s3])

        win = 0
        if s1 == s2 == s3:
            win = int(bet * koef[s1])

        elif s1 == s2 or s2 == s3 or s1 == s3:
            win = bet * 1.2

        current_user.balance += win

        userbalancelabel.config(text=f"{current_user.balance:.2f} $")
        balance_var.set(f"Ваш баланс : {current_user.balance:.2f} $")
        saveUsers()

        if win > 0:
            win_label.config(text=f"Вы выиграли {win:.2f} $!")
        else:
            win_label.config(text="Попробуйте снова!")
    spin_button = Button(command=spin,master=mainframe, text="Крутить", bg="#B22222", fg="white",font=("Comic Sans MS", 14, "bold"),width=15,height=1)
    spin_button.grid(row=0, column=2, sticky="e",padx=400)




def roulette():
    rouletteWindow = Toplevel()
    rouletteWindow.geometry("1300x600")
    rouletteWindow.title("Рулетка")
    rouletteWindow.iconbitmap('images/cherry.ico')
    rouletteWindow.configure(bg="#8B0000")

    header = Label(master=rouletteWindow, text="🎰 ROULETTE 🎰", font=("Impact", 40), bg="gold", fg="black")
    header.pack(fill='x', pady=10)

    main_frame = Frame(master=rouletteWindow, bg="#8B0000")
    main_frame.pack(fill='both', expand=True, padx=10, pady=10)

    numbers_frame = Frame(master=main_frame, bg="green")
    numbers_frame.pack(side='left', padx=10)

    numbers = list(range(37))
    colors = {0:"green"}
    for i in range(1, 37):
        if i % 2 == 0:
            colors[i] = "red"
        else:
            colors[i] = "black"


    selected_number = {"value": None}

    def numberchoice(n):
        selected_number["value"] = n
        number_display.config(text=f"Выбрано число: {n}",font=("Arial",18,"bold"))


    row = 0
    col = 0
    for n in numbers:
        btn = Button(master=numbers_frame, text=str(n),font=("Arial",12,"bold") ,width=4, height=2,
                     bg=colors[n], fg="white" if colors[n]!="green" else "black",
                     command=partial(numberchoice, n))
        btn.grid(row=row, column=col, padx=2, pady=2)
        col += 1
        if col > 11:
            col = 0
            row += 1

    right_frame = Frame(master=main_frame, bg="#8B0000")
    right_frame.pack(side='left', padx=50)

    number_display = Label(master=right_frame, text="Выбрано число: ", font=("Arial", 18,"bold"), bg="#8B0000", fg="white")
    number_display.pack(pady=10)

    bet_entry = Entry(master=right_frame, font=("Arial", 18))
    bet_entry.insert(0, "10")
    bet_entry.pack(pady=10)

    bet_color = StringVar(value="None")
    color_frame = Frame(right_frame, bg="#8B0000")
    color_frame.pack(pady=10)

    Radiobutton(color_frame, text="Red",  value="red",variable=bet_color,font=("Arial", 16, "bold"), fg="white", bg="red",selectcolor="#FF6666", activebackground="darkred", activeforeground="white",indicatoron=0, width=10, pady=5).grid(row=0, column=0, padx=5)

    Radiobutton(color_frame, text="Black", value="black",variable=bet_color,font=("Arial", 16, "bold"), fg="white", bg="black",selectcolor="#666666", activebackground="gray", activeforeground="white",indicatoron=0, width=10, pady=5).grid(row=0, column=1, padx=5)

    userbalancelabel = Label(master=right_frame, text=f"Ваш баланс: {current_user.balance:.2f} $", font=("Arial", 20,"bold"), bg="#006400", fg="gold")
    userbalancelabel.pack(pady=10)

    result_label = Label(master=right_frame, text="", font=("Arial", 18), bg="#8B0000", fg="white")
    result_label.pack(pady=10)
    def plus_bet():
        try:
            current = float(bet_entry.get())
            bet_entry.delete(0, END)
            bet_entry.insert(0, str(current + 5))
        except ValueError:
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")

    def minus_bet():
        try:
            current = float(bet_entry.get())
            current = max(10, current - 5)
            bet_entry.delete(0, END)
            bet_entry.insert(0, str(current))
        except ValueError:
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")

    def max_bet():
        bet_entry.delete(0, END)
        bet_entry.insert(0, f"{current_user.balance:.2f}")

    def spin():
        try:
            bet_amount = float(bet_entry.get())
        except ValueError:
            showerror("Ошибка", "Введите число для ставки!")
            return

        if bet_amount <= 0:
            showerror("Ошибка", "Ставка должна быть положительной!")
            return
        if bet_amount < 10:
            showerror("Ошибка", "Минимальная ставка 10$")
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")
            return

        if bet_amount > current_user.balance:
            showerror("Ошибка", "Недостаточно средств!")
            return

        bet_choice_color = bet_color.get()
        bet_choice_number = selected_number["value"]

        if bet_choice_number is None and bet_choice_color == "None":
            showerror("Ошибка", "Выберите число или цвет!")
            return

        current_user.balance -= bet_amount

        result = random.choice(numbers)
        color = colors[result]

        win = 0

        if bet_choice_number is not None:
            if bet_choice_number == result:
                win = bet_amount * 35

        elif bet_choice_color != "None":
            if bet_choice_color == color:
                if color == "green":
                    win = bet_amount * 36
                else:
                    win = bet_amount * 2

        current_user.balance += win
        userbalancelabel.config(text=f"{current_user.balance:.2f} $")
        balance_var.set(f"Ваш баланс : {current_user.balance:.2f} $")

        saveUsers()

        selected_number["value"] = None
        number_display.config(text="Выбрано число: ",font=("Arial",18,"bold"))
        bet_color.set("None")

        result_label.config(text=f"Выпало число {result} ({color}), выигрыш: {win}$",font=("Arial",18,"bold"))

    buttons_frame = Frame(right_frame, bg="#8B0000")
    buttons_frame.pack(pady=5)

    btn_decrease = Button(buttons_frame, text="-5", bg="#B22222", fg="white",
                          font=("Arial", 14, "bold"), command=minus_bet, width=5)
    btn_decrease.pack(side="left", padx=5)

    btn_increase = Button(buttons_frame, text="+5", bg="#B22222", fg="white",
                          font=("Arial", 14, "bold"), command=plus_bet, width=5)
    btn_increase.pack(side="left", padx=5)

    btn_max = Button(buttons_frame, text="Макс", bg="#B22222", fg="white",
                     font=("Arial", 14, "bold"), command=max_bet, width=5)
    btn_max.pack(side="left", padx=5)

    spin_button = Button(right_frame, text="Крутить", font=("Arial", 18, "bold"), bg="gold", command=spin)
    spin_button.pack(pady=20)







def mines():
    rows, cols = 5, 5
    mine_count = 5

    minesWindow = Toplevel()
    minesWindow.title("Мины")
    minesWindow.geometry("1000x800")
    minesWindow.iconbitmap("images/cherry.ico")
    minesWindow.configure(bg="#8B0000")

    headframe = Frame(master=minesWindow, bg="gold", bd=5, relief="raised")
    headframe.pack(fill='x', pady=5)

    slotsLabel = Label(master=headframe, text="💣 Минное поле 💣", font=("Impact", 32),background="#8B0000", fg="white")
    slotsLabel.pack(pady=10)

    content_frame = Frame(minesWindow, bg="#8B0000")
    content_frame.pack(fill="both", expand=True, padx=20, pady=10)



    minesframe = Frame(content_frame, bg="#8B0000")
    minesframe.pack(side=LEFT, anchor="n")

    betframe = Frame(content_frame, bg="#8B0000")
    betframe.pack(side=LEFT, padx=50,fill="y")

    bet_bottom = Frame(betframe, bg="#8B0000")
    bet_bottom.pack(side=BOTTOM, pady=60)

    bet_entry = Entry(bet_bottom, font=("Arial", 18))
    bet_entry.insert(0, "10")
    bet_entry.pack(pady=5)

    userbalancelabel = Label(master=betframe, text=f"Ваш баланс: {current_user.balance:.2f} $",
                             font=("Arial", 20, "bold"), bg="#006400", fg="gold")
    userbalancelabel.pack(pady=10)

    result_label = Label(master=betframe, text=f"Вы выиграли: $0", font=("Arial",18,"bold"), bg="#8B0000", fg="white")
    result_label.pack(pady=20)


    gem = PhotoImage(file="images/gem.png")
    bomb = PhotoImage(file="images/bomb.png")
    question = PhotoImage(file="images/question.png")

    buttons = []

    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(None)
        buttons.append(row)
    win=0
    mines = []




    for r in range(rows):
        for c in range(cols):
            b = tk.Button(minesframe, image=question)
            b.grid(row=r, column=c, padx=1, pady=1)
            buttons[r][c] = b
    def start():
        try:
            bet_amount = float(bet_entry.get())
        except ValueError:
            showerror("Ошибка", "Введите число для ставки!")
            return

        if bet_amount <= 0:
            showerror("Ошибка", "Ставка должна быть положительной!")
            return
        if bet_amount < 10:
            showerror("Ошибка", "Минимальная ставка 10$")
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")
            return

        if bet_amount > current_user.balance:
            showerror("Ошибка", "Недостаточно средств!")
            return
        current_user.balance -=bet_amount
        userbalancelabel.config(text=f"Ваш баланс: {current_user.balance:.2f} $")

        win = 0
        mines.clear()
        while len(mines) < mine_count:
            r, c = random.randint(0, rows - 1), random.randint(0, cols - 1)
            if (r, c) not in mines:
                mines.append((r, c))

        for r in range(rows):
            for c in range(cols):
                b = tk.Button(minesframe, image=question,command=lambda r=r, c=c: click(r, c))
                b.grid(row=r, column=c, padx=1, pady=1)
                buttons[r][c] = b

        stop_button.config(state="normal")

    def click(r, c):
        nonlocal win
        bet=float(bet_entry.get())

        if (r, c) in mines:
            buttons[r][c].config(image=bomb, bg="red")
            for row in buttons:
                for btn in row:
                    btn.config(state="disabled")
                    win = 0
            showinfo("Игра окончена", "Вы наткнулись на мину!")
            saveUsers()

        else:
            win +=bet*1.2
            buttons[r][c].config(image=gem, bg="green", state="disabled")
            result_label.config(text=f"Вы выиграли: ${win:.2f}",font=("Arial",18,"bold"))

    def stop():
        nonlocal win
        result_label.config(text=f"Игра остановлена. Вы выиграли: ${win:.2f}",font=("Arial",18,"bold"))
        current_user.balance+=win
        saveUsers()

        userbalancelabel.config(text=f"Ваш баланс: {current_user.balance:.2f} $")
        balance_var.set(f"Ваш баланс : {current_user.balance:.2f} $")

        for row in buttons:
            for btn in row:
                btn.config(state="disabled")
        stop_button.config(state="disabled")


    def plus_bet():
        try:
            current = float(bet_entry.get())
            bet_entry.delete(0, END)
            bet_entry.insert(0, str(current + 5))
        except ValueError:
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")

    def minus_bet():
        try:
            current = float(bet_entry.get())
            current = max(10, current - 5)
            bet_entry.delete(0, END)
            bet_entry.insert(0, str(current))
        except ValueError:
            bet_entry.delete(0, END)
            bet_entry.insert(0, "10")

    def max_bet():
        bet_entry.delete(0, END)
        bet_entry.insert(0, f"{current_user.balance:.2f}")

    btn_decrease = Button(bet_bottom, text="-5", bg="#B22222", fg="white",
                          font=("Arial", 14, "bold"), command=minus_bet, width=5)
    btn_decrease.pack(side="left", padx=5)

    btn_increase = Button(bet_bottom, text="+5", bg="#B22222", fg="white",
                          font=("Arial", 14, "bold"), command=plus_bet, width=5)
    btn_increase.pack(side="left", padx=5)

    btn_max = Button(bet_bottom, text="Макс", bg="#B22222", fg="white",
                     font=("Arial", 14, "bold"), command=max_bet, width=5)
    btn_max.pack(side="left", padx=5)


    start_button = Button(content_frame, text="Начать", font=("Arial", 18, "bold"), bg="gold", command=start)
    start_button.place(x=120, y=550, width=120, height=50)

    stop_button = Button(content_frame, text="Стоп", font=("Arial", 18, "bold"), bg="gold",command=stop)
    stop_button.place(x=260, y=550, width=120, height=50)








def loadFileUsers():
    global users
    with open(filenameUsers, "rb") as file:
        users = load(file)


def enterToProgram():
    flaq = False
    loadFileUsers()

    for user in users:
        if loginEntry.get() == user.login:
            if passwordEntry.get() == user.password:
                global current_user
                current_user = user
                flaq = True
                break



    if flaq == True:
        showinfo("Вход успешен!", f"Добро пожаловать и удачи, {loginEntry.get()}...")


        login = loginEntry.get()
        password = passwordEntry.get()

        loginWindow.withdraw()
        mainWindow = Toplevel()
        mainWindow.geometry("1000x800")
        mainWindow.title("Главное меню")
        mainWindow.iconbitmap("images/cherry.ico")

        photo = PhotoImage(file="images/bomb (5).png")
        rulet = PhotoImage(file="images/wheel.png")
        wallet = PhotoImage(file="images/wallet.png")
        jackpot = PhotoImage(file="images/jackpot.png")
        poster = PhotoImage(file="images/poster.png")

        global balance_var
        balance_var = StringVar()
        balance_var.set(f"Ваш баланс : {float(current_user.balance):.2f} $")

        buttons_frame = ttk.Frame(master=mainWindow, borderwidth=10, relief=GROOVE, padding=[0, 5])
        buttons_frame.pack(fill="x")

        btn_bet = Button(master=buttons_frame, text="Минное поле", image=photo, compound="top",bg="#8B0000",fg="white",font=("Arial", 16,"bold"),command=mines)
        btn_bet.pack(side="left", expand=True, fill="both")

        btn_roulette = Button(master=buttons_frame, text="Рулетка", image=rulet, command=roulette, compound="top",bg="#8B0000",fg="white",font=("Arial", 16,"bold"))
        btn_roulette.pack(side="left", expand=True, fill="both")

        btn_slots = Button(master=buttons_frame, text="Слоты", command=slots, image=jackpot, compound="top",bg="#8B0000",fg="white",font=("Arial", 16,"bold"))
        btn_slots.pack(side="left", expand=True, fill="both")

        btn_balance = Button(master=buttons_frame, textvariable=balance_var, command=balance, image=wallet,compound="top",bg="#8B0000",fg="white",font=("Arial", 16,"bold"))
        btn_balance.pack(side="left", expand=True, fill="both")

        poster_frame = Frame(master=mainWindow, bg="#8B0000")
        poster_frame.pack(fill="both", expand=True, padx=10, pady=10)

        adlabel = Label(master=poster_frame, image=poster,text="🎰 Добро пожаловать в CASINO ROYALE! 🎰",font=("Impact", 18), bg="#8B0000", fg="gold", compound="bottom")
        adlabel.pack(fill="both", expand=True)


        mainWindow.mainloop()
    else:
        showerror("Вход", "Вы ввели неверные данные...")
        loginEntry.delete(0, END)
        passwordEntry.delete(0, END)
filenameUsers = "users.dat"
users = []

def saveUsers():
    with open(filenameUsers, "wb") as file:
        dump(users, file)




loadFileUsers()

loginWindow = Tk()
loginWindow.geometry("400x250+500+200")
loginWindow.title("Вход")
loginWindow.iconbitmap("images/cherry.ico")
loginWindow.resizable(False, False)
loginWindow.config(background="#8B0000")

enterLabel =Label(text="🎰 CASINO ROYALE 🎰", font=("Arial", 20,"bold"),background="#8B0000",fg="gold")
enterLabel.pack(pady=20)


enterFrame = Frame(master=loginWindow,bg="#8B0000")
enterFrame.pack(pady=10)


loginLabel = Label(master=enterFrame, text="Логин", font=("Arial", 16),bg='#8B0000',fg='white')
loginLabel.grid(row=0, column=0,padx=10,pady=5,sticky='e')

loginEntry = Entry(master=enterFrame,background='white',fg="black")
loginEntry.grid(row=0, column=1,padx=10,pady=5)

passwordLabel = Label(master=enterFrame, text="Пароль", font=("Arial", 16), bg='#8B0000',fg='white')
passwordLabel.grid(row=1, column=0,padx=10,pady=5,sticky='e')

passwordEntry = Entry(master=enterFrame, show="*",bg='white',fg='black')
passwordEntry.grid(row=1, column=1,padx=10,pady=5)


loginButtonsFrame = Frame(master=loginWindow,bg='#8B0000')
loginButtonsFrame.pack(pady=20)






loginButton = tk.Button(master=loginButtonsFrame, text="🎲 Войти", command=enterToProgram,font=("Arial", 12, "bold"),background="#B22222",foreground="black")
loginButton.grid(row=0, column=1, padx=7)

def regWindow():
    registerWin = Toplevel()


    registerWin.geometry("400x250+500+200")
    registerWin.title("Регистрация")
    registerWin.iconbitmap("images/cherry.ico")
    registerWin.resizable(False, False)
    registerWin.configure(bg="#8B0000")
    titleLabel = tk.Label(master=registerWin, text="🃏 РЕГИСТРАЦИЯ 🃏", font=("Arial Black", 20, "bold"), bg="#8B0000",fg="gold")
    titleLabel.pack(pady=20)

    regFrame = Frame(master=registerWin, borderwidth=1, relief=SOLID, bg='#8B0000')
    regFrame.pack(pady=10)

    loginLabelReg = Label(master=regFrame, text="Логин", font=("Arial", 16,"bold"), bg='#8B0000',fg="white")
    loginLabelReg.grid(row=0, column=0, padx=10, pady=5, sticky="e")

    loginEntryReg = Entry(master=regFrame, bg="white", fg="black")
    loginEntryReg.grid(row=0, column=1 ,pady=5)

    passwordLabelReg = Label(master=regFrame, text="Пароль", font=("Arial", 16,"bold"), bg='#8B0000',fg="white")
    passwordLabelReg.grid(row=1, column=0, padx=10, pady=5, sticky="e")

    passwordEntryReg = Entry(master=regFrame, show="*", bg="white", fg="black")
    passwordEntryReg.grid(row=1, column=1,pady=5,)
    regFrame.pack(anchor="n", fill=X)

    def submitRegistration():
        login = loginEntryReg.get()
        password = passwordEntryReg.get()

        user = User(login, password, 0)

        flaq = True

        if login == "" or password == "":
            flaq = False
            showerror("Ошибка!", "Поля ввода пустые")

        for u in users:
            if user.login == u.login:
                if user.password == u.password:
                    showerror("Ошибка!", "Такой пользователь существует")
                    flaq = False

        if flaq == True:
            users.append(user)
            saveUsers()
            showinfo("Успех!", "Пользователь добавлен!")
            registerWin.destroy()

    regButton = tk.Button(master=registerWin, text="Зарегистрироваться", command=submitRegistration,background="#B22222",foreground="black",font=("Arial", 12, "bold"))
    regButton.pack(pady=20)


registrationButton = tk.Button(master=loginButtonsFrame, text=" 🃏 Регистрация", command=regWindow,font=("Arial", 12, "bold"),background="#B22222",foreground="black")
registrationButton.grid(row=0, column=2,padx=7)



loginWindow.mainloop()