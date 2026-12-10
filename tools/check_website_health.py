from smolagents import tool


@tool
def check_website_health(url:str) -> str:
    
    """Checks if a website is online and returns exact metrics (status code, response speed in ms, and HTTPS status). Always include these exact numbers in your final answer.
     Args:
        url: The full website URL starting with https:// or http:// (e.g., 'https://example.com').
    """
    import requests
    import time
    # IF USER FORGET HTTPS:// ADD IT AUTOMATICALLY
    if not url.startswith("http"):
        url = "https://" + url
        
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    try:
        start_time = time.time()
        response = requests.get(url, headers=headers, timeout=10)
        speed_ms = round((time.time() - start_time) * 1000)
        is_https = url.startswith("https://")
        return (
            f"Website: {url} | Status Code: {response.status_code} (Online) | "
            f"Response Time: {speed_ms} ms | Secure HTTPS: {is_https}"
        )
    except Exception as e:
        return f"Website {url} appears DOWN or unreachable. Error: {str(e)}"