def hitung(angka1, operator, angka2):
    """Melakukan operasi aritmetika sederhana."""
    if operator == "+":
        return angka1 + angka2
    elif operator == "-":
        return angka1 - angka2
    elif operator == "*":
        return angka1 * angka2
    elif operator == "/":
        if angka2 == 0:
            raise ZeroDivisionError("Bilangan tidak dapat dibagi dengan nol.")
        return angka1 / angka2
    else:
        raise ValueError("Operator tidak dikenal.")


def main():
    print("=" * 35)
    print("       KALKULATOR SEDERHANA")
    print("=" * 35)
    print("Operator: +  -  *  /")
    print("Ketik 'q' untuk keluar.\n")

    while True:
        input_angka1 = input("Masukkan angka pertama: ").strip()
        if input_angka1.lower() == "q":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        operator = input("Masukkan operator (+, -, *, /): ").strip()
        input_angka2 = input("Masukkan angka kedua: ").strip()

        try:
            angka1 = float(input_angka1)
            angka2 = float(input_angka2)
            hasil = hitung(angka1, operator, angka2)
            print(f"Hasil: {angka1:g} {operator} {angka2:g} = {hasil:g}\n")
        except ValueError as error:
            print(f"Input tidak valid: {error}\n")
        except ZeroDivisionError as error:
            print(f"Kesalahan: {error}\n")


if __name__ == "__main__":
    main()
