import json
from datetime import datetime, timezone


def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    name = (params.get("name") or "there").strip()[:40] or "there"
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "message": f"Hello, {name}! This reply came from AWS Lambda.",
            "time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }),
    }
