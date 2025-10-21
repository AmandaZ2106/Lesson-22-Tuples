weather=(0,0,0,0,0,1,1)
sun=0
rain=0
for num in range(0,7):
    if (weather[num]==0):
        rain+=1
    else:
        sun+=1
if sun>rain:
    print("Good weather!☀️")
else:
    print("Bad weather!⛈️")