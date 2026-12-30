
try:
    print("******************** Bonjour *************************")
    a = int(input("Enter le nombre de etoiles : "))

    s = ""

    for i in range(1, a + 1):
        s += " " * (a - i) + "*" * (2 * i - 1) + "\n"

    print(s)

except Exception as e:
    print("Error :", e)
