"""OCR des encarts non résolus. Lancer depuis la racine du corpus."""
import concurrent.futures, json, os, subprocess
from pathlib import Path

def scan(row):
    image = row['image']
    run = subprocess.run(['tesseract', str(Path('images') / image), 'stdout', '--psm', '6',
                          '-c', 'load_system_dawg=0', '-c', 'load_freq_dawg=0'],
                         env=dict(os.environ, OMP_THREAD_LIMIT='1'), capture_output=True, check=True)
    return {'image': image, 'ocr': run.stdout.decode().strip()}

if __name__ == '__main__':
    rows = [json.loads(line) for line in open('audit/donnees/annonces.jsonl')]
    dest = Path('dechiffrements/ocr.jsonl')
    done = {json.loads(line)['image'] for line in dest.read_text().splitlines()} if dest.exists() else set()
    pending = [r for r in rows if r['statut_source']=='non-resolus' and r['image'] not in done]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool, dest.open('a') as out:
        for result in pool.map(scan, pending):
            print(json.dumps(result, ensure_ascii=False), file=out, flush=True)
