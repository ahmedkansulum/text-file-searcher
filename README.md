# Text File Searcher

Text File Searcher is a small desktop utility for searching through .txt files in a folder (and its subfolders), viewing where matches are located, and editing files directly in a built-in editor.

It is built with Python and Tkinter and designed to be simple, fast, and easy to use.

------------------------------------------------------------
## Features

Search in .txt files
- Scans a selected folder and all its subfolders.
- Looks for a user-defined search string inside every .txt file.
- Supports multiple encodings (UTF-8 and Latin-1) for safer reading.

Quick file access
- First double-click on a result: opens the file’s location in Windows File Explorer with the file selected.
- Second double-click on the same result: opens the file in the built-in text editor.

Built-in text editor
- Displays the full file content.
- Highlights all occurrences of the search string in yellow.
- Automatically saves changes back to the original file when you close the editor window, using the originally detected encoding.

Export and clipboard tools
- Save Results button exports the list of matching file names to a .txt file.
- Right-click context menu on the results list allows you to:
  - Copy selected file name.
  - Copy multiple selected file names.
  - Copy all results.

Themed user interface with accent colors
- Cleaner, modern UI using ttk styles.
- Light theme with a configurable accent color:
  - Blue
  - Green
  - Purple

About and help windows
- Help -> Build Details shows version, build number, build date, and author.
- About -> How to Use opens a themed window explaining how to use the app.
- About -> App Summary opens a themed window describing what the app does internally.
- These windows are custom Tkinter windows, so they follow the app theme and do not trigger the default system beep.

------------------------------------------------------------
## Requirements

- Python 3.8 or higher
- Tkinter (usually included with standard Python installations)
- Operating system:
  - The app itself is mostly cross-platform.
  - The highlight in File Explorer feature (first double-click) is Windows-only, because it uses the explorer command.

Install dependencies using:

```bash
pip install -r requirements.txt
```

Note: This project currently uses only standard library modules (os, subprocess, tkinter, datetime), so requirements.txt is mostly informational.

------------------------------------------------------------
## Installation

1. Clone the repository

```bash
git clone https://github.com/ahmedkansulum/text-file-searcher.git
cd text-file-searcher
```

2. Optional but recommended: create and activate a virtual environment

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the application

```bash
python text_file_searcher.py
```

------------------------------------------------------------
## How to Use

1. Select a folder
   - Click Browse.
   - Choose a folder that contains .txt files. The app will also search all subfolders.

2. Enter your search text
   - Type the text you want to find in the Search String box.

3. Start the search
   - Click Search.
   - The app scans all .txt files and lists those that contain your search string.

4. Work with results
   - First double-click on a result:
     - Opens Windows File Explorer with that file selected.
   - Second double-click on the same result:
     - Opens the file in the built-in editor.
   - In the editor:
     - All occurrences of your search string are highlighted in yellow.
     - You can edit the text as needed.
     - Close the editor window to save changes.

5. Save or copy results
   - Click Save Results to export the list of matching file names to a .txt file.
   - Right-click the results list to:
     - Copy the selected file name.
     - Copy multiple selected file names.
     - Copy all results.

------------------------------------------------------------
## Menus and Theming

Theme -> Accent Color
- Blue
- Green
- Purple

This changes the accent color used in:
- Selection color in the results list.
- Borders and highlights in some UI elements.
- Caret (insertion cursor) color in the editor.

Help -> Build Details
- Shows metadata such as:
  - Version
  - Build number
  - Build date
  - Author

About -> How to Use
- Opens a themed window with step-by-step usage instructions.
- No system beep, as this is a custom Tkinter window.

About -> App Summary
- Opens a themed window explaining how the app works internally, including:
  - Folder scanning.
  - Encoding handling.
  - Search logic.
  - Editor behavior.

------------------------------------------------------------
## Known Limitations

- Only .txt files are scanned.
- File content is read using UTF-8 and Latin-1 fallbacks. Files encoded with other encodings may not load correctly.
- The highlight in File Explorer feature is implemented using the Windows explorer command, so it is not available on other operating systems.

------------------------------------------------------------
## Roadmap and Future Ideas

Some potential future enhancements:

- Allow configuration of file extensions to scan (for example .log, .md).
- Support more encodings and add automatic encoding detection.
- Add a dark mode toggle.
- Add search history and saved search presets.
- Package the app as a standalone executable for Windows.

------------------------------------------------------------
## Contributing

Suggestions and improvements are welcome.

If you find a bug or have an idea for improvement:
1. Open an issue describing the problem or feature request.
2. Optionally, fork the repository and submit a pull request with your proposed changes.

------------------------------------------------------------
## License

MIT License


Copyright (c) 2025 ahmedkansulum

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
