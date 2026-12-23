import os

PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "prompts")

def list_prompts():
    files = sorted([f for f in os.listdir(PROMPTS_DIR) if f.endswith(".md")])
    return files

def main():
    files = list_prompts()
    if not files:
        print("Folder prompts/ kosong. Pastikan file 01-*.md sampai 07-*.md sudah ada.")
        return

    print("=== Generator Prompt YouTube ===")
    for i, f in enumerate(files, 1):
        print(f"{i}. {f.replace('.md', '').replace('-', ' ').title()}")

    choice = int(input("\nPilih nomor prompt (1-7): ")) - 1
    if choice < 0 or choice >= len(files):
        print("Pilihan tidak valid.")
        return

    niche = input("Masukkan niche channel kamu: ")
    audience = input("Masukkan target audiens: ")
    goal = input("Masukkan tujuan utama (mis. 1.000 subscriber / monetisasi): ")

    with open(os.path.join(PROMPTS_DIR, files[choice]), "r", encoding="utf-8") as file:
        content = file.read()

    final_prompt = f"""{content}

---
**Konteks Channel Saya:**
- Niche: {niche}
- Target Audiens: {audience}
- Tujuan Utama: {goal}
"""
    output_file = "hasil-prompt.md"
    with open(output_file, "w", encoding="utf-8") as out:
        out.write(final_prompt)

    print(f"\nSelesai! Prompt siap pakai telah disimpan ke '{output_file}'.")

if __name__ == "__main__":
    main()
