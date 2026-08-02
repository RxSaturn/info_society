#!/usr/bin/env python3
"""Verifica os links dos arquivos Markdown do repositório.

Dois modos:
  --relative  confere se cada caminho relativo aponta para um arquivo existente
  --external  faz uma requisição HEAD em cada URL http ou https

O modo relativo roda em todo push. Ele é rápido e determinístico.
O modo externo roda por agendamento semanal. Ele depende de rede e de sites
de terceiros, então uma falha nele não significa erro no repositório.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

# Casa com o alvo de um link Markdown: ](alvo). Para de casar no primeiro
# parentese de fechamento ou espaco, o que exclui o titulo opcional do link.
LINK = re.compile(r"\]\(([^)\s]+)\)")

SKIP_DIRS = {".git", "node_modules", "__pycache__"}
USER_AGENT = "info-society-link-check/1.0 (+https://github.com/RxSaturn/info_society)"
TIMEOUT = 20


def markdown_files(root: str) -> list[str]:
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        found.extend(
            os.path.join(dirpath, f) for f in filenames if f.lower().endswith(".md")
        )
    return sorted(found)


def links_in(path: str) -> list[str]:
    with open(path, encoding="utf-8") as handle:
        return LINK.findall(handle.read())


def check_relative(files: list[str]) -> list[str]:
    failures = []
    checked = 0
    for path in files:
        base = os.path.dirname(path)
        for link in links_in(path):
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            # Um link pode carregar uma ancora. So o caminho importa aqui.
            target = urllib.parse.unquote(link.split("#")[0])
            if not target:
                continue
            checked += 1
            if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                failures.append(f"{path} -> {link}")
    print(f"links relativos verificados: {checked}")
    return failures


def head(url: str) -> tuple[str, int | str]:
    request = urllib.request.Request(
        url, method="HEAD", headers={"User-Agent": USER_AGENT}
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return url, response.status
    except urllib.error.HTTPError as error:
        # Muitos servidores recusam HEAD mas aceitam GET. Tenta de novo.
        if error.code in (403, 405, 501):
            try:
                get = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(get, timeout=TIMEOUT) as response:
                    return url, response.status
            except Exception as retry_error:  # noqa: BLE001
                return url, f"{type(retry_error).__name__}"
        return url, error.code
    except Exception as error:  # noqa: BLE001
        return url, type(error).__name__


def check_external(files: list[str]) -> list[str]:
    urls = set()
    for path in files:
        for link in links_in(path):
            if link.startswith(("http://", "https://")):
                urls.add(link.rstrip(".,;"))
    print(f"URLs externas únicas: {len(urls)}")

    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for url, status in pool.map(head, sorted(urls)):
            if isinstance(status, int) and status < 400:
                continue
            failures.append(f"{status}  {url}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--relative", action="store_true")
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    if not (args.relative or args.external):
        args.relative = True

    files = markdown_files(args.root)
    print(f"arquivos Markdown: {len(files)}")

    failures: list[str] = []
    if args.relative:
        failures += check_relative(files)
    if args.external:
        failures += check_external(files)

    if failures:
        print(f"\n{len(failures)} link(s) com problema:")
        for line in failures:
            print(f"  {line}")
        return 1

    print("\ntodos os links verificados estão OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
