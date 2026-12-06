# Reading Time CLI

Estimate how long a text or Markdown document takes to read. It counts words and divides by a configurable reading speed.

## Usage

```bash
python main.py article.md
python main.py article.md --wpm 250
cat article.md | python main.py -
```

The default is 200 words per minute. The estimate rounds up to at least one minute for non-empty text. Markdown markup is counted as part of the text, so treat the result as an estimate.

Requires Python 3.9+. Licensed under MIT.
