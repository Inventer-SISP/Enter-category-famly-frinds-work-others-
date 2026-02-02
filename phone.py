import sys

def initial_phonebook():
    rows, cols = int(input("Please enter initial number to contects: ")),5
    phone_book = []
    print("Phome_book")
    for i in range(rows):
        print("\nEnter contect %d datails in the followinng order (only):"%(i+1))
        print("NOTE:* indicates manditory fields")
        print
        ("...................................................")
        temp=[]
        for j in range(cols):
            if J == 0:
                temp.append(str(input("Enter name*: ")))
                if temp[j] == '' or temp[j] == '' :
                    sys,exit(
                        "name is menditory field.process exiting due to blank field ..."
                    )
                    if j ==1:
                        temp.append(int(input("Enter number*= ")))
                    if j ==2:
                        temp.append(str(input("Enter emil address= ")))

                        if temp[j] == '' or temp[j] =='':
                            temp[j] =  None
                            if j == 3:
                                temp.append(str(input("Enter date of birth(DD/mm/yy):")))
                                if trmp[j] == ' ' or temp[j] == ' ' :
                                    temp [j] = None
                                    if j== 4 :
                                        tenp.append(
                                            str(input("Enter category(famly/frinds/work/others):")
                                        ))
                                        if temp[j] == " " or temp[j] == '':
                                            temp[j] = None
                                            phone_book.append(temp)
                                            print("phone_book")
                                            return phone_book
                                        def menu():
                                            print ("*****************************************")  
                                            print("\t\t\tSMARTPHONE DIRECTORY",flush=False)
                                            print("**************************************************")
                                            print("\tYou can now perform the following oprations on this phonebook\n")
                                            print("1.Add a new contect")
                                            print("2. Remove the existing contect")
                                            print("3.Delete all contects")
                                            print("4.Search for a contect")
                                            print("5.Display all contects")
                                            print("Exit phonebook")
                                            choice=int(input("Please entre your choice: "))
                                            return choice
                                        def add_contect(pb):
                                            dip=[]
                                            for i in range(len(pb[0])):
                                                if i == 0:
                                                    dip.append(str(input("Enter name: ")))
                                                if i == 1:
                                                    dip.append(str(input("Enter number: ")))
                                                if i == 2:
                                                    dip.append(str(input("Enter e-mail: ")))
                                                if i == 3:
                                                    dip.append(str(input("Enter date of birth(dd/mm/yyyy): ")))
                                                if i == 4:
                                                    dip.append(str(input("Enter category(famly/frinds/work/others: ")))
                                                    pb.append(dip)
                                                    return pb
                                                def remove_existing (pb):
                                                    query = str(input("Please enter the name of the contect you wish to remove: "))
                                                    temp=0
                                                    for 1 in range(len(pb)):
                                                        if query == pb[i][0]:
                                                            temp += 1
                                                print(pb.pop(i))
                                                print("This query has no been removed")
                                                return pb
                                            if temp == 0:
                                                print("Sorry,you have entered an invilide query.\nPlease recheck and try again leter. ")
                                                return pb
                                            def delete_all(pb):
                                                return pb.clear()
                                            def search_existing(pb):
                                                choice = int(str)




                                                

                    
 
                     
                        




 

