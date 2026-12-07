def calc_bac(cc, regional, national):
    # أوزان شائعة: 25% مراقبة مستمرة، 25% جهوي، 50% وطني
    score = (cc * 0.25) + (regional * 0.25) + (national * 0.50)
    return round(score, 2)

if __name__ == "__main__":
    cc = float(input("نقطة المراقبة المستمرة (على 20): "))
    regional = float(input("نقطة الامتحان الجهوي (على 20): "))
    national = float(input("نقطة الامتحان الوطني (على 20): "))

    final = calc_bac(cc, regional, national)
    print(f"المعدل المتوقع ديالك هو: {final}/20")
