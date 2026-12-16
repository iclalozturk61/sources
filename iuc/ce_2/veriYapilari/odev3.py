from collections import deque
import heapq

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

    def bfs(self, baslangic):
        if baslangic not in self.adj:
            print(f"Hata: {baslangic} sistemde yok.")
            return []
        
        ziyaret_edildi = {baslangic}
        kuyruk = deque([baslangic])
        sira = []

        while kuyruk:
            u = kuyruk.popleft()
            sira.append(u)
            for komsu, mesafe in self.adj[u]:
                if komsu not in ziyaret_edildi:
                    ziyaret_edildi.add(komsu)
                    kuyruk.append(komsu)
        return sira

    def dfs(self, baslangic):
        if baslangic not in self.adj:
            print(f"Hata: {baslangic} sistemde yok.")
            return []
        ziyaret_edildi = set()
        sira = []
        self._dfs_yardimci(baslangic, ziyaret_edildi, sira)
        return sira

    def _dfs_yardimci(self, u, ziyaret_edildi, sira):
        ziyaret_edildi.add(u)
        sira.append(u)
        for komsu, mesafe in self.adj[u]:
            if komsu not in ziyaret_edildi:
                self._dfs_yardimci(komsu, ziyaret_edildi, sira)

    def is_reachable(self, baslangic, hedef):
        if baslangic not in self.adj or hedef not in self.adj:
            print("Hata: Noktalardan en az biri sistemde yok.")
            return False

        if hedef in self.bfs(baslangic):
            print(f"{baslangic} ile {hedef} arasında ulaşım mümkündür.")
            return True
        else:
            print("Bu iki nokta arasında ulaşılabilir bir güzergâh bulunmamaktadır.")
            return False   
    
    def shortest_path(self, baslangic, hedef):
        if baslangic not in self.adj or hedef not in self.adj:
            print("Hata: Noktalardan en az biri sistemde yok.")
            return None, None

        dist = {n: float('inf') for n in self.adj}   # herkes ∞
        prev = {n: None for n in self.adj}           # kimse nereden geldiğini bilmiyor
        dist[baslangic] = 0
        pq = [(0, baslangic)]                         # (mesafe, nokta)
        kesinlesen = set()

        while pq:
            d, u = heapq.heappop(pq)       # mesafesi EN KÜÇÜK olanı çıkar
            if u in kesinlesen:            # daha önce kesinleştiyse atla
                continue
            kesinlesen.add(u)
            if u == hedef:                 # hedef kesinleşti, daha fazla aramaya gerek yok
                break

            for komsu, mesafe in self.adj[u]:
                yeni = d + mesafe          # u üzerinden komşuya gidersek toplam mesafe
                if yeni < dist[komsu]:     # daha kısa bir yol bulduk mu?
                    dist[komsu] = yeni
                    prev[komsu] = u
                    heapq.heappush(pq, (yeni, komsu))

        if dist[hedef] == float('inf'):
            print("Bu iki nokta arasında ulaşılabilir bir güzergâh bulunmamaktadır.")
            return None, None

        # rotayı hedeften geriye doğru takip et
        rota = []
        n = hedef
        while n is not None:
            rota.append(n)
            n = prev[n]
        rota.reverse()                     # ters çevir: baştan sona

        print("En kısa rota:")
        print(" -> ".join(rota))
        print(f"Toplam mesafe: {dist[hedef]} m")
        return rota, dist[hedef]         

def baslangic_verilerini_yukle(g):
    noktalar = ["Ana Giriş", "Kütüphane", "Yemekhane", "Bilgisayar Mühendisliği",
                "Sağlık Merkezi", "Spor Salonu"]
    for n in noktalar:
        g.add_vertex(n)

    yollar = [
        ("Ana Giriş", "Kütüphane", 300),
        ("Ana Giriş", "Yemekhane", 250),
        ("Kütüphane", "Bilgisayar Mühendisliği", 120),
        ("Kütüphane", "Sağlık Merkezi", 250),
        ("Yemekhane", "Sağlık Merkezi", 130),
        ("Yemekhane", "Bilgisayar Mühendisliği", 180),
        ("Sağlık Merkezi", "Spor Salonu", 200),
        ("Spor Salonu", "Bilgisayar Mühendisliği", 400),
    ]

    for u,v,m in yollar:
        g.add_edge(u,v,m)

g = Graph()
baslangic_verilerini_yukle(g)

print("BFS:")
for n in g.bfs("Ana Giriş"):
    print(n)

print(g.bfs("Olmayan Yer"))   # hata testi

print("DFS:")
for n in g.dfs("Bilgisayar Mühendisliği"):
    print(n)

print(g.dfs("Olmayan Yer"))

g.is_reachable("Bilgisayar Mühendisliği", "Spor Salonu")   # mümkün

g.add_vertex("Test Noktası")                    # hiç yolu olmayan nokta
g.is_reachable("Ana Giriş", "Test Noktası")     # ulaşım yok

g.is_reachable("Olmayan Yer", "Ana Giriş")      # hata

print("\n--- En kısa yol ---")
g.shortest_path("Sağlık Merkezi", "Bilgisayar Mühendisliği")

print("\n--- Yol kapatıldıktan sonra ---")
g.remove_edge("Sağlık Merkezi", "Yemekhane")
g.shortest_path("Sağlık Merkezi", "Bilgisayar Mühendisliği")

print()
g.shortest_path("Ana Giriş", "Test Noktası")   # ulaşım yok