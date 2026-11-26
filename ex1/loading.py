import importlib.util
import importlib.metadata
import sys
import importlib


def check_dependencies() -> bool:
    lib = ["pandas", "numpy", "matplotlib"]
    missing = []
    print("Checking dependencies:")
    for package in lib:
        if importlib.util.find_spec(package) is not None:
            version = importlib.metadata.version(package)
            print(f"[OK] {package} ({version})")
        else:
            print(f"[MISSING] {package}")
            missing.append(package)
    if missing:
        print("\nMissing dependencies detected!")
        print("Install with pip: pip install -r requirements.txt")
        print("Install with Poetry: poetry install")
        return False
    return True


def compare_versions() -> None:
    lib = ["numpy", "pandas", "matplotlib"]
    print("\nPackage versions:")
    for package in lib:
        version = importlib.metadata.version(package)
        print(f"{package}: {version}")
    print(f"Python environment: {sys.prefix}")


def generate_matrix_data() -> list[int]:
    np = importlib.import_module("numpy")
    matrix_data = np.random.randint(0, 100, size=1000)
    return matrix_data.tolist()


def analyze_matrix_data(matrix_data: list[int]) -> None:
    pd = importlib.import_module("pandas")
    dataframe = pd.DataFrame(matrix_data, columns=["Matrix Signal"])
    print(f"{dataframe.describe()}")


def visualize_matrix_data(matrix_data: list[int]) -> None:
    graphique = importlib.import_module("matplotlib.pyplot")

    graphique.plot(matrix_data)
    graphique.title("Matrix graphique")
    graphique.xlabel("Data Point")
    graphique.ylabel("Signal Value")
    graphique.savefig("matrix_analysis.png")
    graphique.close()


def teste() -> None:
    print("LOADING STATUS: Loading programs...\n")

    if not check_dependencies():
        return
    compare_versions()
    print("\nAnalyzing Matrix data...")

    matrix_data = generate_matrix_data()

    print(f"Processing {len(matrix_data)} data points...")

    analyze_matrix_data(matrix_data)

    print("\nGenerating visualization...")
    visualize_matrix_data(matrix_data)

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    teste()
