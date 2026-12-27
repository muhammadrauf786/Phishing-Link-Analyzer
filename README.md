# Phishing Link Analyzer: Typosquatting Substrings, Honest Limits

A small Python teaching example that extracts links from plain email text, checks hosts for five brand names plus five warning words, and optionally asks a model to score message urgency. It never fetches suspicious links. It is not enterprise email filtering and a zero score does not mean safe.

Full write-up: https://muhammadrauf.com/phishing-link-analyzer-python-typosquatting/

## Honest scope, read first

Checked on 2026-12-27 with synthetic probes and both unit tests, no live model call. The extractor stops at slash, question mark, and at sign, so path, query, port, and the real host after a decoy userinfo section are discarded: a brand domain, at sign, attacker host link is extracted as only the brand part and judged clean. Bare domains, www links, and uppercase schemes extract nothing. One letter brand imitations, brand plus secure wording, punycode lookalikes, IP hosts, shorteners, and brand subdomains of attacker domains all pass, while real Microsoft login and Google account hosts are flagged because there is no official allowlist or registrable domain parsing. Without the model library or key urgency is zero, so unmeasured reads as safe. The model reply schema is unvalidated: string or null scores crash when a link is flagged, negative scores produce negative risk. Full message text goes to the model verbatim, with no redaction or untrusted data boundary. Banners print before JSON and every completed report exits zero.

## Features

- Regex link extraction from plain text, suspicious links are never fetched
- Brand plus warning word substring heuristic for five brands
- Optional model urgency score with graceful fallback without library or key
- JSON report after a console banner
- Two unit tests covering extraction and the textbook typosquatting case

## Installation

```bash
git clone https://github.com/muhammadrauf786/Phishing-Link-Analyzer.git
cd Phishing-Link-Analyzer
pip install -r requirements.txt
python src/phishing_analyzer.py --text "Urgent verify your account"
```

Python 3.9 or newer. Set OPENAI_API_KEY only if you want the urgency score, and redact identifiers first. Follow your organisation phishing reporting route before pasting real mail anywhere.

## Safer pre-click workflow

1. Preserve and defang the original message and full link, never open it with live sessions.
2. Parse scheme, userinfo, host, port, path, and query, identify the registrable domain, decode punycode.
3. Compare with official brand domains using similarity and confusable checks, allowlist genuine sign-in hosts.
4. Check sender authentication, reply to, display text versus destination, attachments, and QR codes.
5. Reputation, domain age, and redirect expansion only through approved isolated services.
6. Verify through a known bookmark, app, or number, then report so the campaign can be hunted everywhere.

## Testing

```bash
python -m unittest discover -s tests -v
```

Two tests pass. Needed coverage: userinfo decoys, subdomain decoration, case, bare domains, lookalikes, official hosts, malformed scores, planted instructions, and model failure replies.

## Limitations

- Extractor discards path, query, port, and real host after userinfo decoy
- Five brands, five words, no similarity, homograph, reputation, or sender checks
- Unmeasured urgency scores zero, model reply schema unvalidated, full text sent verbatim
- Exit zero for every report, banner breaks JSON parsing, hardcoded model, unpinned dependency

## Contributing

See CONTRIBUTING.md. Evidence and honest unknowns come before new scores.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
