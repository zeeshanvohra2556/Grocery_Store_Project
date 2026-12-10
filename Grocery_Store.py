print("*"*40)
print("        WELCOME TO GROCERY STORE     ")
print("*"*40)
vages ={"A.lady_fig" : 50,
        "B.spinch" : 30,
        "C.egg_plant" : 80,
        "D.cabagge" : 60}
    
fruits={"A.mango" : 90,
        "B.apple" : 60,
        "C.banana" : 40,
        "D.cherry" : 30}
    
stationary={"A.pencil" : 10,
            "B.eraser" : 5,
            "C.sharp" :7,
            "D.scale" : 20}
store = []
while True:
    print("1 vages")
    print("2 fruits")
    print("3 stationary")
    print("4 exit")
    choice = int(input("enter your choice(1-2-3-4) :"))
    print("="*40)

    if choice == 1:
        print("             VAGES SECTION           ")
        print("="*40)
        print("A lady_fig")
        print("B spinch")
        print("C egg_plant")
        print("D cabagge")
        choice1 = input("Enter vages choice(A-B-C-D) :").upper()
        print("-"*40)
        
        v_list=list(vages.items())  # we have to define it outside of conditions bcz it works in all condition.
       
        if choice1 == 'A':
            qty1 = int(input("enter the qty1 :"))
            #print(f"lady_fig QTY is :{qty1}")
            store.append(v_list[0][0])            # left side index gives index line wise 
            store.append(v_list[0][1]*qty1)       # right side index gives tuple in index (zeeshan,20)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice1 == 'B':
            qty2 = int(input("Enter the QTY :"))
            store.append(v_list[1][0])
            store.append(v_list[1][1]*qty2)
            print(f"{store} added in cart! ")
            print("-"*40)

        elif choice1 == "C":
            qty3 = int(input("Enter the qty3 :"))
            store.append(v_list[2][0])
            store.append(v_list[2][1]*qty3)
            print(f"{store} added in cart! ")
            print("-"*40)

        elif choice1 == "D":
            qty4 = int(input("Enter the QTY4 :"))
            store.append(v_list[3][0])
            store.append(v_list[3][1]*qty4)
            print(f"{store} added in cart!")
            print("-"*40)

        else:
            print("Invalid choice!")
        

    elif choice == 2:
        print("             FRUITS SECTION        ")
        print("="*40)
        print("A mango")
        print("B apple")
        print("C banana")
        print("D cherry")
        choice2 = input("enter your fruits choice(A-B-C-D) :").upper()
        print("-"*40)
        
        f_list = list(fruits.items())      # we have to define it outside of conditions bcz it works in all condition.
        if choice2 == "A":
            qty1 = int(input("Enter the qty1 :"))
            store.append(f_list[0][0])
            store.append(f_list[0][1]*qty1)
            print(f"{store} added in cart!")
            print("-"*40)
            
        elif choice2 == "B":
            qty2 = int(input("Enter the qty2 :"))
            store.append(f_list[1][0])
            store.append(f_list[1][1]*qty2)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice2 == "C":
            qty3 = int(input("Enter the qty3 :"))
            store.append(f_list[2][0])
            store.append(f_list[2][1]*qty3)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice2 == "D":
            qty4 = int(input("Enter the qty4 :"))
            store.append(f_list[3][0])
            store.append(f_list[3][1]*qty4)
            print(f"{store} added in cart!")
            print("-"*40)

        else:
            print("Invalid Choice!")

    elif choice == 3:
        print("           STATIONARY SECTION        ")
        print("="*40)
        print("A pencil")
        print("B eraser")
        print("C sharp")
        print("D scale")
        choice3 = input("Enter the items(A-B-C-D) :").upper()
        print("-"*40)
        
        s_list = list(stationary.items()) # we have to define it outside of conditions bcz it works in all condition.
        if choice3 == "A":
            qty1 = int(input("Enter the qty1 :"))
            store.append(s_list[0][0])      # left side index gives list index right side gives tupple index
            store.append(s_list[0][1]*qty1)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice3 == "B":
            qty2 = int(input("Enter the qty2 :"))
            store.append(s_list[1][0])
            store.append(s_list[1][1]*qty2)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice3 == "C":
            qty3 = int(input("Enter the qty3 :"))
            store.append(s_list[2][0])
            store.append(s_list[2][1]*qty3)
            print(f"{store} added in cart!")
            print("-"*40)

        elif choice3 == "D":
            qty4 = int(input("Enter the qty4 :"))
            store.append(s_list[3][0])
            store.append(s_list[3][1]*qty4)
            print(f"{store} added in cart!")
            print("-"*40)

        else:
            print("Invalid Choice!")

    elif choice == 4:
        print("                EXIT       ")
        print("="*40)
        break

print(f"product list is :{store}")
print("-"*40)

total =sum(store[1::2])            # [lady_fig : 150,banana : 40] lady fig has 0 index and 150 is 1 index we do start with 1 and increase step 2 so direct jump at value 
print(f"gross amount is    :${total}")        # we only get value in this 

gst = float(input("Enter the tax(%)   :"))
gst_cal = round(gst/100,2)
gst_amt  = round(total*gst_cal,2)
print(f"your gst amount is :${gst_amt}")

cal = total+gst_amt
print(f"your net amount is :${cal}")

print("*"*40)
print("              THANK YOU          ")
print("*"*40)
