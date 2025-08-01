from tkinter import *
from tkinter import ttk

def retour6(lbl, lC):
    lbl.destroy()
    lC.destroy()
    ouvrir_page()

def retour5(lbl, cds):
    lbl.destroy()
    cds.destroy()
    ouvrir_page()

def retour():
    ouvrir_page()

def fin(lbl):
    lbl.destroy()
    ouvrir_page()

def suppr_livre_suite(l, choix, List_choix, List, lbl3):
    l.destroy()
    for i in range(len(List_choix)):
        if choix == List_choix[i]:
            L1 = List[i]
            f = open('donnees.txt', 'r', encoding = 'utf-8')
            lines = f.readlines()
            f.close()
            L = []
            x = (len(lines)-1)//3
            y = 1
            for j in range(x):
                T = []
                for k in range(3):
                    T.append(lines[k + y])
                L.append(T)
                y += 3
            for j in range(len(L)):
                if L1[0] == L[j][0] and L1[1] == L[j][1]:
                    Ltitre = str(L[j][0])
                    f = open('donnees.txt', 'r', encoding = 'utf-8')
                    lines = f.readlines()
                    f.close()
                    for k in range(len(lines)):
                        if Ltitre == lines[k]:
                            lines[k] = ''
                            lines[k+1] = ''
                            lines[k+2] = ''
                            if k+2 == len(lines)-1:
                                lines[k-1] = lines[k - 1].rstrip('\n')
    f = open('donnees.txt', 'w', encoding = 'utf-8')
    f.writelines(lines)
    f.close()
    fin(lbl3)

def retour2(lbl):
    lbl.destroy()
    ouvrir_page()

def err(lbl3):
    lbl3.destroy()
    lbl2 = Label(fen, text=('La recherche est introuvalble\n' + \
    'Soit le(s) terme(s) rechercher sont incorrect\n' +\
    'Soit le(s) terme(s) rechercher ne sont pas enregistrer dans la blibliotheque'),
        font=('Comic sans MS', 15), fg='red', bg= '#A3A3A3')
    lbl2.pack()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
     font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour2(lbl2))
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)

def suppr_livre(lbl, cds, rchc, br):
    lbl.destroy()
    cds.destroy()
    br.destroy()
    lbl3 = Label(fen, text= 'Selectionez le livre que vous souhaîtez supprimer :', bg ='#A3A3A3',
                    font=('Comic sans MS', 15))
    lbl3.pack()
    f = open('donnees.txt', 'r', encoding= 'utf-8')
    lines = f.readlines()
    f.close()
    L = []
    x = (len(lines)-1)//3
    y = 1
    for i in range(x):
        T = []
        for j in range(3):
            T.append(lines[j + y])
        L.append(T)
        y += 3
    List = []
    x = 0
    for i in range(len(L)):
        for j in range(len(L[i])):

            if str(rchc) == str(L[i][j].rstrip('\n')):
                x += 1
    if x != 0:
        for i in range(len(L)):
            for j in range(len(L[i])):
                if str(rchc) == str(L[i][j].rstrip('\n')):
                    List.append(L[i])
        List_choix = []
        for i in range(len(List)):
            List_choix.append(str(List[i][1].rstrip('\n')) + " : " + str(List[i][0].rstrip('\n')))
        listCombo = ttk.Combobox(fen, values= List_choix, font=('Comic sans MS', 15))
        listCombo.bind('<Return>', lambda e : suppr_livre_suite(listCombo, listCombo.get(), List_choix, List, lbl3))
        listCombo.current(0)
        listCombo.pack()
        bouton_retour = Button(fen, text= 'Retour', width= 15,
            font= ('Comic sans MS', 10))
        bouton_retour.bind('<1>', lambda e: retour6(lbl3, listCombo))
        bouton_retour.place(x= 3*X//4, y= 2*Y//3)
    else:
        err(lbl3)



def step1(baj, bmdp, bsuppr, br):
    baj.destroy()
    bmdp.destroy()
    bsuppr.destroy()
    br.destroy()
    lbl = Label(fen, text= "Recherche :\n" + "Entrer l'auteur ou le nom du livre que vous voulez supprimer.",
        font= ('Comic sans MS', 13), bg= '#A3A3A3')
    lbl.pack()
    cds = Entry(fen, bd= 5, font= 15)
    cds.bind('<Return>', lambda e : suppr_livre(lbl, cds, cds.get(), bouton_retour))
    cds.pack()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
     font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour5(lbl, cds))
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)


