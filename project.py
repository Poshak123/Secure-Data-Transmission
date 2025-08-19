def ceaser_cipher():
    k=int(input("enter the key"))
    choose=input("enter your's choice to encrypt or decrypt message")
    ms=input("enter message")
    m=ms.lower()
    a=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    indx=[]
    ct=[]
    if choose=='encrypt':
         for i in range(0,len(m)):
            indx.append((a.index(m[i])+k)%26)
            ct.append(a[indx[i]])
            print(indx,end="")
            print()
         for  j in range(0,len(ct)):
            print(ct[j],end="")
    elif choose=='decrypt':
        for i in range(0,len(m)):
            indx.append((a.index(m[i])-k)%26)
            ct.append(a[indx[i]])
        for j in range(0,len(ct)):
            print(ct[j],end="")
    else:
        print("invalid message")
    q=input("\nenter run or stop")
    while(q!='stop'):
        if(q=='run'):
            ceaser_cipher()
        elif(q=='stop'):
            q='stop'
            break
ceaser_cipher()
