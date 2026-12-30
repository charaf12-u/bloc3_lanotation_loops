try :
    print(" **************** Bonjour dans le jeux *******************")
    n = int (input(" entrer le number hiden  : "))
    a = 0

    while n != 37 :
        if n > 37 :
            print (" Ton nombre :" , n , "Trop grand")
            n = int (input(" entrer autre number  : "))
            a += 1
        else : 
            print (" Ton nombre :" , n , "Trop petit ")
            n = int (input("entrer autre number  : "))
            a += 1

    print( "*****************************************************")
    print ( f"Bravo, trouvé en {a} essais")
            




except Exception as e :
    print ("Error : " , e)