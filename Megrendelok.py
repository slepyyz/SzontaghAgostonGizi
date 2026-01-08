class Megrendelok:

    def __init__(self, datum, szam, email):
        self.datum=str(datum)
        self.szam=int(szam)
        self.email=str(email)

    def __str__(self):
        return f"{self.datum}, {self.szam}, {self.email}"