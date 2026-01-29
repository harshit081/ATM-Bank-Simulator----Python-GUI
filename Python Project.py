#Importing necessary modules
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

var=0
acno=""
PIN=0
customer={'41522026':1234,'41522019':1234}
balance={'41522026':30000,'41522019':30000}

while var==0:
    def exits():
        global var
        var=1
        root.destroy()
    # Creating Window
    root = Tk()
    root.geometry('900x600')
    root.config(bg="#002D40")
    root.title("ATM")
    root.minsize(900, 600)
    root.maxsize(900, 600)

    # Welcome message
    t = Text(root, height=5, width=100)
    text = Label(text="Welcome to the", foreground="white", background="#002D40", font="Courier 16 bold")
    text.place(anchor='n', relx=0.5, rely=0.004)
    # Bank Logo Inserting using frame
    frame = Frame(root, width=200, height=100, bg="black")
    frame.grid(row=0, column=0)
    frame.place(anchor='n', relx=0.5, rely=0.04)

    b_img = ImageTk.PhotoImage(Image.open("bank.jpg"))

    # Create a Label Widget to display the Logo
    label = Label(frame, image=b_img)
    label.pack()


    def red():  #logout
        root.destroy()


    def menu(): #menu for operations
        # Create a canvas
        canvas2 = Canvas(root, width=600, height=300, bg='black', highlightthickness=1, highlightbackground="grey")
        canvas2.grid(row=1, column=1)
        canvas2.place(anchor='center', relx=0.5, rely=0.5)

        canvas2.create_text(300, 70, text="Click on the button on both side \n of screen to chose the task",
                            fill="cyan", font="Helvetica(sans-serif) 15 bold")

        # Defining functions
        def depos():        #deposit money
            canvas2.delete("all")
            canvas2.create_text(180, 45, text='Enter the Amount to deposit', fill="white",
                                font="Helvetica(sans-serif) 10 bold", tag="a")

            ent1 = Entry(root, width=27, bg='dark grey', font="Karla")
            canvas2.create_window(260, 70, window=ent1)

            def deposit_money():
                canvas2.delete("all")
                global balance
                try:
                    amount = int(ent1.get())
                    balance[acno] += amount
                    ent1.destroy()
                    canvas2.delete("a")
                    canvas2.create_text(180, 45, text=f'Your balance is {balance[acno]}', fill="red",
                                        font = "Helvetica(sans-serif) 10 bold", tag="b")
                except:
                    canvas2.create_text(180, 80, text="Enter Amount in Numbers in entry box", fill="red",
                                        font="Helvetica(sans-serif) 10 bold")

            # Enter Button
            submit = ttk.Button(canvas2, text="OK")
            submit['command']=lambda b=submit : [b.destroy(), deposit_money()]
            submit.place(width=100, height=25, relx=0.7, rely=0.5)

        def withdrw():  #withdraw money
            canvas2.delete("all")
            canvas2.create_text(180, 45, text='Enter the Amount to withdraw', fill="white",
                                font = "Helvetica(sans-serif) 10 bold", tag="a")

            ent1 = Entry(root, width=27, bg='dark grey', font="Karla")
            canvas2.create_window(260, 70, window=ent1)

            def withdraw_money():
                canvas2.delete("all")
                global balance
                try:
                    amount = int(ent1.get())
                    balance[acno] -= amount
                    ent1.destroy()
                    canvas2.delete("a")
                    canvas2.create_text(180, 45, text=f'Your balance is {balance[acno]} Rs', fill="red",
                                        font="Helvetica(sans-serif) 10 bold", tag="b")
                except:
                    canvas2.create_text(180, 80, text="Enter Amount in Numbers in entry box", fill="red",
                                        font="Helvetica(sans-serif) 10 bold")

            # Enter Button
            submit = ttk.Button(canvas2, text="OK")
            submit['command']=lambda b=submit : [b.destroy(),withdraw_money()]
            submit.place(width=100, height=25, relx=0.7, rely=0.5)

        def balance():
            canvas2.delete("all")
            global balance
            x = balance[acno]

            canvas2.create_text(300, 150, text=f"Your Balance is {x} Rs", fill="#F9F6EE", font="Karla 24")

        def change_pin():
            canvas2.delete("all")
            # Entry pin
            ent1 = Entry(root, width=27, bg='dark grey', font="Karla")
            canvas2.create_window(260, 120, window=ent1)

            canvas2.create_text(160, 95, text='Enter the PIN', fill="white", font="Helvetica(sans-serif) 10 bold")

            def change():
                a = int(ent1.get())
                if customer[acno]==a:
                    canvas2.delete("all")
                    ent2=Entry(root,width=27,bg="dark grey", font="Karla")
                    canvas2.create_window(260,120,window=ent2)

                    def new():
                        global customer
                        n_pin=int(ent2.get())
                        customer[acno]=n_pin
                        canvas2.create_text(160,95, text="PIN changed ,login again")

                    canvas2.create_text(160,95, text="Enter New PIN", fill="white", font="Helvetica(sans-serif) 10 bold")
                    buttn=ttk.Button(canvas2, text="Change")
                    buttn['command']=lambda c=buttn : [c.destroy(),new(),red()]
                    buttn.place(width=100, height=25, relx=0.7, rely=0.5)

                else:
                    canvas2.delete("all")
                    canvas2.create_text(160,95, text="Wrong PIN", fill="red", font="Karla 20")
                    red()

            # Enter Button
            next = ttk.Button(canvas2, text="OK")
            next['command']=lambda b=next : [b.destroy(),change()]
            next.place(width=100, height=25, relx=0.7, rely=0.5)

        # Creating buttons
        s = ttk.Style()
        s.configure('my.TButton', font=('Karla', 12, 'bold'))

        # Creating Withdraw button
        withdraw = ttk.Button(root, text="WITHDRAW", style="my.TButton", command=withdrw)
        withdraw.place(width=105, height=50, relx=0.01, rely=0.35)

        # Creating deposit button
        deposit = ttk.Button(root, text="DEPOSIT", style="my.TButton", command=depos)
        deposit.place(width=105, height=50, relx=0.01, rely=0.5)

        # Creating deposit button
        B_enquiry = ttk.Button(root, text="Balance\nEnquiry", style="my.TButton", command=balance)
        B_enquiry.place(width=105, height=50, relx=0.87, rely=0.35)

        # Change PIN
        change_pin = ttk.Button(root, text="Change\nPIN", style="my.TButton", command=change_pin)
        change_pin.place(width=105, height=50, relx=0.87, rely=0.5)

        # LogOUT
        log_out = ttk.Button(root, text="Log\nOut", style="my.TButton", command=red)
        log_out.place(width=105, height=50, anchor="center", relx=0.3, rely=0.9)

        # exit
        exitbutton = ttk.Button(root, text="Exit", style="my.TButton", command=exits)
        exitbutton.place(width=105, height=50, anchor="center", relx=0.6, rely=0.9)


    def delet(x):
        for i in x:
            i.destroy()


    def log_in():
        # Create a canvas
        canvas1 = Canvas(root, width=600, height=280, bg='black', highlightthickness=1, highlightbackground="grey")
        canvas1.grid(row=1, column=1)
        canvas1.place(anchor='center', relx=0.5, rely=0.5)

        # Entry account number
        entry1 = Entry(root, width=27, bg='dark grey', font="Karla")
        canvas1.create_window(260, 70, window=entry1)

        canvas1.create_text(180, 45, text='Enter the Account number', fill="white",
                            font="Helvetica(sans-serif) 10 bold")

        # Entry pin
        entry2 = Entry(root, width=27, bg='dark grey', font="Karla")
        canvas1.create_window(260, 120, window=entry2)

        canvas1.create_text(160, 95, text='Enter the PIN', fill="white", font="Helvetica(sans-serif) 10 bold")

        def check():
            try:
                global acno
                acno = entry1.get()
                PIN = int(entry2.get())
                if acno in customer:
                    if customer[acno] == PIN:
                        delet([next, canvas1,exitbutton])
                        menu()
                    else:
                        canvas1.create_text(160, 180, text="Wrong PIN! \n PLEASE TRY AGAIN", fill="red")
                else:
                    canvas1.create_text(160, 180, text="Invalid Account Number", fill="red")
            except:
                pass

        # Enter Button
        next = ttk.Button(canvas1, text="OK", command=check)
        next.place(width=100, height=25, relx=0.7, rely=0.5)

        # exit
        exitbutton = ttk.Button(root, text="Exit", style="my.TButton", command=exits)
        exitbutton.place(width=105, height=50, relx=0.8, rely=0.8)

    log_in()
    root.mainloop()
