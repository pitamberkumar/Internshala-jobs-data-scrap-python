# 📋 Internshala Job Scraper

A Python-based web scraping project that extracts internship listings from Internshala using Requests and BeautifulSoup. The project includes both sequential pagination and multi-threaded pagination implementations for data collection, along with automated Excel formatting using OpenPyXL.

## 🚀 Features

### Job Data Extraction

* Scrapes internship listings directly from Internshala.
* Extracts:

  * Job Title
  * Company Name
  * Location
  * Monthly Stipend
  * Duration
  * About Job
  * Required Skills

### Pagination Handling

* Supports traditional sequential pagination.
* Automatically navigates through multiple pages.

### Multi-Threaded Scraping

* Uses ThreadPoolExecutor for concurrent page scraping.
* Significantly improves scraping speed for large datasets.
* Suitable for collecting hundreds of internship records efficiently.

### Data Processing

* Organizes scraped data into structured Pandas DataFrames.
* Handles missing values gracefully.
* Cleans and standardizes extracted information.

### Professional Excel Formatting

* Automated Excel report generation using OpenPyXL.
* Corporate-style header formatting.
* Auto-sized columns for improved readability.
* Custom borders and alignment.
* Conditional highlighting for low-stipend internships.
* Optimized row heights and column widths.

---

## 🛠️ Technology Stack

* Python 3.x
* Requests
* BeautifulSoup4 (bs4)
* Pandas
* OpenPyXL
* Concurrent Futures (ThreadPoolExecutor)

---

## 📂 Project Structure

```text
Internshala-Job-Scraper/
│
├── README.md
├── simple_pagination.py
├── multithreaded_pagination.py
├── excel_designer.py
└── sample_output.xlsx
```

---

## 📦 Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas openpyxl lxml
```

---

## ▶️ Usage

### Run Sequential Pagination Scraper

```bash
python simple_pagination.py
```
**
### Run Multi-Threaded Scraper**

```bash
python multithreaded_pagination.py
```

### Apply Excel Formatting

```bash
python excel_designer.py
```

---

## 🔄 Workflow

```text
Start
 │
 ▼
Send Requests to Internshala
 │
 ▼
Parse HTML using BeautifulSoup
 │
 ▼
Handle Pagination
 │
 ▼
Extract Internship Details
 │
 ▼
Store Data in Pandas DataFrame
 │
 ▼
Export Raw Excel File
 │
 ▼
Apply Excel Formatting
 │
 ▼
Generate Final Report
 │
 ▼
End
```

---

## 📊 Output Fields

The generated Excel report contains:

| Field           | Description         |
| --------------- | ------------------- |
| Job             | Internship Title    |
| Company Name    | Hiring Company      |
| Location        | Internship Location |
| Monthly Stipend | Offered Stipend     |
| Duration        | Internship Duration |
| About Job       | Job Description     |
| Job Skill       | Required Skills     |

---

## ⚡ Performance Comparison

| Method                    | Description                                              |
| ------------------------- | -------------------------------------------------------- |
| Simple Pagination         | Scrapes pages sequentially, one page at a time           |
| Multi-Threaded Pagination | Scrapes multiple pages concurrently for faster execution |

---

## 📝 Disclaimer

This project is intended for educational purposes, web scraping practice, and data analysis. Please ensure compliance with the target website's Terms of Service and applicable regulations before using the scraper.
