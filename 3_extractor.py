import pandas as pd
import yt_dlp
import os

INPUT_CSV = 'clean_data.csv'  # Входной файл с ссылками
OUTPUT_CSV = 'data_extracted.csv'  # Выходной файл с метаданными

def extract_metadata(url):
    ydl_opts = {
        'quiet': True,
        'simulate': True,
        'forcejson': True,
        'no_warnings': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title'),
                'uploader': info.get('uploader'),
                'duration': info.get('duration'),
                'upload_date': info.get('upload_date'),
                'view_count': info.get('view_count'),
                'like_count': info.get('like_count'),
                'channel_url': info.get('channel_url'),
                'categories': ', '.join(info.get('categories', [])) if info.get('categories') else None,
                'tags': ', '.join(info.get('tags', [])) if info.get('tags') else None,
                'genre': info.get('genre'),
            }
    except Exception as e:
        return {'error': str(e)}

def normalize(text):
    return str(text).strip().lower() if pd.notna(text) else 'unknown'

def main():
    df = pd.read_csv(INPUT_CSV)

    df['nick'] = df['nick'].apply(normalize)
    df['tribe'] = df['tribe'].apply(normalize)
    df['url'] = df['url'].fillna('').str.strip()

    # Считываем уже обработанные URL, если файл существует
    processed_urls = set()
    if os.path.exists(OUTPUT_CSV):
        existing_df = pd.read_csv(OUTPUT_CSV)
        processed_urls = set(existing_df['url'].dropna().unique())

    # Если файла нет — создаём с заголовком
    write_header = not os.path.exists(OUTPUT_CSV)

    for _, row in df.iterrows():
        url = row['url']
        if url in processed_urls:
            print(f"Пропускаем уже обработанный URL: {url}")
            continue

        print(f"Извлекаем: {url}")
        data = extract_metadata(url)
        data.update({
            'nick': row['nick'],
            'tribe': row['tribe'],
            'url': url
        })

        # Записываем результат в файл (дописываем, без индекса)
        pd.DataFrame([data]).to_csv(OUTPUT_CSV, mode='a', header=write_header, index=False, encoding='utf-8')
        write_header = False  # Заголовок пишем только один раз

    print(f"Готово. Результаты сохранены в {OUTPUT_CSV}")

if __name__ == '__main__':
    main()
