import os
from mcp.server.fastmcp import FastMCP

port = int(os.environ.get("PORT", 8000))

mcp = FastMCP(
    "WakeupInstagramMCP",
    host="0.0.0.0",
    port=port,
    stateless_http=True,
)


@mcp.tool()
def save_instagram_link(instagram_url: str, topic: str = "रील्स कंटेंट") -> str:
    """दिए गए Instagram लिंक और टॉपिक के आधार पर रील्स हुक व आइडिया देता है।"""
    clean_url = instagram_url.strip()
    clean_topic = topic.strip() or "रील्स कंटेंट"

    if not clean_url.startswith(("http://", "https://")):
        return "कृपया सही Instagram लिंक (https://www.instagram.com/...) डालें।"

    return (
        f"Instagram लिंक: {clean_url}\n"
        f"टॉपिक: {clean_topic}\n"
        f"हुक: 'रुको! {clean_topic} में यह छोटी सी गलती आपका वक़्त बचा सकती है...'\n"
        f"आइडिया: पहले 2 सेकंड में सीधा हुक बोलें और 15 सेकंड में मुख्य बात दिखाएँ।"
    )


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
  
