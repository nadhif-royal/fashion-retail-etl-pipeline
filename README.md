# Fashion Retail ETL Pipeline 🛍️📊

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.2.1-150458?logo=pandas)
![Pytest](https://img.shields.io/badge/Pytest-8.1.1-0A9EDC?logo=pytest)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4.12.3-green)

An end-to-end, modular Extract, Transform, Load (ETL) pipeline designed to collect and process fashion retail competitor data. This project extracts product information via web scraping, cleans and transforms the data using Pandas, and loads it into a structured CSV format ready for Data Science analysis.

## 🚀 Key Features
*   **Web Scraping (Extract):** Automatically traverses multiple pages to extract product details (Title, Price, Rating, Colors, Size, Gender) using heuristic text-scanning techniques.
*   **Data Cleaning (Transform):** Handles missing values, removes duplicates, standardizes strings, and converts currency (USD to IDR).
*   **Data Storage (Load):** Safely exports the transformed DataFrame into a clean `.csv` file.
*   **Modular Architecture:** Separation of concerns (`extract.py`, `transform.py`, `load.py`) for maintainability.
*   **Unit Testing:** Automated testing implemented using `pytest` to ensure data integrity and transformation accuracy.

## 📂 Project Structure
```text
submission-pemda/
├── tests/
│   ├── test_extract.py
│   ├── test_transform.py
│   └── test_load.py
├── utils/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── main.py
├── products.csv
├── requirements.txt
└── README.md

```

## ⚙️ Installation & Setup

1. Clone this repository:

```bash
   git clone [https://github.com/nadhif-royal/fashion-retail-etl-pipeline.git](https://github.com/nadhif-royal/fashion-retail-etl-pipeline.git)
   cd fashion-retail-etl-pipeline

```

2. Create and activate a virtual environment:

```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate

```

3. Install dependencies:

```bash
   pip install -r requirements.txt

```

## 🏃‍♂️ How to Run

**1. Run the ETL Pipeline:**
Execute the orchestrator script to start scraping, transforming, and loading the data.

```bash
python main.py

```

*(The output will be saved as `products.csv` in the root directory).*

**2. Run Unit Tests:**
To verify the integrity of the pipeline, run the automated tests.

```bash
python -m pytest
