import multiprocessing
from pathlib import Path

import concurrent.futures
import requests


def download_file(url: str, name: int, output_dir: Path) -> None:
    print(f"Started downloading {name}")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / f"file{name}.jpg").write_bytes(response.content)
        print(f"Finished downloading {name}")
    except requests.RequestException as error:
        print(f"Failed downloading {name}: {error}")


def main() -> None:
    url = "https://picsum.photos/200/300?grayscale"
    output_dir = Path(__file__).resolve().parent /"files"
    with concurrent.futures.ProcessPoolExecutor() as executor:
        l1 = [url for i in range(30)]
        l2 = [i for i in range(30)]
        results = executor.map(download_file, l1, l2, [output_dir] * 30)
        for r in results:
            print(r)



if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
