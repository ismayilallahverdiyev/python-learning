def yetkinlikdir(yas):
    if yas >= 18:
        return "Yetkin"
    else:
        return "Yetkin deyil"

print(yetkinlikdir(20))
print(yetkinlikdir(15))
print(yetkinlikdir(18))