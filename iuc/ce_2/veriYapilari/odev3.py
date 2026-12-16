class Graph:
    def __init__(self):
        self.adj = {}
    
    def add_vertex(self, nokta):
        if nokta in self.adj:
            print(f"{nokta} zaten sistemde mevcut")
            return False
        self.adj[nokta] = [] #sözlük > liste > tuple
        return True

    def has_edge(self, u, v):
        for komsu, mesafe in self.adj[u]:
            if komsu == v:
                return True
        return False

    def add_edge(self, v, u, mesafe):
        if u not in self.adj or v not in self.adj:
            print("Hata: Noktalardan en az biri sistemde yok.")
            return False
        if u == v:
            print("Hata: Bir noktadan kendisine yol eklenemez.")
            return False
        if mesafe <= 0:
            print("Hata: Mesafe pozitif bir sayı olmalıdır.")
            return False
        if self.has_edge(u,v):
            print(f"Hata: {u} - {v} arasında zaten bir yol var.")
            return False
        self.adj[u].append((v, mesafe))
        self.adj[v].append((u, mesafe))
        print("Yol başarıyla eklendi.")
        return True

    def remove_edge(self, u, v):
        if u not in self.adj or v not in self.adj:
            print("Hata: Noktalardan en az biri sistemde yok.")
            return False
        if not self.has_edge(u,v):
            print(f"Hata: {u} - {v} arasında bir yol bulunmuyor.")
            return False
        self.adj[u] = [(k,m) for (k,m) in self.adj[u] if k != v]
        self.adj[v] = [(k,m) for (k,m) in self.adj[v] if k != u]
        print(f"{u} - {v} yolu kullanıma kapatıldı.")
        return True


    def display_graph(self):
        if not self.adj:
            print("Kampüs ağında hiç nokta yok.")
            return
        for nokta, komsular in self.adj.items():
            print(f"{nokta:}")
            if not komsular:
                print(" baglantı yok")
            for komsu, mesafe in komsular:
                print(f"  {komsu} ({mesafe} m)")


g = Graph()
for n in ["Ana Giriş", "Kütüphane", "Yemekhane", "Bilgisayar Mühendisliği", "Sağlık Merkezi", "Spor Salonu"]:
    g.add_vertex(n)

g.add_edge("Ana Giriş", "Kütüphane", 300)
g.add_edge("Ana Giriş", "Yemekhane", 250)
g.add_edge("Kütüphane", "Bilgisayar Mühendisliği", 120)
g.add_edge("Kütüphane", "Sağlık Merkezi", 250)
g.add_edge("Yemekhane", "Sağlık Merkezi", 130)
g.add_edge("Yemekhane", "Bilgisayar Mühendisliği", 180)
g.add_edge("Sağlık Merkezi", "Spor Salonu", 200)
g.add_edge("Spor Salonu", "Bilgisayar Mühendisliği", 400)

g.display_graph()

g.add_vertex("Kütüphane")                    # zaten var
g.add_edge("Kütüphane", "X", 5)              # X yok
g.add_edge("Ana Giriş", "Spor Salonu", -3) 