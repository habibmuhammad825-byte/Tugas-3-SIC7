def konversi_suhu(nilai, dari, ke):
    """
    Konversi suhu antar satuan (Celsius, Fahrenheit, Kelvin).
    dari & ke: "c", "f", atau "k" (tidak case sensitive).
    nilai: angka suhu.
    """

    # Normalisasi input agar case insensitive
    dari = dari.lower()
    ke = ke.lower()

    # Validasi satuan input
    if dari not in ["c", "f", "k"] or ke not in ["c", "f", "k"]:
        return "Error: satuan tidak valid. Gunakan 'c', 'f', atau 'k'."

    # Validasi nilai Kelvin tidak boleh negatif
    if dari == "k" and nilai < 0:
        return "Error: suhu dalam Kelvin tidak boleh negatif."

    # Jika satuan asal sama dengan tujuan
    if dari == ke:
        return nilai

    # Konversi ke Celsius dulu
    if dari == "c":
        c = nilai
    elif dari == "f":
        c = (nilai - 32) * 5/9
    elif dari == "k":
        c = nilai - 273.15

    # Dari Celsius ke target
    if ke == "c":
        return c
    elif ke == "f":
        return (c * 9/5) + 32
    elif ke == "k":
        return c + 273.15
from utils import konversi_suhu

def main():
    print("=== Program Konversi Suhu ===")
    try:
        nilai = float(input("Masukkan nilai suhu: "))
        dari = input("Masukkan satuan asal (C/F/K): ")
        ke = input("Masukkan satuan tujuan (C/F/K): ")

        hasil = konversi_suhu(nilai, dari, ke)

        if isinstance(hasil, str):  # kalau hasil berupa error message
            print(hasil)
        else:
            print("\n=== Hasil Konversi ===")
            print(f"1. Nilai      : {nilai}")
            print(f"2. Dari Satuan: {dari.upper()}")
            print(f"3. Ke Satuan  : {ke.upper()}")
            print(f"-> Hasil      : {hasil:.2f} {ke.upper()}")

    except ValueError:
        print("Error: Nilai suhu harus berupa angka.")

if __name__ == "__main__":
    main()
