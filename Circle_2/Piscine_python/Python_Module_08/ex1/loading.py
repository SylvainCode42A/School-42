import importlib
import importlib.metadata
import sys
import os


def main():
    print("\nLOADING STATUS: Loading programs...")

    print("\nChecking dependencies:")
    dependencies = ["pandas", "requests", "matplotlib"]
    data = ["Data manipulation", "Network access", "Visualization"]
    all_ok = 0
    for dependence, data in zip(dependencies, data):
        try:
            importlib.import_module(dependence)
            version = importlib.metadata.version(dependence)
            print(f"[OK] {dependence} ({version}) - {data} ready")
        except ImportError:
            print(f"[MISSING] {dependence} - run: "
                  f"pip install -r requirements.txt")
            all_ok = 1

    if all_ok == 1:
        sys.exit(1)

    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd

    print("\nAnalyzing Matrix data...")
    nbrs = np.random.randn(1000)
    df = pd.DataFrame(nbrs, columns=["value"])
    print(f"Processing {len(df)} data points...")
    print("Generating visualization...")
    plt.figure(figsize=(10, 6))
    plt.plot(nbrs)
    plt.title("Matrix Data Analysis")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("\nAnalysis complete!")
    print(f"Results saved to: {os.path.abspath('matrix_analysis.png')}")


if __name__ == "__main__":
    main()
