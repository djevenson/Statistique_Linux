import customtkinter as ctk
from View import View
from Collect import Collect
class Control:
    def __init__(self):
        self.view = View()
        self.collect = Collect()
        
        self.collect.collecter()

        self.view.label_tete.configure(text=f"TABLEAU: {self.collect.table_titre}")
        self.view.label_pied.configure(text=f"SOURCE: {self.collect.table_source}")
    
        self.view.afficher_tableau(self.collect.table_modalite,0)
        self.view.afficher_tableau(self.collect.ni_list,1)
        self.view.afficher_tableau(self.collect.hi_list,2)
        self.view.afficher_tableau(self.collect.fi_list,3)
        self.view.afficher_tableau(self.collect.Ni_cumul_list,4)
        self.view.afficher_tableau(self.collect.Hi_cumul_list,5)
        self.view.afficher_tableau(self.collect.Fi_cumul_list,6)


        self.view.window.mainloop()