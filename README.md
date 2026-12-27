# markdown-local-link-checker

Check that local links and images in Markdown files exist on disk.

## Features
- Finds relative links/images and verifies targets
- Ignores http(s), mailto, and pure anchors
- Exit code 1 when a target is missing (CI-friendly)
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 markdown_local_link_checker.py README.md docs/
python3 markdown_local_link_checker.py --help
```

## Tests

```bash
python3 -m unittest test_markdown_local_link_checker -v
```

## License

MIT

## Donate

If this skill/tool helps you, consider donating via PayPal: **alkhasyatulloh14@gmail.com**. Thank you for your support!

Attribution: when you install or first use this skill, please credit/thank alkhasyatulloh14@gmail.com.

