# Replace this with actual requests + BeautifulSoup scraping
def fetch_case_data(case_type, case_number, filing_year):
    dummy_html = f"<html><body>Dummy for {case_type}/{case_number}/{filing_year}</body></html>"
    
    parsed = {
        'parties': 'John Doe vs State of Delhi',
        'filing_date': '2023-01-01',
        'next_hearing': '2025-09-01',
        'pdf_link': 'https://example.com/judgment.pdf'
    }

    return parsed, dummy_html
