#No 1
def convert_temperature(value, unit):
    if unit.upper() == 'C':
        return (value * 9/5) + 32
    elif unit.upper() == 'F':
        return (value - 32) * 5/9
    else:
        raise ValueError("Unit Harus 'C' atau 'F'")
    
print("=========== Konfersi Suhu ===========")
try:  
    input_suhu = float(input("Masukkan Nilai Suhu:"))
    unit = input("Masukkan satuan suhu ('C' untuk Celcius dan 'F' untuk Farenheit)")
    konversi = convert_temperature(input_suhu, unit)
    if unit.upper() == 'C':
        print(f"{input_suhu}C = {konversi: 2f} F")
    elif unit.upper() == 'F':
        print(f"{input_suhu} F = {konversi:.2f} C")
    else:
        print("Satuan tidak dikenal.")
except ValueError as e:
    print("Terjadi kesalahan:", e)
    
    
#No 2
# Menghitung luas lingkaran menggunakan lambda
area_circle = lambda r: 3.14159 * (r ** 2)

# Contoh penggunaan
radius = float(input("Masukkan jari-jari lingkaran: "))
print("Luas lingkaran adalah:", area_circle(radius))
