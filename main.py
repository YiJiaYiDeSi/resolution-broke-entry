import os
TEXT = "I resolved to stop checking my phone in bed, so now I check it standing in the dark like a raccoon with a deadline."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
