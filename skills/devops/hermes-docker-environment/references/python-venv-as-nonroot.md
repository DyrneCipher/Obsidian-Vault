# Python Virtual Environment as Non-Root User

## Problem

When `pip install` fails with `[Errno 13] Permission denied` inside a virtual environment, the cause is almost always that the `site-packages` directory is owned by `root`, and the agent runs as a non-root user (`hermes`) without `sudo`.

## Diagnostic

```bash
ls -ld /path/to/venv/lib/python3.13/site-packages/
# If owner is root → confirmed
```

## Solution 1: chown (requires root)

Brandon runs:
```bash
chown -R hermes:hermes /path/to/venv/lib/python3.13/site-packages/
```

## Solution 2: Recreate venv as non-root user

```bash
cd /opt/hermes  # hermes-owned path
python3 -m venv my_venv
. my_venv/bin/activate
pip install <packages>
```

This works because all files are created as `hermes` from the start.

## Solution 3: Bootstrap pip into fresh venv

If pip isn't installed in the fresh venv:
```bash
cd /opt/hermes
python3 -m venv velum_venv
curl -sS https://bootstrap.pypa.io/get-pip.py -o get-pip.py
. velum_venv/bin/activate
python get-pip.py --force-reinstall
pip install astropy python-gnupg httpx scipy matplotlib
```

## Packages Installed (2026-06-06)

Working combination:
- Python 3.13
- astropy 7.2.0
- python-gnupg 0.5.6
- httpx 0.28.1
- scipy 1.17.1
- matplotlib 3.10.9

All importable via:
```bash
/opt/hermes/velum_venv/bin/python -c "import astropy, gnupg, httpx; print('OK')"
```
