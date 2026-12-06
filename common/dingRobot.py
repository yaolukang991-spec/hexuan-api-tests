"""Optional notification helper. Credentials are provided through environment variables."""
import base64
import hashlib
import hmac
import os
import time
import urllib.parse

import requests


def generate_sign():
    timestamp = str(round(time.time() * 1000))
    secret = os.environ.get("DINGTALK_SECRET", "")
    if not secret:
        raise RuntimeError("Set DINGTALK_SECRET before enabling notifications")
    message = f"{timestamp}\n{secret}".encode("utf-8")
    digest = hmac.new(secret.encode("utf-8"), message, hashlib.sha256).digest()
    return timestamp, urllib.parse.quote_plus(base64.b64encode(digest))


def send_dd_msg(content_str, at_all=True):
    webhook = os.environ.get("DINGTALK_WEBHOOK", "")
    if not webhook:
        raise RuntimeError("Set DINGTALK_WEBHOOK before enabling notifications")
    timestamp, sign = generate_sign()
    separator = "&" if "?" in webhook else "?"
    response = requests.post(
        f"{webhook}{separator}timestamp={timestamp}&sign={sign}",
        json={"msgtype": "text", "text": {"content": content_str}, "at": {"isAtAll": at_all}},
        timeout=15,
    )
    response.raise_for_status()
    return response.text
