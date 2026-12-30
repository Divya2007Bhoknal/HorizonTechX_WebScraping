# HorizonTechX - Web Scraping Project

## Project Overview
This project is developed as part of the HorizonTechX Data Analytics Internship.

The main objective is to extract book information from a website using Python Web Scraping techniques and store the collected information in a structured CSV dataset.

## Objectives
- Extract book details from a website.
- Understand HTML structure.
- Use BeautifulSoup for web scraping.
- Collect data from multiple pages using pagination.
- Perform basic data quality checks.
- Store extracted data in CSV format.

## Technologies Used
- Python 3.14
- Requests
- BeautifulSoup
- Pandas
- Visual Studio Code

## Website Used
https://books.toscrape.com/

## Data Collection Details
- Total Pages Scraped: 50
- Total Books Collected: 1000

## Dataset Columns
1. Book Name
2. Price
3. Rating
4. Availability

## Data Quality Check
- Total Records: 1000
- Missing Values: 0
- Duplicate Records: 0
- Dataset Shape: (1000, 4)

## Project Files
- scraper.py - Python web scraping program.
- books_data.csv - Extracted book dataset.
- README.md - Project documentation.

## How to Run the Project

### Step 1: Install Required Libraries
pip install requests beautifulsoup4 pandas

### Step 2: Run the Python File
python scraper.py

### Step 3: View Dataset
Open books_data.csv to view the extracted book information.

## Conclusion
Successfully scraped 1000 book records from 50 website pages using Python. The collected data was stored in CSV format and checked for missing and duplicate records.

## Author
HorizonTechX Data Analytics Intern