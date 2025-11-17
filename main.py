import pandas as pd

def load_data():
    df = pd.read_csv("books.csv")
    df["price"] = df["price"].replace("£", "", regex=True).astype(float)
    return df

def hitung_buku_per_kategori(df):
    kategori = input("Masukkan nama kategori (awali dengan huruf kapital): ").strip()
    df_kategori = df[df["category"] == kategori]
    jumlah = len(df_kategori)
    print(f"Jumlah buku di kategori '{kategori}': {jumlah}")

def hitung_buku_rentang_harga(df):
    try:
        min_harga = float(input("Masukkan harga minimum: "))
        max_harga = float(input("Masukkan harga maksimum: "))
    except:
        print("Input tidak valid, harus berupa angka.")
        return
    df_filtered = df[(df["price"] >= min_harga) & (df["price"] <= max_harga)]
    print(f"Jumlah buku dengan harga {min_harga} - {max_harga} pounds: {len(df_filtered)}")

def rata_rata_harga_kategori(df):
    kategori = input("Masukkan kategori (awali dengan huruf kapital): ").strip()
    # Filter berdasarkan kategori
    df_kategori = df[df["category"] == kategori]
    if len(df_kategori) == 0:
        print("Kategori tidak ditemukan atau tidak ada data.")
        return
    rata2 = df_kategori["price"].mean()
    print(f"Rata-rata harga buku kategori '{kategori}' adalah: £{rata2:.2f}")

def filter_kategori_dan_harga(df):
    kategori = input("Masukkan kategori (awali dengan huruf kapital): ").strip()
    try:
        min_harga = float(input("Masukkan harga minimum: "))
        max_harga = float(input("Masukkan harga maksimum: "))
    except:
        print("Harga harus berupa angka.")
        return
    df_filter = df[
        (df["category"] == kategori) &
        (df["price"] >= min_harga) &
        (df["price"] <= max_harga)
    ]
    if len(df_filter) == 0:
        print("Tidak ada buku yang sesuai.")
        return
    print(f"\nBuku kategori '{kategori}' dengan harga {min_harga}-{max_harga}:\n")
    print(df_filter[["title", "price", "category"]].to_string(index=False))

def menu():
    print("=== MENU ===")
    print("1. Jumlah Buku Sesuai Kategori Tertentu")
    print("2. Jumlah Buku Sesuai Rentang Harga Tertentu")
    print("3. Rata-Rata Harga Buku Kategori Tertentu")
    print("4. Cari Buku berdasarkan Kategori dan Harga")
    print("5. Keluar")
    return input("Pilih menu: ")

def main():
    df = load_data()
    while True:

        pilihan = menu()
        if (pilihan == "1"):
            hitung_buku_per_kategori(df)
        elif (pilihan == "2"):
            hitung_buku_rentang_harga(df)
        elif (pilihan == "3"):
            rata_rata_harga_kategori(df)
        elif (pilihan == "4"):
            filter_kategori_dan_harga(df)
        elif (pilihan == "5"):
            print("Keluar Program.")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()