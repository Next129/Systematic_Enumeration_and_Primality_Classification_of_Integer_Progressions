import math as mm
s = input("Start number: ")
e = input("End number: ")
st = input("Step number: ")
c = 0
l = ""

if s.isnumeric() and e.isnumeric() and st.isnumeric():
    s = int(s)
    e = int(e)
    st = int(st)
    
    
    if s > 0 and e > 0 and st > 0 and (e > s) and (s and st >=1):
        total = ((e+1)-s)/st
        total = mm.ceil(total)
        p = total
        
        for x in range(s,e+1,st):
            prime = True
            if x == 1:
                p -= 1
            for i in range(2,x):
                if x % i == 0:
                    p -= 1
                    prime = False
                    break
            if c == 0:
                l += str(x)
                c += 1
            else:
                l += ", "+str(x)
            if prime and x != 1:
                l += "*"
    
        print("Starting from %d and ending at %d with a step of %d, there are a total of %d numbers." % (s,e,st,total))
        print("Among them, %d are prime." %p)
        print("Numbers:",l)

    else:
        print("Input ERROR!!")    
else:
    print("Input ERROR!!")
