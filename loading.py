
import importlib


def check_dep():
    installed = {}
    missing = []
    pack = {
        "numpy": "numerical computation ready",
        "pandas": "Data manipulation ready",
        "matplotlib": "Visualization ready"
    }
    print("Checking dependencies:")

    for name, description in pack.items():
        try:
            mod = importlib.import_module(name)
            vers = mod.__version__

            installed[name] = vers
            print(f"[OK] {name} ({vers}) - {description}")
        except ImportError:
            print(f"[MISSING] {name}")
            missing.append(name)
    return installed, missing


def compare_ver(installed):
    print("\ninstalled package versions:")

    for name, vers in installed.items():
        print(f"{name}: {vers}")


def instruction():
    print("\n")
    print("\nInstall using pip:")
    print("pip install -r requirements.txt")

    print("\nInstall using Poetry:")
    print("poetry install")


def analyz(np, pd, plt):
    print("\nAnalyzing Matrix data...")

    data = np.random.normal(50, 10, 1000)
    print(f"Processing {len(data)} data points...")

    df = pd.DataFrame({
        "Matrix Signal": data
    })

    print("\nMatrix data statistics")
    print(df.describe())
    print("\nGenerating visualization...")

    plt.hist(df["Matrix Signal"])
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Signal")
    plt.ylabel("Frequency")

    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main():
    print("LOADING STATUS: loading progams...")
    installed, missing = check_dep()

    if missing:
        instruction()
        return

    compare_ver(installed)

    np = importlib.import_module("numpy")
    pd = importlib.import_module("pandas")
    plt = importlib.import_module("matplotlib.pyplot")

    analyz(np, pd, plt)
    print("\nDependency management:")
    print("pip uses requirement.txt")
    print("Peotry uses pyproject.toml and poetry.lock")


if __name__ == "__main__":
    main()
