import os
ENTRY = 'My AI drafted my apology, scheduled my nap, then asked if it should apologize for the nap.'
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
if __name__ == "__main__":
    main()
