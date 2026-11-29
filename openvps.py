#!/usr/bin/env python3
"""
openvps — سطر أوامر لإدارة حساب OpenVPS / Command-line client for the OpenVPS API.

المصدر الموثّق الوحيد: https://docs.openvps.dev
Documented API base: https://api.openvps.dev/v1

ضع مفتاح الـ API في متغير البيئة OPENVPS_API_KEY
Set your API key in the OPENVPS_API_KEY environment variable.
(أنشئ المفتاح من صفحة الملف الشخصي في حسابك / create it from your profile page)
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error

BASE_URL = os.environ.get("OPENVPS_BASE_URL", "https://api.openvps.dev/v1")


class ApiError(Exception):
    pass


def request(method, path, payload=None, params=None):
    key = os.environ.get("OPENVPS_API_KEY")
    if not key:
        sys.exit("OPENVPS_API_KEY غير موجود — set the OPENVPS_API_KEY env var first.")
    if params:
        query = "&".join(f"{k}={v}" for k, v in params.items() if v is not None)
        path = f"{path}?{query}"
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        method=method,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        data=json.dumps(payload).encode() if payload is not None else None,
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        try:
            body = json.load(e)
            err = body.get("error", {})
            raise ApiError(
                f"{err.get('code', e.code)}: {err.get('message', e.reason)}"
                f" (request_id: {err.get('request_id', 'n/a')})"
            )
        except json.JSONDecodeError:
            raise ApiError(f"HTTP {e.code}: {e.reason}")


def print_json(data):
    # النتيجة بصيغة JSON مرتّبة / pretty-printed JSON output
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_me(_args):
    print_json(request("GET", "/me"))


def cmd_profile_get(_args):
    print_json(request("GET", "/profile"))


PROFILE_FIELDS = [
    "name", "phone", "account_type", "company_name",
    "job_title", "website", "country", "bio",
]


def cmd_profile_update(args):
    payload = {f: getattr(args, f) for f in PROFILE_FIELDS if getattr(args, f) is not None}
    if not payload:
        sys.exit("لا يوجد ما يُحدَّث — pass at least one field, e.g. --name 'New Name'")
    print_json(request("PATCH", "/profile", payload=payload))


def _list_cmd(path):
    def run(args):
        print_json(request("GET", path, params={"limit": args.limit, "offset": args.offset}))
    return run


def main():
    p = argparse.ArgumentParser(
        prog="openvps",
        description="OpenVPS CLI — يدير حسابك عبر واجهة OpenVPS البرمجية الموثّقة.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("me", help="بيانات حسابك الحالي / current account").set_defaults(func=cmd_me)

    prof = sub.add_parser("profile", help="الملف الشخصي / profile")
    psub = prof.add_subparsers(dest="action", required=True)
    psub.add_parser("get", help="عرض الملف الشخصي").set_defaults(func=cmd_profile_get)
    pu = psub.add_parser("update", help="تعديل الملف الشخصي")
    for f in PROFILE_FIELDS:
        pu.add_argument(f"--{f}")
    pu.set_defaults(func=cmd_profile_update)

    for name, path, help_ar in [
        ("services", "/services", "قائمة الخدمات / list services"),
        ("invoices", "/invoices", "قائمة الفواتير / list invoices"),
        ("domains", "/domains", "قائمة النطاقات / list domains"),
    ]:
        lp = sub.add_parser(name, help=help_ar)
        lp.add_argument("--limit", type=int, default=50, help="max 100, default 50")
        lp.add_argument("--offset", type=int, default=0)
        lp.set_defaults(func=_list_cmd(path))

    args = p.parse_args()
    try:
        args.func(args)
    except ApiError as e:
        sys.exit(f"خطأ من الـ API / API error: {e}")


if __name__ == "__main__":
    main()
