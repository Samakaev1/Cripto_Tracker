from tkinter import StringVar, IntVar, BooleanVar, DoubleVar

class AllStates:
    """Все переменные для логики"""
    def __init__(self, master):
        self.best_coin = StringVar(master=master, value='coin best')
        self.worst_coin = StringVar(master=master, value='coin worst')
        self.currency_actives = StringVar(master=master, value='XXXXXX.XX $')
        self.currency_pnl = StringVar(master=master, value="XXXX.XX %")

        self.coin_choose = StringVar(master=master, value='')
        self.coins_list = ['coin1', 'coin2']

        self.min_coin_price = StringVar(master=master, value='MIN')
        self.max_coin_price = StringVar(master=master, value='MAX')
        self.volatilnaya_price = StringVar(master=master, value='VOLATIL')
        self.avg_price = StringVar(master=master, value='AVG')