def retour4(lbl1, lbl2, lbl3):
    lbl1.destroy()
    lbl2.destroy()
    lbl3.destroy()
    ouvrir_page()

def retour3(choix):
    choix.destroy()
    ouvrir_page()

def afficher(l, choix, List_choix, List, bouton, lbl, cds, lblL, frame):
    l.destroy()
    bouton.destroy()
    lbl.destroy()
    cds.destroy()
    lblL.destroy()
    frame.destroy()
    for i in range(len(List_choix)):
        if choix == List_choix[i]:
            L1 = List[i]
            f = open('donnees.txt', 'r', encoding = 'utf-8')
            lines = f.readlines()
            f.close()
            L = []
            x = (len(lines)-1)//3
            y = 1
            for j in range(x):
                T = []
                for k in range(3):
                    T.append(lines[k + y])
                L.append(T)
                y += 3
            for j in range(len(L)):
                if L1[0] == L[j][0] and L1[1] == L[j][1]:
                    lbla = Label(fen, text= "L'auteur est: " + "'" + str(L[j][1].rstrip('\n')) + "'",
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lbla.pack()
                    lblt = Label(fen, text= 'Le titre est: ' + "'" + str(L[j][0].rstrip('\n')) + "'",
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lblt.pack()
                    lblc = Label(fen, text= str(L[j][2].rstrip('\n')),
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lblc.pack()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
     font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour4(lbla, lblc, lblt))
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)

def aff(l, choix, List_choix, List):
    l.destroy()
    for i in range(len(List_choix)):
        if choix == List_choix[i]:
            L1 = List[i]
            f = open('donnees.txt', 'r', encoding = 'utf-8')
            lines = f.readlines()
            f.close()
            L = []
            x = (len(lines)-1)//3
            y = 1
            for j in range(x):
                T = []
                for k in range(3):
                    T.append(lines[k + y])
                L.append(T)
                y += 3
            for j in range(len(L)):
                if L1[0] == L[j][0] and L1[1] == L[j][1]:
                    lbla = Label(fen, text= "L'auteur est: " + "'" + str(L[j][1].rstrip('\n')) + "'",
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lbla.pack()
                    lblt = Label(fen, text= 'Le titre est: ' + "'" + str(L[j][0].rstrip('\n')) + "'",
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lblt.pack()
                    lblc = Label(fen, text= str(L[j][2].rstrip('\n')),
                    font=('Comic sans MS', 15), bg= '#A3A3A3')
                    lblc.pack()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
     font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour4(lbla, lblc, lblt))
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)


def recherche(cds, lbl, rchc, bouton, lblL, lC, frame):
    cds.destroy()
    lbl.destroy()
    bouton.destroy()
    lblL.destroy()
    lC.destroy()
    frame.destroy()
    f = open('donnees.txt', 'r', encoding= 'utf-8')
    lines = f.readlines()
    f.close()
    L = []
    x = (len(lines)-1)//3
    y = 1
    for i in range(x):
        T = []
        for j in range(3):
            T.append(lines[j + y])
        L.append(T)
        y += 3
    List = []
    x = 0
    for i in range(len(L)):
        for j in range(len(L[i])):

            if str(rchc) == str(L[i][j].rstrip('\n')):
                x += 1
    if x != 0:
        for i in range(len(L)):
            for j in range(len(L[i])):
                if str(rchc) == str(L[i][j].rstrip('\n')):
                    List.append(L[i])
        List_choix = []
        for i in range(len(List)):
            List_choix.append(str(List[i][1].rstrip('\n')) + " : " + str(List[i][0].rstrip('\n')))
        listCombo = ttk.Combobox(fen, values= List_choix, font=('Comic sans MS', 15))
        listCombo.bind('<Return>', lambda e : aff(listCombo, listCombo.get(), List_choix, List))
        listCombo.current(0)
        listCombo.pack()
        bouton_retour = Button(fen, text= 'Retour', width= 15,
            font= ('Comic sans MS', 10))
        bouton_retour.bind('<1>', lambda e: retour3(listCombo))
        bouton_retour.place(x= 3*X//4, y= 2*Y//3)
    else:
        lbl2 = Label(fen, text=('La recherche est introuvalble\n' + \
        'Soit le(s) terme(s) rechercher sont incorrect\n' +\
        'Soit le(s) terme(s) rechercher ne sont pas enregistrer dans la blibliotheque'),
            font=('Comic sans MS', 15), fg='red', bg= '#A3A3A3')
        lbl2.pack()
        bouton_retour = Button(fen, text= 'Retour', width= 15,
            font= ('Comic sans MS', 10))
        bouton_retour.bind('<1>', lambda e: retour2(lbl2))
        bouton_retour.place(x= 3*X//4, y= 2*Y//3)

def modif(mdp, lines):
    lines[0] = str(mdp) + "\n"
    f = open('donnees.txt', 'w', encoding = 'utf-8')
    f.writelines(lines)
    f.close()
    ouvrir_page()

def erreur():
    lbl= Label(fen, text= 'Les deux Mots de passe ne sont pas identiques\n'
                + 'Veulliez réessayer', font= ("Comic sans MS", 15))
    lbl.pack()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
    font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour2(lbl))
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)

def confirm2(mdp1, mdp2, cds, lbl, lines, bv):
    lbl.destroy()
    cds.destroy()
    bv.destroy()
    if str(mdp1) == str(mdp2):
        modif(mdp2, lines)
    else:
        erreur()

def confirm1(mdp1, a, b, lines, bv):
    a.destroy()
    b.destroy()
    bv.destroy()
    l_b_l = Label(fen, text= 'Confirmer le nouveau Mot de passe',
    font= ("Comic sans MS", 15))
    l_b_l.pack()
    c_d_s = Entry(fen, bd= 5, font= 15)
    c_d_s.bind('<Return>', lambda e: confirm2(mdp1, c_d_s.get(), c_d_s, l_b_l, lines, bouton_valider))
    c_d_s.pack()
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: confirm2(mdp1, c_d_s.get(), c_d_s, l_b_l, lines,
                                                    bouton_valider))

