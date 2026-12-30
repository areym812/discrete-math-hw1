from sets import check
from ventilation import controller
from regions import regions

print("A. Проверка равенств")
for eq in ["¬(A∪B)=¬A∩¬B", "¬(A∩B)=¬A∪¬B", "A∩(B∪C)=(A∩B)∪(A∩C)",
           "¬¬A=A", "A∖B=A", "A△B=B△A", "(A∖B)∖C=A∖(B∖C)"]:
    ok, count, example = check(eq, 3)
    fast = check(eq, 3, True)
    if ok:
        print(eq, "верно, проверок", count, "и", fast[1])
    else:
        print(eq, "контрпример", example)

print("\nB. Вентиляция")
for x in [0.1, 0.9]:
    heights, mean, peak = controller(x)
    print(x, [round(h, 2) for h in heights], f"центр {mean:.2f}%, максимум {peak}%")

print("\nC. Распределение событий")
print(" A  B  C AB AC BC ABC Нет")
for row in regions(20, 24, 22, 13, 12, 14, 60):
    print(*(f"{v:2}" for v in row))
