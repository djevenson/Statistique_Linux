import customtkinter as ctk
class View:
    def __init__(self):
        self.window = ctk.CTk()
        #self.window.geometry('600x500')
        #self.window.resizable(False,False)
        self.window.title('STATISTIQUE')
        self.list_tete_statistique = ['X','ni','hi','fi%','Ni↑','Hi↑','Fi%↑']


        #---------FRAME PRINCIPALE-------#
        self.frame_1 = ctk.CTkFrame(self.window,height=400,width=500,fg_color= "#a79292")
        self.frame_1.pack(fill = 'x')


        #---------TITRE DU TABLEAU-------#
        self.frame_1_1 = ctk.CTkFrame(self.frame_1,height=50,width=580,fg_color='gray')
        self.frame_1_1.pack(fill='x')
        self.label_tete = ctk.CTkLabel(self.frame_1_1,text='',font=('Arial black',14))
        self.label_tete.pack(fill = 'x')


        #----------TABLEAU-------------#
        self.frame_1_2 = ctk.CTkFrame(self.frame_1,width=580,height=420,fg_color='black')
        self.frame_1_2.pack(fill = 'x')

        for i in range(7):
            label_1 = ctk.CTkLabel(self.frame_1_2,text=self.list_tete_statistique[i],font=('Arial black',12),width=80,height=30,fg_color='gray')
            label_1.grid(row=0,column=i,padx=2,pady=2)


        #-----------PIED DU TABLEAU------#
        self.frame_1_3 = ctk.CTkFrame(self.frame_1,height=50,width=580,fg_color='gray')
        self.frame_1_3.pack(fill='x')
        self.label_pied = ctk.CTkLabel(self.frame_1_3,text='',font=('Arial black',12))
        self.label_pied.pack(fill = 'x')


    def afficher_tableau(self,tableaux,c):
        for i in range(len(tableaux)):
            label = ctk.CTkLabel(self.frame_1_2,text=tableaux[i],font=('Arial black',12),width=80,height=30,fg_color='gray')
            label.grid(row=(1+i),column=c,padx=2,pady=2)

        



        



