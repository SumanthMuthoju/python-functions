sp = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

def register(func):
    def inner(us: str, psd: str, age: int):

        users = ["ram", "raju", "roshan", "krishna"]

        if us in users:
            print("Username already exists. Try a new one.")
            return

        if age <= 18:
            print("Age must be greater than 18")
            return

        if len(psd) < 8:
            print("Password must contain at least 8 characters.")
            return

        up = list(filter(lambda x: x.isupper(), psd))
        lo = list(filter(lambda x: x.islower(), psd))
        sc = list(filter(lambda x: x in sp, psd))
        dg = list(filter(lambda x: x.isdigit(), psd))

        print(up)
        print(lo)
        print(sc)
        print(dg)

        if up and lo and sc and dg:
            print("Strong Password")
            func(us, psd, age)
        else:
            print("Weak Password")

    return inner


@register
def registration(us, psd, age):
    print("Registration Successful")

register
registration("loki", "54A#$58b24", 19)
registration("Sumanth","vnjakrb38204%",25)
registration(us="Ramu",psd="sjdkabver ugho#$%^",age=30)
