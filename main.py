"""Self-incriminating bug line: a bug-report subject where the
reporter is obviously at fault.

Writes the line to /output/entry.txt and prints it. First-person
confession: the app 'forgot' a Wi-Fi password the reporter changed
at 2:47 a.m. and told no one, including themselves.
"""

import os

TEXT = (
    "BUG: App 'forgot' my Wi-Fi password again — the same one I "
    "changed at 2:47 a.m. and told absolutely no one, including me."
)


def _self_check():
    # Gate checks plus the confession mechanics: it must open as a bug
    # report, be in the first person, and keep the 2:47 a.m. detail
    # that makes the reporter obviously the culprit.
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) <= 140
    assert TEXT.startswith("BUG:") and " my " in TEXT
    assert "2:47 a.m." in TEXT and TEXT.endswith("including me.")


def main():
    _self_check()
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
