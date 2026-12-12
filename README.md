# envdiff

Zero-dependency Python CLI to audit `.env` files for debug flags or weak secrets and diff missing keys against `.env.example` 100% offline.

## Quick Start
```bash
python envdiff.py .env --example .env.example
```

## Run Tests
```bash
python -m unittest test_envdiff.py
```

## Need the Visual Offline App + Screen-Share Mask + CSPRNG Secret Generator?
Get the single-file HTML **Offline .env & Config Security Hardener** (EN/KR UI, `.env.example` sanitizer, Screen-Share Mask toggle, and `crypto.getRandomValues` key generator):
- Gumroad ($6): https://jjht77user.gumroad.com/l/oykji
- Itch.io ($6): https://leeyullsstudio.itch.io/offline-env-security-hardener

## License
MIT

