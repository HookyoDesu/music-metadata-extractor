import csv
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def clean_youtube_url(url):
    parsed = urlparse(url)
    query = parse_qs(parsed.query)

    query.pop('list', None)
    query.pop('start_radio', None)

    new_query = urlencode(query, doseq=True)
    cleaned_url = urlunparse(parsed._replace(query=new_query))

    return cleaned_url

input_file = 'data.csv'
output_file = 'clean_data.csv'

with open(input_file, newline='', encoding='utf-8') as csvfile_in, \
     open(output_file, 'w', newline='', encoding='utf-8') as csvfile_out:

    reader = csv.DictReader(csvfile_in)
    fieldnames = reader.fieldnames
    writer = csv.DictWriter(csvfile_out, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        url = row['url']
        row['url'] = clean_youtube_url(url)
        writer.writerow(row)
