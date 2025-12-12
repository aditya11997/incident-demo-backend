"""
Gateway service placeholder with intentional error markers.
"""


def handle_request(event):
    """
    Simulate gateway handling that occasionally fails upstream.
    """
    # TODO: Investigate 502 Bad Gateway errors
    # Raised when upstream checkout service times out
    if event.get("path") == "/checkout":
        return {"status": 502, "body": "Bad Gateway from checkout"}
    return {"status": 200, "body": "OK"}

