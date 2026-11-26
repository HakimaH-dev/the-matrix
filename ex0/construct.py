import os
import sys
import site

if sys.prefix != sys.base_prefix:
    # dedans
    print("MATRIX STATUS: Welcome to the construct")
    print(f"\nCurrent Python: {sys.executable}")

    environement = os.path.basename(sys.prefix)
    print(f"Virtual Environment: {environement}")
    print(f"Environment Path: {sys.prefix}")

    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.")

    print("\nPackage installation path:")

    patch = site.getsitepackages()

    for chemin in patch:
        if os.path.basename(chemin) == "site-packages":
            modif = chemin
            break

    print(f"{modif}")

else:
    # dehors
    print("MATRIX STATUS: You're still plugged in\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")

    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")

    print("To enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate # On Unix")
    print(r"matrix_env\Scripts\activate # On Windows")

    print("\nThen run this program again.")
