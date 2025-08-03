from flask import Flask, render_template, request, redirect, url_for, flash
from database import log_query_and_response
from scraper import fetch_case_data
import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/fetch', methods=['POST'])
def fetch():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    filing_year = request.form['filing_year']

    if not all([case_type, case_number, filing_year]):
        flash("Please fill in all fields.")
        return redirect(url_for('home'))

    try:
        parsed, raw_html = fetch_case_data(case_type, case_number, filing_year)
        log_query_and_response(case_type, case_number, filing_year, raw_html)
        return render_template('result.html', parsed=parsed)

    except Exception as e:
        flash(f"Error occurred: {str(e)}")
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
