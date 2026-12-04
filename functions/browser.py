import webbrowser


WEBSITES = {
    "youtube": "https://www.youtube.com/",
    "google": "https://www.google.com/",
    "github": "https://github.com/",
    "naver": "https://www.naver.com/"
}


def open_website(name):
    name = name.strip().lower()
    url = WEBSITES.get(name)

    if url is None:
        return "Website not found, sir."

    try:
        if webbrowser.open(url, new=2):
            return f"Opening {name.capitalize()}, sir."

        return "Unable to open the browser, sir."

    except Exception as error:
        print(f"[BROWSER ERROR] {error}")
        return f"Unable to open {name}, sir."