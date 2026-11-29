#!/usr/bin/env python3
"""Generate an offline OWASP ZAP Automation Framework YAML plan (no network calls)."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


def _escape_regex(url: str) -> str:
    return re.escape(url.rstrip("/"))


def build_plan_yaml(
    mode: str,
    target: str,
    api_format: str = "openapi",
    api_spec: str = "",
    auth: str = "none",
    ajax_spider: bool = False,
    policy: str = "Default Policy",
    report_dir: str = "/zap/wrk",
) -> str:
    """Render a safe ZAP Automation Framework YAML plan without embedding secrets."""
    parsed = urlparse(target)
    base_url = f"{parsed.scheme}://{parsed.netloc}" if parsed.scheme and parsed.netloc else target
    escaped = _escape_regex(base_url)

    lines = [
        "env:",
        "  contexts:",
        '    - name: "target-context"',
        "      urls:",
        f'        - "{base_url}"',
        "      includePaths:",
        f'        - "{escaped}.*"',
        "      excludePaths:",
        f'        - "{escaped}/logout.*"',
        '        - ".*\\\\.(png|jpg|jpeg|gif|svg|css|woff2)$"',
    ]

    if auth == "json":
        lines.extend([
            "      authentication:",
            '        method: "json"',
            "        parameters:",
            f'          loginPageUrl: "{base_url}/api/login"',
            f'          loginRequestUrl: "{base_url}/api/login"',
            '          loginRequestBody: \'{"email":"{%username%}","password":"{%password%}"}\'',
            "        verification:",
            '          method: "autodetect"',
            "      sessionManagement:",
            '        method: "headers"',
            "        parameters:",
            '          Authorization: "Bearer {%json:access_token%}"',
            "      users:",
            '        - name: "test-user"',
            "          credentials:",
            '            username: "${ZAP_USERNAME}"',
            '            password: "${ZAP_PASSWORD}"',
        ])
    elif auth == "oauth2":
        lines.extend([
            "      authentication:",
            '        method: "oauth2"',
            "        parameters:",
            '          grantType: "password"',
            f'          tokenEndpoint: "{base_url}/oauth/token"',
            '          clientId: "${ZAP_CLIENT_ID}"',
            '          clientSecret: "${ZAP_CLIENT_SECRET}"',
            "        verification:",
            '          method: "autodetect"',
            "      sessionManagement:",
            '        method: "headers"',
            "        parameters:",
            '          Authorization: "Bearer {%json:access_token%}"',
            "      users:",
            '        - name: "test-user"',
            "          credentials:",
            '            username: "${ZAP_USERNAME}"',
            '            password: "${ZAP_PASSWORD}"',
        ])
    elif auth == "browser":
        lines.extend([
            "      authentication:",
            '        method: "browser"',
            "        parameters:",
            f'          loginPageUrl: "{base_url}/login"',
            "          loginPageWait: 5",
            '          browserId: "firefox-headless"',
            "        verification:",
            '          method: "autodetect"',
            "      sessionManagement:",
            '        method: "autodetect"',
            "      users:",
            '        - name: "test-user"',
            "          credentials:",
            '            username: "${ZAP_USERNAME}"',
            '            password: "${ZAP_PASSWORD}"',
        ])

    lines.extend([
        "  parameters:",
        "    failOnError: true",
        "    failOnWarning: false",
        "    continueOnFailure: true",
        "    progressToStdout: true",
        "  vars: {}",
        "jobs:",
        '  - type: "passiveScan-config"',
        '    name: "passiveScan-config"',
        "    parameters:",
        "      maxAlertsPerRule: 10",
        "      scanOnlyInScope: true",
        "      enableTags: false",
    ])

    user_line = '      user: "test-user"' if auth != "none" else ""
    if mode == "api":
        spec = api_spec or target
        if api_format == "openapi":
            lines.extend([
                '  - type: "openapi"',
                '    name: "openapi-import"',
                "    parameters:",
                f'      apiUrl: "{spec}"',
                f'      targetUrl: "{base_url}"',
                '      context: "target-context"',
            ])
        elif api_format == "graphql":
            lines.extend([
                '  - type: "graphql"',
                '    name: "graphql-import"',
                "    parameters:",
                f'      endpoint: "{target}"',
                f'      schemaUrl: "{spec}"',
            ])
        elif api_format == "soap":
            lines.extend([
                '  - type: "soap"',
                '    name: "soap-import"',
                "    parameters:",
                f'      wsdlUrl: "{spec}"',
            ])
    else:
        lines.extend([
            '  - type: "spider"',
            '    name: "spider"',
            "    parameters:",
            '      context: "target-context"',
            f'      url: "{target}"',
            "      maxDuration: 2",
        ])
        if user_line:
            lines.append(user_line)
        if ajax_spider:
            lines.extend([
                '  - type: "spiderAjax"',
                '    name: "spiderAjax"',
                "    parameters:",
                '      context: "target-context"',
                f'      url: "{target}"',
                "      maxDuration: 2",
            ])
            if user_line:
                lines.append(user_line)

    lines.extend([
        '  - type: "passiveScan-wait"',
        '    name: "passiveScan-wait"',
        "    parameters:",
        "      maxDuration: 5",
    ])

    if mode == "full-active":
        lines.extend([
            '  - type: "activeScan"',
            '    name: "activeScan"',
            "    parameters:",
            '      context: "target-context"',
            f'      policy: "{policy}"',
            "      maxRuleDurationInMins: 5",
            "      maxScanDurationInMins: 30",
        ])
        if user_line:
            lines.append(user_line)

    lines.extend([
        '  - type: "report"',
        '    name: "report-json"',
        "    parameters:",
        '      template: "traditional-json"',
        f'      reportDir: "{report_dir}"',
        '      reportFile: "zap-report.json"',
        '      reportTitle: "OWASP ZAP Security Report"',
    ])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("baseline", "api", "full-active"), default="baseline")
    parser.add_argument("--target", default="https://staging.example.com", help="Authorized target base URL")
    parser.add_argument("--api-format", choices=("openapi", "graphql", "soap"), default="openapi")
    parser.add_argument("--api-spec", default="", help="API specification URL or file path")
    parser.add_argument("--auth", choices=("none", "json", "oauth2", "browser"), default="none")
    parser.add_argument("--ajax-spider", action="store_true", help="Include spiderAjax for SPAs")
    parser.add_argument("--policy", default="Default Policy", help="ZAP scan policy for full-active")
    parser.add_argument("-o", "--output", type=Path, help="Output YAML path (default: stdout)")
    parser.add_argument("--demo", action="store_true", help="Print a sample baseline plan to stdout")
    args = parser.parse_args()

    yaml_text = build_plan_yaml(
        mode="baseline" if args.demo else args.mode,
        target=args.target,
        api_format=args.api_format,
        api_spec=args.api_spec,
        auth=args.auth,
        ajax_spider=args.ajax_spider,
        policy=args.policy,
    )
    if args.output and not args.demo:
        args.output.write_text(yaml_text, encoding="utf-8")
        print(f"Wrote ZAP Automation Framework plan to {args.output}")
    else:
        sys.stdout.write(yaml_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
