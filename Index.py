t = int(input("Enter the Temperature In your City (right now) :"))

if t <= 0 :
    print("Wear layers of thick Clothes")
elif t > 0 and t < 10 :
    print("Wear 2-3 layers")     
elif t > 10  and t < 20 :
    print("Wear a warm sweater")
elif t > 20 :
    print("Wear t-shirts")