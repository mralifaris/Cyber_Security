import os

BASE_DIR = "test_storage"
FILES = {
    "sample1.txt": "This is a test text file",
    "sample2.txt": "Lost data recovery simulation",
    "image.jpg": "FFD8FFE000104A464946"  # fake JPEG header
}

os.makedirs(BASE_DIR, exist_ok=True)

# Create files
for name, content in FILES.items():
    with open(os.path.join(BASE_DIR, name), "w") as f:
        f.write(content)

print("Files created.")

# Delete files (permanent delete simulation)
for file in os.listdir(BASE_DIR):
    os.remove(os.path.join(BASE_DIR, file))

print("Files deleted.")

def scan_for_signatures(file_path):
    signatures = {
        b'\xFF\xD8\xFF': "JPEG",
        b'%PDF': "PDF",
        b'This is': "TXT"
    }

    recovered = []

    with open(file_path, 'rb', errors='ignore') as f:
        data = f.read()

        for sig, filetype in signatures.items():
            if sig in data:
                recovered.append(filetype)

    return recovered

print("\nRecovery Report:")
print("Recently deleted files can be recovered if disk sectors are not overwritten.")
print("NTFS metadata allows partial recovery.")
print("Overwritten data is permanently lost.")
