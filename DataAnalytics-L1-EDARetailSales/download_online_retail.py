"""Download the UCI Online Retail workbook required by the supplementary notebook.

Run from this directory: python download_online_retail.py
Source: Chen, D. (2015), UCI Machine Learning Repository, DOI 10.24432/C5BW33.
"""
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
DESTINATION = Path(__file__).resolve().parent / "Online Retail.xlsx"


def main():
    if DESTINATION.exists() and DESTINATION.stat().st_size > 1_000_000:
        print(f"Dataset already exists: {DESTINATION}")
        return
    request = Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    print("Downloading the official UCI Online Retail dataset (approximately 22.6 MB)...")
    try:
        with urlopen(request, timeout=90) as response, DESTINATION.open("wb") as output_file:
            output_file.write(response.read())
    except Exception:
        if DESTINATION.exists():
            DESTINATION.unlink()
        raise
    if DESTINATION.stat().st_size < 1_000_000:
        DESTINATION.unlink(missing_ok=True)
        raise RuntimeError("The downloaded file is unexpectedly small; please retry from the UCI page.")
    print(f"Download complete: {DESTINATION}")


if __name__ == "__main__":
    main()
