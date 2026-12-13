"""
    Интерфейс программы
"""
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from src.states import AllStates

class App(ctk.CTk):
    """
        Само приложение. В этом классе все остальные окна и возможно какая-то доп логика
    """
    def __init__(self):
        super().__init__()

        self.geometry('790x710')
        self.title("Многостраничное приложение")

        #Переменные из отдельного файла
        self.states = AllStates(self)

        #Вкладки через Notebook
        self.__notebook = ttk.Notebook(self)
        self.__notebook.pack(expand=True, fill='both')

        #Фреймы для страниц
        self.__portfolio = Portfolio(self.__notebook, self.states)
        self.__transactions = TransactionHistory(self.__notebook, self.states)
        self.__analytics = Analytics(self.__notebook, self.states)

        #Делаем из фреймов вкладки
        self.__notebook.add(self.__portfolio, text="Портфель")
        self.__notebook.add(self.__transactions, text="История сделок")
        self.__notebook.add(self.__analytics, text="Аналитика")

        #Отключаю видимость вкладок для создания кастомных кнопок перехода
        #style = ttk.Style()
        #style.layout('TNotebook.Tab', [])

class Portfolio(ttk.Frame):
    """
        Это вкладка Портфель
    """
    def __init__(self, parent, state):
        super().__init__(parent)

        self.state = state
        self.app = parent

        default_font = ("Arial", 28)

        #Контейнер для показания общего баланса
        self.__current_actives = ctk.CTkFrame(master=self, width=400, height=200, fg_color="#D9D9D9", corner_radius=18)
        self.__current_actives.pack_propagate(False)
        self.__current_actives.grid(row=0, column=0, rowspan=2, columnspan=4, padx=20, pady=15, sticky='nsew')
        ctk.CTkLabel(self.__current_actives, text="СТОИМОСТЬ АКТИВОВ", text_color="#000000", font=default_font).pack(pady=15)
        #Контейнер для данных
        self.__actives_data = ctk.CTkFrame(master=self.__current_actives, fg_color="#EDE0E0", corner_radius=12, width=400, height=210)
        self.__actives_data.pack(fill='both', expand=True, padx=0, pady=0)
        ctk.CTkLabel(self.__actives_data, text=state.currency_actives.get(),
                     text_color="#000000", font=default_font).pack(ipadx=50, ipady=90, fill='both')

        #Контейнер для общего P&L
        self.__all_pnl = ctk.CTkFrame(master=self, width=300, height=200, fg_color="#D9D9D9", corner_radius=18)
        self.__all_pnl.pack_propagate(False)
        self.__all_pnl.grid(row=0, column=4, rowspan=2, columnspan=2, padx=25, pady=15)
        ctk.CTkLabel(self.__all_pnl, text="Наше положение", text_color="#000000", font=default_font).pack(pady=15)
        #Контейнер для данных
        self.__actives_pnl = ctk.CTkFrame(master=self.__all_pnl, fg_color="#EDE0E0", corner_radius=12, width=300, height=210)
        self.__actives_pnl.pack(fill='both', expand=True, padx=0, pady=0)
        ctk.CTkLabel(self.__actives_pnl, text=state.currency_pnl.get(), text_color="#000000",
                     font=default_font).pack(ipadx=50, ipady=90, fill='both')

        #Контейнер для лучшего и худшего
        self.__best_worst = ctk.CTkFrame(master=self, width=750, height=150, fg_color="#D9D9D9", corner_radius=18)
        self.__best_worst.pack_propagate(False)
        self.__best_worst.grid(row=2, column=0, rowspan=2, columnspan=6, padx=11, pady=15)
        #лучший
        self.__best = ctk.CTkFrame(master=self.__best_worst, width=350, height=125, fg_color="#C5E8BA", corner_radius=18)
        self.__best.pack_propagate(False)
        self.__best.pack(side='left', padx=15)
        #данные
        ctk.CTkLabel(self.__best, text="Лучший", text_color="#000000", font=default_font).pack()
        ctk.CTkLabel(self.__best, text=state.best_coin.get(), text_color="#000000", font=default_font).pack(pady=25)
        #худший
        self.__worst = ctk.CTkFrame(master=self.__best_worst, width=350, height=125, fg_color="#EBC8C8", corner_radius=18)
        self.__worst.pack_propagate(False)
        self.__worst.pack(side='right', padx=15)
        #данные
        ctk.CTkLabel(self.__worst, text="Худший", text_color="#000000", font=default_font).pack()
        ctk.CTkLabel(self.__worst, text=state.worst_coin.get(), text_color="#000000", font=default_font).pack(pady=25)

        #Табличка
        self.__table_holder = ctk.CTkFrame(master=self, width=750, height=250, fg_color="#D9D9D9", corner_radius=18)
        self.__table_holder.pack_propagate(False)
        self.__table_holder.grid(row=4, column=0, rowspan=2, columnspan=6, padx=11, pady=15)
        #данные
        columns = ('coin', "amount", "avg_buy", "currency_price", "delta_24", "all_cost")
        self.__table = ttk.Treeview(self.__table_holder, columns=columns, show="headings")
        self.__table.pack(fill='both', expand=True)

        self.__table.heading('coin', text='монета')
        self.__table.heading('amount', text='количество')
        self.__table.heading('avg_buy', text='средняя цена покупки')
        self.__table.heading('currency_price', text='текущая цена')
        self.__table.heading('delta_24', text='изменение за 24ч')
        self.__table.heading('all_cost', text='стоимость позиции')

        self.__table.column("#1", stretch=False, width=120)
        self.__table.column("#2", stretch=False, width=120)
        self.__table.column("#3", stretch=False, width=150)
        self.__table.column("#4", stretch=False, width=120)
        self.__table.column("#5", stretch=False, width=120)
        self.__table.column("#6", stretch=False, width=120)


