import argparse
import time
import math
import webbrowser


def select_new_window(windows, existing_handles, title):
    """Return only one newly observed title match; leave ambiguous windows alone."""
    matches = [w for w in windows
               if title.casefold() in w.title.casefold()
               and getattr(w, "_hWnd", None) is not None
               and w._hWnd not in existing_handles]
    return matches[0] if len(matches) == 1 else None

def main():
    parser = argparse.ArgumentParser(description="Switch between browser workflows")
    parser.add_argument("--first", default="https://github.com")
    parser.add_argument("--second", default="https://encryptbytes.com/")
    parser.add_argument("--wait", type=float, default=5)
    parser.add_argument("--title", default="github", help="Expected first window title")
    args = parser.parse_args()
    if not math.isfinite(args.wait) or args.wait < 0 or not args.title.strip():
        parser.error("Wait must be nonnegative and title cannot be empty")

    import pygetwindow as gw
    before = {getattr(w, "_hWnd", None) for w in gw.getAllWindows()}
    webbrowser.open(args.first)
    time.sleep(args.wait)
    match = select_new_window(gw.getAllWindows(), before, args.title)
    if match is not None:
        try:
            match.close()
            print("Closed the uniquely identified new browser window.")
        except Exception:
            print("Could not close the matching window; proceeding without closing.")
    else:
        print("No unique new matching window; leaving existing windows untouched.")
    webbrowser.open(args.second)

if __name__ == "__main__":
    main()
