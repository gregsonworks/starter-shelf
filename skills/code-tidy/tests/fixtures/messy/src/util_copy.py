def make_slug(text):
    out = text.strip().lower()
    out = out.replace(" ", "-")
    out = out.replace("_", "-")
    return out
