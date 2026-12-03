import matplotlib.pyplot as plt

# ************* canalda izotermik oqim **********
N=351
u1 = [0.0] * N
u2 = [0.0] * N
us = [0.0] * N
v1 = [0.0] * N
v2 = [0.0] * N
vs = [0.0] * N
alfa = [0.0] * N
beta = [0.0] * N

# Grafik uchun qiymatlarni saqlash ro'yxatlari
u_x10 = []
u_x20 = []
u_x30 = []
u_last = []

nx = 0
bm = 0.0
imp = 0.0
ita = 0

f = open('tezlik.txt', 'w')

# *********** boshlangich malumot
ny = 51
dx = 0.01
ny1 = ny - 1
dy = 1.0 / ny1
dyx = dy / dx
x = 0.0
i = 0
Re = 300.0

for j in range(1, ny1 + 1):
    v1[j] = 0.0
    u2[j] = 1.0
    u1[j] = 1.0
    v2[j] = 0.0

u1[ny] = 0.0
u2[ny] = 0.0
v1[ny] = 0.0
v2[ny] = 0.0

alfa[1] = 1.0
beta[1] = 0.0
v2[1] = 0.0

print(f"dx= {dx:5.2f} dy= {dy:5.2f} bz= {bm:7.5f}")
input()

# Canalda kiritilaetgan yangilik **********
ny1 = ny - 1
for j in range(1, ny + 1):
    print(f"{u2[j]:3.1f} ", end="")
print()

for j in range(1, ny + 1):
    print(f"{v2[j]:3.1f} ", end="")
input()
print()

# ******** P R O G O N K A *********
for i in range(1, 4001):
    for j in range(2, ny1 + 1):
        l = j - 1
        aa = -dx / (Re * dy * dy) - v1[j] * dx / (2 * dy)
        bb = u1[j] + 2 * dx / (Re * dy * dy)
        cc = v1[j] * dx / (2 * dy) - dx / (Re * dy * dy)
        ee = u1[j] * u1[j]
        bam = aa * alfa[l] + bb
        # print(j, ' ', bam)
        alfa[j] = -cc / bam
        beta[j] = (ee - aa * beta[l]) / bam

    for j in range(ny1, 0, -1):
        # j = ny - k; m = j + 1
        u2[j] = alfa[j] * u2[j + 1] + beta[j]

    # *********** P R O G O N K A   T U G A D I *********

    for j in range(1, ny1 + 1):
        m = j + 1
        v2[j + 1] = v2[j] + dyx * (u1[j] - u2[j])

    nx = nx + 1
    x = x + dx
    # print(f"x= {x:5.2f}")

    # x = 10, 20, 30 va oxirgi (x = 40) qiymatlarini saqlab olish
    if i == 1000:
        u_x10 = u2[1:ny + 1].copy()
    if i == 2000:
        u_x20 = u2[1:ny + 1].copy()
    if i == 3000:
        u_x30 = u2[1:ny + 1].copy()
    if i == 4000:
        u_last = u2[1:ny + 1].copy()

    if i % 100 == 0:
        f.write("\n")
        f.write(f"x= {x:5.2f}\n")
        for j in range(1, ny + 1):
            print(f"{u2[j]:4.3f} ", end="")
            f.write(f"{u2[j]:4.3f} ")

    for j in range(1, ny + 1):
        u1[j] = u2[j]
        v1[j] = v2[j]

    # x = x + dx
    if i % 100 == 0:
        imp = 0
        print(f"x= {x:4.2f} u= {u2[1]:7.5f} v= {v2[1]:7.5f} ny= {ny:3d} bm= {bm:6.4f}")

    ita = 0

f.close()

y_vals = [(j - 1) * dy for j in range(1, ny + 1)]

plt.plot(y_vals, u_x10, color='blue', linestyle='-', label='x = 10')
plt.plot(y_vals, u_x20, color='green', linestyle='-.', label='x = 20')
plt.plot(y_vals, u_x30, color='red', linestyle='--', label='x = 30')
plt.plot(y_vals, u_last, color='purple', linestyle=':', linewidth=2, label=f'x = 40')

plt.title("Kanalda izotermik oqim tezligi (u)", fontsize=14)
plt.xlabel("y", fontsize=12)
plt.ylabel("u", fontsize=12)
plt.grid(True)
plt.legend()
plt.show()