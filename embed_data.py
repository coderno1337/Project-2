import os

pages = [
    ('index.html', 'finance.csv'),
    ('sales.html', 'sales.csv'),
    ('crm.html', 'crm.csv'),
    ('production.html', 'production.csv'),
    ('supply_chain.html', 'supply_chain.csv')
]

for html_file, csv_file in pages:
    with open(f'data/{csv_file}', 'r') as f:
        csv_data = f.read()
    
    with open(html_file, 'r') as f:
        html_content = f.read()
    
    # Create the JS string with the data
    js_string = f"const csvData = `{csv_data.strip()}`;\n            Papa.parse(csvData, {{\n                header: true,"
    
    # Replace the fetch logic
    search_str = f"Papa.parse('data/{csv_file}', {{\n                download: true,\n                header: true,"
    
    if search_str in html_content:
        new_content = html_content.replace(search_str, js_string)
        with open(html_file, 'w') as f:
            f.write(new_content)
        print(f"Updated {html_file}")
    else:
        print(f"Could not find string in {html_file}")
