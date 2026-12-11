"""Metric-only Qwen4 client; does not manage services or publish generated text."""
import argparse
import json
import time
import urllib.request
from pathlib import Path

PROMPTS = [
    'Write Python code for a TTLCache class with get and set methods using an injected monotonic clock. Expired entries return None. Include clear type annotations and no external dependencies. Explain the time complexity briefly.',
    'Implement a Python function reconcile_records(existing, incoming) that upserts incoming records by their string id, preserves existing order, appends new ids, and does not mutate either input. Include validation for missing ids and duplicate incoming ids.',
]

def synthetic_prompt(rows):
    records = '\n'.join(f'Entry {i}: tenant_id=T{i%13}; booking_id=B{i}; state=CONFIRMED; amount_minor={1000+i}; currency=USD; revision={i%7}.' for i in range(rows))
    return records + '\nSummarize the schema of these records and implement Python validation of one record. Do not enumerate the records.'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:8094')
    parser.add_argument('--model', default='qwen4-benchmark')
    parser.add_argument('--suite', choices=['high', 'short', 'long', 'stress'], default='high')
    parser.add_argument('--label', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    thinking = args.suite == 'high'

    def request(prompt, limit=192):
        payload = {'model': args.model, 'messages': [{'role': 'user', 'content': prompt}],
                   'max_tokens': limit, 'temperature': 1.0 if thinking else 0,
                   'seed': 42, 'stream': False,
                   'chat_template_kwargs': {'reasoning_effort': 'high' if thinking else 'off', 'enable_thinking': thinking}}
        if thinking:
            payload.update(top_p=0.95, top_k=20)
        req = urllib.request.Request(args.base_url.rstrip('/') + '/v1/chat/completions',
                                     data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
        start = time.monotonic()
        with urllib.request.urlopen(req, timeout=360) as response:
            data = json.load(response)
        return {'wall_seconds': time.monotonic() - start, 'timings': data['timings'],
                'usage': data['usage'], 'finish_reason': data['choices'][0]['finish_reason']}

    request('Reply with the word ready.', 8)
    prompts = PROMPTS if args.suite in ['high', 'short'] else [synthetic_prompt(2200 if args.suite == 'stress' else 420)]
    results = [request(prompt) for prompt in prompts]
    timings = [row['timings'] for row in results]
    result = {'label': args.label, 'suite': args.suite, 'requests': results,
              'decode_tps': sum(t['predicted_n'] for t in timings) / sum(t['predicted_ms'] / 1000 for t in timings),
              'prefill_tps': sum(t['prompt_n'] for t in timings) / sum(t['prompt_ms'] / 1000 for t in timings),
              'wall_seconds': sum(row['wall_seconds'] for row in results)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
