AutoBrowserSwitch – Automated Browser Navigation Tool

Short Description:

A lightweight automation script that opens a website, waits, closes a uniquely identified new matching window when available, and then redirects to another website without user interaction.

---

Long Description (Professional & Easy to Understand)

AutoBrowserSwitch is a simple automation tool developed to streamline repetitive browser actions.
The script automatically:

* Opens a predefined website
* Waits for a few seconds
* Searches for the browser window by title
* Closes only a uniquely identified new matching window
* Opens another required website

This tool is useful for:

* Demonstrating Python-based GUI automation
* Auto-loading and switching between browser sessions
* Saving time during daily workflows
* Training interns on basic automation concepts

It uses Python libraries like **pygetwindow**, **webbrowser**, and **time** to control browser behavior safely and efficiently.

---

Key Features

* ✔ Automatically opens pages and conditionally closes a new window
* ✔ Detects browser windows by their titles
* ✔ Avoids sending global *Alt+F4* to unrelated apps
* ✔ Performs website switching without manual input
* ✔ Beginner-friendly automation project

---

Why This Project Was Created

This was built as a **first automation project** to understand:

* How to control desktop applications using Python
* How GUI automation works
* How to detect and manage active windows
* How to automate daily browser tasks

The project helped gain basic automation skills that can be expanded into larger RPA (Robotic Process Automation) workflows in the future.

---


## Safety and limitations

Use this script only with websites and desktop sessions you are authorized to automate. It uses configurable URLs and window title matching, so behavior can vary by operating system, browser, display scaling, and timing. Review and adapt the script before running it, and do not use it to bypass access controls or automate actions that require a person's approval.

## Installation and usage (Windows)

```powershell
pip install -r requirements.txt
python automation.py
python automation.py --first https://example.com --second https://example.org --title example --wait 5
```

The original defaults and delay are retained. Automatic closing is limited to a uniquely identified new matching Windows window. If the browser reuses an existing window, it stays open. The unsafe global Alt+F4 fallback is removed.

## Offline tests

Run `python -m unittest discover -s tests -v`. Tests use fake window objects; no browser is opened or closed. Real desktop behavior must be checked on Windows.

## Continuous verification

The included GitHub Actions workflow runs offline checks on pushes and pull requests. It does not test external targets or perform real password recovery.