def chang_mdp(bouton, baj, br, bsupp):
    bouton.destroy()
    baj.destroy()
    br.destroy()
    bsupp.destroy()
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    lines = f.readlines()
    f.close
    lbl = Label(fen, text= "Nouveau mot de passe", font=("Comic sans MS", 15))
    lbl.pack()
    cds = Entry(fen, bd= 5, font= 15)
    cds.bind('<Return>', lambda e: confirm1(cds.get(), lbl, cds, lines, bouton_valider))
    cds.pack()
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: confirm1(cds.get(), lbl, cds, lines, bouton_valider))

def ajout_commentaire(ajo, cds, lbl, bv):
    cds.destroy()
    lbl.destroy()
    bv.destroy()
    f = open('donnees.txt', 'a', encoding = 'utf-8')
    f.writelines("\n" + str(ajo))
    f.close()
    ouvrir_page()

def ajouter3():
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    ligne = f.readlines()
    f.close()
    lbl3 = Label(fen, text = "Inscrire le commentaire à joindre",
     font= ("Comic sans MS", 13), bg= '#A3A3A3')
    lbl3.pack()
    cds3 = Entry(fen, bd = 5, font = 15)
    cds3.bind('<Return>', lambda e: ajout_commentaire(cds3.get(), cds3, lbl3, bouton_valider))
    cds3.pack()
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: ajout_commentaire(cds3.get(), cds3, lbl3, bouton_valider))

