txt = "hello" 
reversedtxt = txt[::-1]
#[::-1]  ba -1 in kar as akhar b aval mirim :: khali chon kol ro mikhaim
print(reversedtxt)


# ................................................


from collections import Counter
#as majool collections barai shomaresh estefade mikonim
number =[4,3,3,3,2,2,1]
tedad = Counter(number)
bishtrin = tedad.most_common(1)[0][0]
print(bishtrin)#bishtarin tekrar

# ................................................

x = 7
isprime = True
if  x <= 2 : 
     isprime = False
else:
    for i in range (2,x) :
        if x % i == 0 :
           isprime = False
        break
print(isprime)

# ................................................

total=0
matris = [
     [1,2,3]
    ,[4,5,6]
    ,[7,8,9]
]
for i in range (len(matris)) :
    total += matris[i][i]
print(total)# jam kol

# ................................................

jomle = "machine learning is fun"
word= jomle.split()
#methodi brai joda  kardan kalamat ba estefade az fasele
sort=sorted(word)
#method sort kardan ba (word)
moratab = ' '.join(sort)
#chidan word sort shode
print(moratab)