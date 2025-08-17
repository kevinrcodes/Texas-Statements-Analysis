import requests
from bs4 import BeautifulSoup
import pandas as pd

r = requests.get('https://www.tdcj.texas.gov/death_row/dr_executed_offenders.html', verify=False)
soup = BeautifulSoup(r.text, 'html.parser')
table = soup.find('table', title='Table showing list of executed inmates')
headers = []
for header in table.find_all('th'):
    headers.append(header.string)
header[2] = 'Last Statement'
header[5] = 'TDCJ Number'
data = pd.DataFrame(columns = headers)
for i, row in enumerate(table.find_all('tr')[1:]):
    row_data = row.find_all('td')
    row_text = [data.string for data in row_data]
    data.loc[len(data)] = row_text
    link = row.find('a')
    rq = requests.get('https://www.tdcj.texas.gov/death_row/'+link['href'], verify=False)
    soup2 = BeautifulSoup(rq.text, 'html.parser')
    paragraphs = soup2.find_all('p')
    flag = False
    text = []
    for paragraph in paragraphs:
        if paragraph is None or paragraph.string is None:
            continue
        if flag is True:
            text.append(paragraph.string)
        elif paragraph.string.contains('Last Statement:'):
            flag = True
    data.at[i, 'Last Statement'] = ' '.join(text)
data = data.drop('Link', axis=1)
data.to_json('new_data.json', orient='records')