def ajout_auteur(ajo, cds, lbl, bv):
    cds.destroy()
    lbl.destroy()
    bv.destroy()
    f = open('donnees.txt', 'a', encoding = 'utf-8')
    f.writelines("\n" + str(ajo))
    f.close()
    ajouter3()

def ajouter2():
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    ligne = f.readlines()
    f.close()
    lbl2 = Label(fen, text = "Inscrire le nom de l'auteur",
     font= ("Comic sans MS", 13), bg= '#A3A3A3')
    lbl2.pack()
    cds2 = Entry(fen, bd = 5, font = 15)
    cds2.bind('<Return>', lambda e: ajout_auteur(cds2.get(), cds2, lbl2, bouton_valider))
    cds2.pack()
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: ajout_auteur(cds2.get(), cds2, lbl2, bouton_valider))

def ajout_titre(ajo, cds, lbl, bv):
    cds.destroy()
    lbl.destroy()
    bv.destroy()
    f = open('donnees.txt', 'a', encoding = 'utf-8')
    f.writelines("\n" + str(ajo))
    f.close()
    ajouter2()

def ajouter1(bouton, bmdp, br, bsupp):
    bouton.destroy()
    bmdp.destroy()
    br.destroy()
    bsupp.destroy()
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    lines = f.readlines()
    f.close()
    lbl = Label(fen, text = "Inscrire le nom de l'oeuvre à ajouter",
     font= ("Comic sans MS", 13), bg= '#A3A3A3')
    lbl.pack()
    cds = Entry(fen, bd = 5, font = 15)
    cds.bind('<Return>', lambda e: ajout_titre(cds.get(), cds, lbl, bouton_valider))
    cds.pack()
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: ajout_titre(cds.get(), cds, lbl, bouton_valider))

