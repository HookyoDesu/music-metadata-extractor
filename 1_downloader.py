import os
import pandas as pd
import subprocess

INPUT_CSV = 'data.csv'
OUTPUT_DIR = 'mp3_downloads'

os.makedirs(OUTPUT_DIR, exist_ok=True)

def download_audio(url, output_path):
    cmd = [
        'yt-dlp',
        '--extract-audio',
        '--audio-format', 'mp3',
        '--audio-quality', '192K',
        '--format', 'bestaudio[ext=m4a]/bestaudio',
        '--postprocessor-args', '-threads 4',
        '--http-chunk-size', '1M',
        '--no-playlist',
        '-o', output_path,
        url
    ]

    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode == 0

def normalize(text):
    return str(text).strip().lower().replace(' ', '_')

def main():
    df = pd.read_csv(INPUT_CSV)

    for idx, row in df.iterrows():
        nick = normalize(row.get('nick', 'unknown'))
        tribe = normalize(row.get('tribe', 'unknown'))
        title = normalize(row.get('title', f'track_{idx+1}'))
        url = str(row['url']).strip()

        filename = f"{nick}_{tribe}_{title[:40]}.mp3"  # ограничиваем длину
        output_path = os.path.join(OUTPUT_DIR, filename)

        if os.path.exists(output_path):
            print(f"[✓] Уже скачано: {filename}")
            continue

        print(f"[↓] Скачиваем {url} -> {filename}")
        success = download_audio(url, output_path)

        if success:
            print("[✓] Готово")
        else:
            print("[!] Ошибка при скачивании")

if __name__ == '__main__':
    main()