class TransactionHistory(tk.Canvas):
    """
        Это вкладка истории сделок
    """
    def __init__(self, parent, state):
        super().__init__(parent)

        #скролл
        self.__scrollbar = ctk.CTkScrollbar(self, orientation='vertical', command=self.yview)
        self.configure(yscrollcommand=self.__scrollbar.set)
        self.__scrollbar.pack(side='right', fill='y')

        #фрейм, который будет крутиться
        self.__test_frame = ttk.Frame(self)
        self.__test_frame.bind("<Configure>",lambda e: self.configure(scrollregion=self.bbox("all")))

        self.create_window((0, 0), window=self.__test_frame, anchor="nw")

        #таблица
        self.__table_frame = ctk.CTkFrame(master=self.__test_frame, width=750, height=230, fg_color="#D9D9D9", corner_radius=18)
        self.__table_frame.pack(padx=10, pady=15)
        self.__table_frame.pack_propagate(False)

        #график портфеля
        self.__graph_frame = ctk.CTkFrame(master=self.__test_frame, width=750, height=230, fg_color="#D9D9D9", corner_radius=18)
        self.__graph_frame.pack(padx=10, pady=15)
        self.__graph_frame.pack_propagate(False)

        #график-пирог
        self.__pie_frame = ctk.CTkFrame(master=self.__test_frame, width=750, height=460, fg_color="#D9D9D9", corner_radius=18)
        self.__pie_frame.pack(padx=10, pady=15)
        self.__pie_frame.pack_propagate(False)


class Analytics(ttk.Frame):
    """
        Это вкладка аналитики
    """
    def __init__(self, parent, state):
        super().__init__(parent)
        self.state = state
        self.app = parent

        #Выбор монетки
        self.__coin = ctk.CTkComboBox(master=self, width=300, height=50, values=state.coins_list,
                variable=state.coin_choose, font=('Arial', 25), fg_color="#D9D9D9", corner_radius=8, text_color='#000000')
        self.__coin.grid(row=0, column=1, columnspan=4, pady=15)

        #график
        self.__graph_frame = ctk.CTkFrame(master=self, width=750, height=230, fg_color="#D9D9D9", corner_radius=18)
        self.__graph_frame.grid(row=1, column=0, columnspan=6,rowspan=2, pady=15, padx=20)
        self.__graph_frame.pack_propagate(False)
        #показатели
        self.__data = ctk.CTkFrame(master=self, width=750, height=260, fg_color="#D9D9D9", corner_radius=18)
        self.__data.grid(row=3, column=0, columnspan=6,rowspan=2, pady=15, padx=10)
        self.__data.pack_propagate(False)
        #данные мин/макс
        self.__min_maks = ctk.CTkFrame(master=self.__data, width=230, height=230, fg_color="transparent", corner_radius=18)
        self.__min_maks.grid(row=0, column=0, pady=15, padx=15)
        self.__min_maks.pack_propagate(False)
        #мин
        self.__mini = ctk.CTkFrame(master=self.__min_maks, width=230, height=100, fg_color="#EDF3E8", corner_radius=18)
        self.__mini.pack()
        self.__mini.pack_propagate(False)
        ctk.CTkLabel(master=self.__mini, text=state.min_coin_price.get(), text_color='#000000', font=('Arial', 28)).pack(pady=35, padx=50)
        #макс
        self.__maxi = ctk.CTkFrame(master=self.__min_maks, width=230, height=100, fg_color="#F3E9E8", corner_radius=18)
        self.__maxi.pack(side='bottom')
        self.__maxi.pack_propagate(False)
        ctk.CTkLabel(master=self.__maxi, text=state.max_coin_price.get(), text_color='#000000', font=('Arial', 28)).pack(pady=35, padx=50)
        #волатильность
        self.__volatilnost = ctk.CTkFrame(master=self.__data, width=230, height=230, fg_color="#F3F1E8", corner_radius=18)
        self.__volatilnost.grid(row=0, column=1, pady=15)
        self.__volatilnost.pack_propagate(False)
        ctk.CTkLabel(master=self.__volatilnost, text=state.volatilnaya_price.get(),
                     text_color='#000000', font=('Arial', 28)).pack(pady=100, padx=50)
        #среднее
        self.__avg = ctk.CTkFrame(master=self.__data, width=230, height=230, fg_color="#E8F3F1", corner_radius=18)
        self.__avg.grid(row=0, column=2, pady=35, padx=15)
        self.__avg.pack_propagate(False)
        ctk.CTkLabel(master=self.__avg, text=state.avg_price.get(), text_color='#000000', font=('Arial', 28)).pack(pady=100, padx=50)
