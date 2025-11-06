# This file is intentionally a small wrapper - duplicate exists to ensure import path from Jac
import os
def _get_client():
    try:
        import openai
    except Exception as e:
        raise RuntimeError("openai package not installed: " + str(e))
    key = os.environ.get("OPENAI_API_KEY") or os.environ.get("OPENAI_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY not set in environment")
    openai.api_key = key
    return openai

def summarize_text(text, max_tokens=250):
    client = _get_client()
    prompt = ("Summarize the following text into a concise (approx 100-180 words) description and list the key setup steps.\\n\\nTEXT:\\n" + text + "\\n\\nSUMMARY:")
    resp = client.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], max_tokens=max_tokens)
    try:
        content = resp['choices'][0]['message']['content']
    except Exception:
        content = str(resp)
    return content

def short_blurb(text, max_tokens=60):
    client = _get_client()
    prompt = ("In two short sentences, describe what the following Python module does: \\n\\n" + text)
    resp = client.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], max_tokens=max_tokens)
    try:
        content = resp['choices'][0]['message']['content']
    except Exception:
        content = str(resp)
    return content
