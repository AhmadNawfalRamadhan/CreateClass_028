class persegipanjang :

    def __init__(self, p, l) :
        self.p = p
        self.l = l

    def luaspersegipanjang(self) :
        return self.p * self.l
    
    def kelilingpersegipanjang(self) :
        return 2 * (self.p + self.l)
    
    def __str__(self):
        return f"Persegi panjang dibuat dengan panjang = {self.p} dan lebar = {self.l}"
    
try :

    panjang = int(input("isikan panjang : "))
    lebar = int(input("isikan lebar : "))

    pp = persegipanjang(panjang, lebar)

    luas = pp.luaspersegipanjang()
    print(f"Luas Persegi Panjang = {luas}")

    keliling = pp.kelilingpersegipanjang()
    print(f"keliling Persegi Panjang = {keliling}")

except ValueError :
    print("input harus berupa angka")
finally :
    print("bye")