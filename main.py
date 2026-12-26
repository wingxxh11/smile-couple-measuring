LINE = 'Please excuse him: he snoozed me 9 times, buried me under the pillow, so I listed the flat for an 8 a.m. open house. A couple is measuring the bedroom. Smile.'

import os


def main():
    if '\n' in LINE or '\r' in LINE:
        raise SystemExit("LINE must be a single line with no newline or carriage return")
    if not (1 <= len(LINE) <= 200):
        raise SystemExit("LINE length must be between 1 and 200 characters")
    if LINE.strip() == '':
        raise SystemExit("LINE must not be only whitespace")

    print(len(LINE))

    try:
        data = (LINE + '\n').encode('utf-8')
    except UnicodeEncodeError:
        raise SystemExit("LINE is not encodable as UTF-8")

    target = '/output/entry.txt'
    try:
        os.makedirs('/output', exist_ok=True)
        with open(target, 'wb') as f:
            f.write(data)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, 'output', 'entry.txt')
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, 'wb') as f:
            f.write(data)

    with open(target, 'rb') as f:
        written = f.read()

    if written != data:
        raise SystemExit("written file does not match LINE exactly")


if __name__ == '__main__':
    main()
