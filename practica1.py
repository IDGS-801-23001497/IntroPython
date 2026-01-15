'''
Operacion de multiplicacion de a x b utilizando sumas
a=3
b=4
salida 3+3+3+3=12
'''
a =3
b=4
cont =0
res=0
multi= ""
while cont<b:
    res += a
    cont +=1

    multi += str(a) + "+"
print("{} = {}".format(multi,res))