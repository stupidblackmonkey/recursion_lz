def Perest(spisok):
    if len(spisok) == 1: 
        return [spisok]
    rezult = []
    for i in range(len(spisok)):
        ostat = [spisok[j] for j in range(len(spisok)) if j != i]
        for anotherspisok in Perest(ostat):
            rezult.append([spisok[i]] + anotherspisok)
    return rezult

def main():
    v = input("введите символы через пробел: ")
    spisok = [(x) for x in v.split()]
    perest = Perest(spisok)
    for p in perest:
        print(p)


if __name__ == "__main__":
    main()