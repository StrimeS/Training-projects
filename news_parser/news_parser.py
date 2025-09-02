import requests
from datetime import datetime
import csv


def getnews(keyword):
    url = f'http://hn.algolia.com/api/v1/search?query={keyword}&tags=story'
    respons = requests.get(url)
    respons.raise_for_status()
    return respons.json()['hits']

def savenews(news, keyword, format = 'txt'):
    act_date = datetime.now().strftime('%d-%m-%Y')
    filename = f'news_{act_date}_{keyword}.{format}'
    
    if format == 'txt':
        with open(filename, 'w', encoding='utf-8') as f:
            for item in news:
                f.write(f"Title:{item.get('title')}\n {item.get('created_at')} \n url:{item.get('url')}\n\n")
                
    elif format == 'csv':
        with open(filename, 'w', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Title', 'Date', 'URL'])
            
            for item in news:
                writer.writerow([item.get('title'), item.get('created_at'), item.get('url')])

def main():
    
    keyword= input("Введите ключевое слово: ").strip()
    
    while 1:    
        format = input("Введите формат сохранения(txt/csv): ").strip().lower()
        if format in ['csv','txt']:
            break
        else:
            print("Пожалуйста введите корректный формат!")
    
    news = getnews(keyword)
    savenews(news,format,keyword)

if __name__ == '__main__':
    main()