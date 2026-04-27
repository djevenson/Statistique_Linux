class Collect:
    def __init__(self):
        self.table_titre = ''
        self.table_source = ''
        self.table_donnees = []
        self.table_modalite = []

        self.ni_list = []
        self.hi_list = []
        self.fi_list = []
        self.Ni_cumul_list = []
        self.Hi_cumul_list = []
        self.Fi_cumul_list = []

        
    def collecter(self):
        try:
            self.table_titre = input('LINUX: Entrez le nom du tableau:\nYOU  : ')

            self.table_source = input('LINUX: Entrez la source:\nYOU  : ')
            n_population=input('LINUX: Entrez le nombre dindividue dans la popullation:\nYOU  : ')

            
            true_population=int(''.join([c for c in n_population if c.isdigit()]))

            print('LINUX: Entrez les donnees')

            for i in range(true_population):
                donee = input('>>>  : ')
                donee_v= int(''.join([d for d in donee if d.isdigit()]))
                self.table_donnees.append(donee_v)
                
            self.table_modalite = sorted(set(self.table_donnees))

            n = true_population
            Ni_cumul = 0
            Hi_cumul = 0.0

            for x in self.table_modalite:
                ni = self.table_donnees.count(x)
                hi = ni/n
                fi = hi*100
                Ni_cumul += ni
                Hi_cumul += hi
                Fi_cumul = Hi_cumul*100
                self.ni_list.append(ni)
                self.hi_list.append(round(hi,2)) 
                self.fi_list.append(round(fi,2)) 
                self.Ni_cumul_list.append(Ni_cumul) 
                self.Hi_cumul_list.append(round(Hi_cumul,2)) 
                self.Fi_cumul_list.append(round(Fi_cumul,2)) 
               
        except ValueError:
            print("Entrer Invalide")
             
        