def option(bouton, lbl, cds, lc, lblL, frame):
    bouton.destroy()
    lbl.destroy()
    cds.destroy()
    lc.destroy()
    lblL.destroy()
    frame.destroy()
    bouton_retour = Button(fen, text= 'Retour', width= 15,
     font= ('Comic sans MS', 10))
    bouton_retour.bind('<1>', lambda e: retour())
    bouton_retour.place(x= 3*X//4, y= 2*Y//3)
    bouton_ajouter = Button(fen, text= 'Ajouter un livre', width= 15,
     font=("Comic sans MS", 10))
    bouton_ajouter.bind('<1>', lambda e: ajouter1(bouton_ajouter, bouton_mdp, bouton_retour, bouton_suppr))
    bouton_ajouter.place(x= 2*X//6, y= Y//5)
    bouton_mdp = Button(fen, text= 'Changer le mot de passe',
     font=("Comic sans MS", 10))
    bouton_mdp.bind('<1>', lambda e: chang_mdp(bouton_mdp, bouton_ajouter, bouton_retour, bouton_suppr))
    bouton_mdp.place(x= 2*X//6, y= 2*Y//7)
    bouton_suppr = Button(fen, text= 'Supprimer un livre', width= 15,
     font=("Comic sans MS", 10))
    bouton_suppr.bind('<1>', lambda e : step1(bouton_ajouter, bouton_mdp, bouton_suppr, bouton_retour))
    bouton_suppr.place(x= 2*X//6, y= 3*Y//8)


def suite():
    bouton_quitter = Button(fen, text= 'Quitter', width= 15,
     font=("Comic sans MS", 10), command= fen.destroy)
    bouton_quitter.place(x= 3*X//4, y= 3*Y//4)
    lbl = Label(fen, text= "Recherche :\n" + "Entrer le nom du livre ou l'auteur.\n (Appuyer sur <Entrer> pour valider)",
        font= ('Comic sans MS', 13), bg= '#A3A3A3')
    lbl.pack()
    cds = Entry(fen, bd= 5, font= 15)
    cds.bind('<Return>', lambda e : recherche(cds, lbl, cds.get(), bouton_option, lblL, listCombo, frame))
    cds.pack()
    bouton_option = Button(fen, text= 'Option', width= 15,
     font=('Comic sans MS', 10))
    bouton_option.bind('<1>', lambda e: option(bouton_option, lbl, cds, listCombo, lblL, frame))
    bouton_option.place(x= 3*X//4, y= 4*Y//6)
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    lines = f.readlines()
    f.close()
    L = []
    x = (len(lines)-1)//3
    y = 1
    for i in range(x):
        T = []
        for j in range(3):
            T.append(lines[j + y])
        L.append(T)
        y += 3
    List_choix= []
    for i in range(len(L)):
        List_choix.append(str(L[i][1].rstrip('\n')) + " : " + str(L[i][0].rstrip('\n')))
    frame = Frame(fen, bg= '#A3A3A3')
    frame.pack(side = LEFT)
    lblL = Label(frame, text= 'Liste des livres:\n (Appuyer sur <Entrer> pour valider)', bg='#A3A3A3', font= ('Comic sans MS', 13))
    lblL.pack()
    listCombo = ttk.Combobox(frame, values= List_choix, font=('Comic sans MS', 15))
    listCombo.bind('<Return>', lambda e : afficher(listCombo, listCombo.get(), List_choix, L,
                                                    bouton_option, lbl, cds, lblL, frame))
    listCombo.current(0)
    listCombo.pack()

def ouvrir_page():
    for x in fen.place_slaves():
        x.destroy()
    suite()

def verifier(mdp):
    f = open('donnees.txt', 'r', encoding = 'utf-8')
    lignes = f.readlines()
    f.close()
    mdp = mdp.get()
    if lignes[0].rstrip('\n') != mdp:
        debut('Mot de passe invalide')
    else:
        ouvrir_page()

def debut(texte= ''):
    Label(fen, text= texte, fg= 'red', bg= '#A3A3A3',
        font=("Comic sans MS", 10)).place(x= X//3, y= Y//3)
    mdp = StringVar()
    Label(fen, text= 'Mot de passe : ',
     font=("Comic sans MS", "15"), bg= '#A3A3A3').place(x= 2*X//8, y= Y//2)
    cds = Entry(fen, textvariable= mdp, width= 10, font=15)
    cds.place(x= 4*X//8, y= Y//2)
    bouton_valider = Button(fen, text= 'Valider', width= 15, font=("Comic sans MS", 10))
    bouton_valider.place(x= 3*X//4, y= 2*Y//3)
    bouton_valider.bind('<1>',  lambda e: verifier(mdp))
    cds.bind("<Return>", lambda e: verifier(mdp))
    bouton_quitter = Button(fen, text= 'Quitter', width= 15,
     font=("Comic sans MS", 10), command= fen.destroy)
    bouton_quitter.place(x= 3*X//4, y= 3*Y//4)

if __name__ == '__main__':
    fen = Tk()
    fen.title('Ma bibliothèque')
    X, Y = fen.winfo_screenwidth(), fen.winfo_screenheight()
    X, Y = 720, 500
    fen.geometry(str(X)+'x'+str(Y)+'+0+0')
    fen.resizable(height= 0, width= 0)
    fen.iconbitmap('Blibli.ico')
    fen.config(background= '#A3A3A3')
    Label(fen, text= 'Ma bibliothèque',
     font= ("Comic sans MS", "25"), bg= '#A3A3A3').pack(anchor= 'center', pady= Y//25)
    debut()
    fen.mainloop()


