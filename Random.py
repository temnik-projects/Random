from tkinter import *
from tkinter.ttk import Combobox
from random import randint
from pyperclip import copy


def random():


    r = Tk()
    r.title('Random')
    r.geometry('300x300')
    r.configure(bg='lavender')
    r.resizable(0, 0)
    r.columnconfigure([0,1], weight=1, minsize=100)
    r.rowconfigure([0,1,2,3,4], weight=1, minsize=30)


    with open("worden.txt") as file:
        wordsen= file.read()
    wordlyen = []
    wordlyen = wordsen.split("\n")


    with open("wordru.txt") as file:
        wordsru= file.read()
    wordlyru = []
    wordlyru = wordsru.split("\n")


    
    with open("language.txt") as file:
        l = int(file.read())



    def number():
        rn = Tk()
        rn.title(f'{'Random Number' if l==1 else 'Случайное число'}')
        rn.geometry('300x300')
        rn.configure(bg='lavender')
        rn.resizable(0, 0)
        rn.columnconfigure([0,1], weight=1, minsize=100)
        rn.rowconfigure([0,1,2,3,4], weight=1, minsize=30)
        def gene():
            def cop():
                copy(nu)
            if int(spinfrom.get()) <=int(spinto.get()):
                global nu
                nu = randint(int(spinfrom.get()), int(spinto.get()))
                lbl = Label(rn, text=f'{nu}', font=("Britanic Bold", 25, 'bold'),bg='lavender', fg='midnight blue')  
                lbl.grid(column=0, row=4, sticky="nsew", columnspan=2)
                btn = Button(rn, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=cop, bg='light steel blue', fg='midnight blue', relief = "ridge")  
                btn.grid(column=1, row=4, sticky="es", padx = 5, pady = 5)
        lbl = Label(rn, text=f'{'Random Number' if l==1 else 'Случайное число'}', font=("Britanic Bold", 23, "bold"),bg='lavender', fg='midnight blue')
        lbl.grid(column=0, row=0, sticky="ns", columnspan=2)
        lbl = Label(rn, text=f'{'from' if l==1 else 'от'}', font=("Britanic Bold", 15),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=1)
        lbl = Label(rn, text=f'{'to' if l==1 else 'до'}', font=("Britanic Bold", 15),bg='lavender', fg='midnight blue')  
        lbl.grid(column=1, row=1)
        spinfrom = Entry(rn, bg = 'white smoke', fg='midnight blue', font=("Britanic Bold", 15))
        spinfrom.grid(column=0, row=2, sticky="nsew", padx = 5, pady = 10)
        spinto = Entry(rn, bg = 'white smoke', fg='midnight blue', font=("Britanic Bold", 15))
        spinto.grid(column=1, row=2, sticky="nsew", padx = 5, pady = 10)
        btn = Button(rn, text=f"{'Generation' if l==1 else 'Генерировать'}", font=("Britanic Bold", 15, "bold"), width=12, height = 1, command=gene, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=0, row=3, sticky="ns", columnspan=2)
        lbl = Label(rn, text=f' ', font=("Britanic Bold", 25, 'bold'),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=4, sticky="nsew")
        btn = Button(rn, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=4, sticky="es", padx = 5, pady = 5)
        rn.mainloop()




    def word():
        rw = Tk()
        rw.title(f'{'Random Word' if l==1 else 'Случайное слово'}')
        rw.geometry('350x200')
        rw.configure(bg='lavender')
        rw.resizable(0, 0)
        rw.columnconfigure([0,1], weight=1, minsize=100)
        rw.rowconfigure([0,1,2], weight=1, minsize=30)
        def gene():
            global word
            def cop():
                copy(word)
            if l == 1:
                word = wordlyen[randint(0, len(wordlyen))]
            else:
                word = wordlyru[randint(0, len(wordlyru))]
            lbl = Label(rw, text=f'{word}', font=("Britanic Bold", 20, 'bold'),bg='lavender', fg='midnight blue')  
            lbl.grid(column=0, row=2, sticky="nsew", columnspan=2)
            btn = Button(rw, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=cop, bg='light steel blue', fg='midnight blue', relief = "ridge")  
            btn.grid(column=1, row=2, sticky="es", padx = 5, pady = 5)
        lbl = Label(rw, text=f'{'Random Word' if l==1 else 'Случайное слово'}', font=("Britanic Bold", 23, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=0, sticky="ns", columnspan=2)
        btn = Button(rw, text=f'{'Generation' if l==1 else 'Генерировать'}', font=("Britanic Bold", 15, "bold"), width=12, height = 1, command=gene, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=0, row=1, sticky="ns", columnspan=2)
        lbl = Label(rw, text=f' ', font=("Britanic Bold", 20),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=2, sticky="nsew", columnspan=2)
        btn = Button(rw, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=2, sticky="es", padx = 5, pady = 5)





    def obje():
        ro = Tk()
        ro.title(f'{'Random Object' if l==1 else 'Случайный объект'}')
        ro.geometry('300x300')
        ro.configure(bg='lavender')
        ro.resizable(0, 0)
        ro.columnconfigure([0,1], weight=1, minsize=100)
        ro.rowconfigure([0,1,2,3,4], weight=1, minsize=30)
        obj = []
        def gene():
            def cop():
                copy(ob)
            obj = text_box.get("1.0",END).split('\n')
            obj.pop(-1)
            if len(obj) > 0:
                global ob
                ob = obj[randint(0, len(obj)-1)]
                lbl = Label(ro, text=f'{ob}', font=("Britanic Bold", 20, 'bold'),bg='lavender', fg='midnight blue')  
                lbl.grid(column=0, row=4, sticky="nsew", columnspan=2)
                btn = Button(ro, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=cop, bg='light steel blue', fg='midnight blue', relief = "ridge")  
                btn.grid(column=1, row=4, sticky="es", padx = 5, pady = 5)
        lbl = Label(ro, text=f'{'Random Object' if l==1 else 'Случайный объект'}', font=("Britanic Bold", 23, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=0, sticky="ns", columnspan=2)
        lbl = Label(ro, text=f'{'New object - new paragraph' if l==1 else 'Новый объект - новая строка'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=1, sticky="ns", columnspan=2)
        text_box = Text(ro, height = 4, bg = 'white smoke', fg='midnight blue', font=("Britanic Bold", 15))
        text_box.grid(column=0, row=2, padx = 5, columnspan=2)
        btn = Button(ro, text=f'{'Generation' if l==1 else 'Генерировать'}', font=("Britanic Bold", 15, "bold"), width=12, height = 1, command=gene, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=0, row=3, sticky="ns", columnspan=2)
        lbl = Label(ro, text='', font=("Britanic Bold", 23, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=4, sticky="ns", columnspan=2)
        btn = Button(ro, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=4, sticky="es", padx = 5, pady = 5)

     
    def settings():
        rs = Tk()
        rs.title(f'{'Settings' if l==1 else 'Настройки'}')
        rs.geometry('350x400')
        rs.configure(bg='lavender')
        rs.resizable(0, 0)
        rs.columnconfigure([0], weight=1, minsize=200)
        rs.columnconfigure([0], weight=1, minsize=100)
        rs.rowconfigure([0,1,2,3,4,5,6,7,8,9,10], weight=1, minsize=30)
        def save():
            with open("language.txt", "w+") as file:
                file.writelines(str(li.index(combo.get())+1))
            rs.destroy()
            r.destroy()
            random()
        def copy1():
            copy(f'{'https://temnik-projecs.tilda.ws/' if l==1 else 'https://temnik-projecs.tilda.ws/temnik-projects-ru'}')
        def copy2():
            copy(f'{'https://temnik-projecs.tilda.ws/apps' if l==1 else 'https://temnik-projecs.tilda.ws/apps-ru'}')
        def copy3():
            copy(f'{'https://temnik-projecs.tilda.ws/random' if l==1 else 'https://temnik-projecs.tilda.ws/random-ru'}')
        def copy4():
            copy(f'{'https://temnik-projecs.tilda.ws/appeal' if l==1 else 'https://temnik-projecs.tilda.ws/appeal-ru'}')
        lbl = Label(rs, text=f'{'Settings' if l==1 else 'Настройки'}', font=("Britanic Bold", 23, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=0, sticky="ns", columnspan=2)
        lbl = Label(rs, text=f'{'Language' if l==1 else 'Язык'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=1, sticky="ns", columnspan=2)
        li = ['English', 'Русский']
        combo = Combobox(rs)  
        combo['values'] = tuple(li)  
        combo.current(0)
        combo.grid(column=0, row=2)
        btn = Button(rs, text="OK", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=save, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=2, sticky="ns")
        lbl = Label(rs, text=f'{'Page of developer' if l==1 else 'Страница разработчика'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=3, sticky="ns")
        lbl = Label(rs, text=f'{'https://temnik-projecs.tilda.ws/' if l==1 else 'https://temnik-projecs.tilda.ws/temnik-projects-ru'}', font=("Britanic Bold", 8, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=4, sticky="ns")
        btn = Button(rs, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=copy1, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=3, sticky="ns", rowspan=2, pady = 5)
        lbl = Label(rs, text=f'{'More apps' if l==1 else 'Больше приложений'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=5, sticky="ns")
        lbl = Label(rs, text=f'{'https://temnik-projecs.tilda.ws/apps' if l==1 else 'https://temnik-projecs.tilda.ws/apps-ru'}', font=("Britanic Bold", 10, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=6, sticky="ns")
        btn = Button(rs, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=copy2, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=5, sticky="ns", rowspan=2, pady = 5)
        lbl = Label(rs, text=f'{'Page of apps' if l==1 else 'Страница приложения'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=7, sticky="ns")
        lbl = Label(rs, text=f'{'https://temnik-projecs.tilda.ws/random' if l==1 else 'https://temnik-projecs.tilda.ws/random-ru'}', font=("Britanic Bold", 10, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=8, sticky="ns")
        btn = Button(rs, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=copy3, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=7, sticky="ns", rowspan=2, pady = 5)
        lbl = Label(rs, text=f'{'Appeal' if l==1 else 'Связь с разработчиком'}', font=("Britanic Bold", 15, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=9, sticky="ns")
        lbl = Label(rs, text=f'{'https://temnik-projecs.tilda.ws/appeal' if l==1 else 'https://temnik-projecs.tilda.ws/appeal-ru'}', font=("Britanic Bold", 10, "bold"),bg='lavender', fg='midnight blue')  
        lbl.grid(column=0, row=10, sticky="ns")
        btn = Button(rs, text="❏", font=("Britanic Bold", 15, "bold"), width=3, height = 1, command=copy4, bg='light steel blue', fg='midnight blue', relief = "ridge")  
        btn.grid(column=1, row=9, sticky="ns", rowspan=2, pady = 5)
        rs.mainloop()
        
        




    lbl = Label(r, text=f'Random', font=("Britanic Bold", 30, "bold"),bg='lavender', fg='midnight blue')  
    lbl.grid(column=0, row=0, sticky="ns", columnspan=2, pady = 20)
    btn = Button(r, text=f"{'Random Number' if l==1 else 'Случайное число'}", font=("Britanic Bold", 15, "bold"), width=18, height = 1, command=number, bg='light steel blue', fg='midnight blue', relief = "ridge", pady = 10)  
    btn.grid(column=0, row=1, sticky="ns", columnspan=2, pady = 5)
    btn = Button(r, text=f"{'Random Word' if l==1 else 'Случайное слово'}", font=("Britanic Bold", 15, "bold"), width=18, height = 1, command=word, bg='light steel blue', fg='midnight blue', relief = "ridge", pady = 10)  
    btn.grid(column=0, row=2, sticky="ns", columnspan=2, pady = 5)
    btn = Button(r, text=f"{'Random Object' if l==1 else 'Случайный объект'}", font=("Britanic Bold", 15, "bold"), width=18, height = 1, command=obje, bg='light steel blue', fg='midnight blue', relief = "ridge", pady = 10)  
    btn.grid(column=0, row=3, sticky="ns", columnspan=2, pady = 5)
    btn = Button(r, text="⚙", font=("Britanic Bold", 15, "bold"), width=2, height = 1, command=settings, bg='light steel blue', fg='midnight blue', relief = "ridge")  
    btn.grid(column=1, row=0, sticky="en", columnspan=1, pady = 5, padx = 5)
    r.mainloop()


random()
