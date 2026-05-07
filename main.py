"""Temp smoke test — download the dataset, load one file, and print its head."""

from src.extraction.Extractor import Extractor

extractor = Extractor()

def main():
    print("Downloading dataset...")
    extractor.download_kaggle_data()
    print("Done.\n")

    print("Loading olist_customers_dataset.csv...")
    df = extractor.load_one_file("olist_customers_dataset.csv")
    print(df.head())

if __name__ == "__main__":
    main()