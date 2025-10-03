import string # Import modul string untuk mendapatkan daftar simbol

# =========================================================
# BAGIAN 1: FUNGSI UTAMA (Mempelajari Fungsi, Loop, String)
# =========================================================

def clean_text(text):
    """
    Membersihkan teks dari simbol (tanda baca) dan spasi berlebihan.

    Args:
        text (str): String input yang akan dibersihkan.

    Returns:
        str: String yang sudah bersih dan terformat.
    """
    # 1. Menghilangkan Tanda Baca/Simbol (Loop dan Conditional)
    
    # Membuat tabel terjemahan (mapping) untuk menghilangkan semua tanda baca.
    # string.punctuation berisi '!@#$%^&*()_+...[]{}|\\;:"\',.<>/?`~'
    translator = str.maketrans('', '', string.punctuation)
    
    # Mengaplikasikan terjemahan: semua simbol dihilangkan (diganti dengan None)
    cleaned = text.translate(translator)

    # 2. Menghilangkan Spasi Berlebihan (String Methods)
    
    # Mengubah semua baris baru (newline) menjadi spasi, lalu memecah teks 
    # menjadi kata-kata (list of words), dan menggabungkannya kembali
    # dengan satu spasi tunggal.
    cleaned = ' '.join(cleaned.split())

    # Mengubah teks menjadi huruf kecil semua (standardisasi data)
    cleaned = cleaned.lower()
    
    return cleaned

# =========================================================
# BAGIAN 2: LOGIKA PROGRAM UTAMA (Mempelajari I/O File)
# =========================================================

def process_file(input_filepath, output_filepath):
    """
    Membaca data dari file input, membersihkannya, dan menyimpannya ke file output.
    (Mempelajari Penanganan Error Dasar)
    """
    try:
        # 1. Baca data dari file input
        with open(input_filepath, 'r') as infile:
            raw_content = infile.read()
        
        print(f"[INFO] Berhasil membaca {input_filepath}.")
        
        # 2. Proses pembersihan menggunakan fungsi
        clean_content = clean_text(raw_content)
        
        # 3. Simpan data yang sudah bersih ke file output
        with open(output_filepath, 'w') as outfile:
            outfile.write(clean_content)
            
        print(f"[SUCCESS] Data yang sudah bersih disimpan di {output_filepath}.")

    except FileNotFoundError:
        # Penanganan error jika file input tidak ditemukan
        print(f"[ERROR] File '{input_filepath}' tidak ditemukan! Pastikan file sudah ada.")
    except Exception as e:
        # Penanganan error umum lainnya
        print(f"[ERROR] Terjadi kesalahan saat memproses file: {e}")

# =========================================================
# BAGIAN 3: EKSEKUSI PROGRAM
# =========================================================

if __name__ == "__main__":
    INPUT_FILE = "input_data.txt"
    OUTPUT_FILE = "cleaned_output.txt"
    
    process_file(INPUT_FILE, OUTPUT_FILE)

    
    
    """
    import string

def clean_text(text):
    translator = str.maketrans('', '', string.punctuation)
    cleaned = text.translate(translator)
    cleaned = ' '.join(cleaned.split())
    cleaned = cleaned.lower()
    return cleaned

def process_file(input_filepath, output_filepath):
    try:
        with open(input_filepath, 'r') as infile:
            raw_content = infile.read()
        
        print(f"[INFO] Berhasil membaca {input_filepath}.")
        
        clean_content = clean_text(raw_content)
        
        with open(output_filepath, 'w') as outfile:
            outfile.write(clean_content)
            
        print(f"[SUCCESS] Data yang sudah bersih disimpan di {output_filepath}.")

    except FileNotFoundError:
        print(f"[ERROR] File '{input_filepath}' tidak ditemukan! Pastikan file sudah ada.")
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan saat memproses file: {e}")

if __name__ == "__main__":
    INPUT_FILE = "input_data.txt"
    OUTPUT_FILE = "cleaned_output.txt"
    
    process_file(INPUT_FILE, OUTPUT_FILE)
    """