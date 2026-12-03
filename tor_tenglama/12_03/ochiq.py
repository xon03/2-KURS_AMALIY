import matplotlib.pyplot as plt

Nx = 20
Ny = 21

L = 0.0
H = 0.0
Re = 0.0
hx = 0.0
hy = 0.0
x = 0.0  # x o'qi bo'yicha qancha yurgan

u1 = [0.0] * 121
v1 = [0.0] * 121
u2 = [0.0] * 121
v2 = [0.0] * 121
UX = [0.0] * 121

i = j = k = ny1 = N = n_cheg = 0
diff = 0.0
conv_y = 0.0

# x = 10, 20, 30, 40, 50, 60, 70 uchun grafik ma'lumotlari
grafik_x = []
grafik_u = []

f = open('tezlik.txt', 'w')

Re = 600
ny1 = Ny - 1
N = 100
hx = 0.005
hy = 0.05
# u1[Ny] = 0; u2[Ny] = 0

for j in range(0, ny1 + 1):
    u1[j] = 1.0
    v1[j] = 0.0

for j in range(Ny, N + 1):
    u1[j] = 0.01
    u2[j] = u1[j]
    v1[j] = 0.0

for j in range(0, N + 1):
    print(f"{u1[j]:.2f} ", end="")
input()

# yechish boshlandi
for k in range(1, 15001):
    # QUVUR KESIMIDA SIMMETRIK HOL
    # u2[0] = u1[0] + 0.5 * (u1[1] - u1[0])  # buni chegaraviy qatlam tenglamasiga mosla
    u2[0] = u1[0] + (hx / u1[0]) * (u1[1] - u1[0]) / (Re * hy * hy)

    for j in range(1, N):
        u2[j] = (
            u1[j] * u1[j]
            - (hx / hy) * v1[j] * (u1[j + 1] - u1[j])
            + (hx / (Re * hy * hy)) * (u1[j + 1] - 2 * u1[j] + u1[j - 1])
        ) / u1[j]

    n_cheg = 0
    for j in range(1, N):
        UX[j] = u2[j] - u1[j]
        UX[j - 1] = u2[j - 1] - u1[j - 1]
        v2[j] = v2[j - 1] - 0.5 * (hy / hx) * (UX[j] - UX[j - 1])

    # chegarani topish
    for j in range(1, N + 1):
        if u2[j] > 0.011:
            n_cheg = n_cheg + 1
        else:
            break

    x = x + hx

    if k % 2000 == 0:
        grafik_x.append(int(round(x)))
        grafik_u.append(u2[0:N + 1].copy())

    if k % 100 == 0:
        print(f" x= {x:4.2f} chegara= {n_cheg}")
        f.write(f" x= {x:4.2f} chegara= {n_cheg}\n")
        for j in range(0, N + 1):
            f.write(f"{u2[j]:.5f} ")
        f.write("\n")

    n_cheg = 0

    # almashtirish
    for j in range(0, N + 1):
        u1[j] = u2[j]
        v1[j] = v2[j]

f.close()
y_vals = [j * hy for j in range(0, N + 1)]
ranglar = ['blue', 'green', 'red', 'purple', 'orange', 'brown', 'black']

for idx in range(len(grafik_x)):
    plt.plot(y_vals, grafik_u[idx], color=ranglar[idx], label=f"x = {grafik_x[idx]}")

plt.title("Tezlik profili (x = 10, 20, 30, 40, 50, 60, 70)", fontsize=14)
plt.xlabel("y", fontsize=12)
plt.ylabel("u", fontsize=12)
plt.grid(True)
plt.legend()
plt.show()