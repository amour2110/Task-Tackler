# Task Tackler - Streamlit App

This is a Streamlit version of your Task Tackler HTML application. The app preserves the original design, layout, and functionality while providing a modern Streamlit interface.

## Features

- **Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **AI Smart Calendar**: Interactive calendar with today's schedule
- **Focus Timer**: Pomodoro-style timer for focused study sessions
- **Motivation Zone**: Daily quotes, streak tracking, and achievement stats

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation & Setup

### Step 1: Install Python Dependencies

1. Open your terminal/command prompt
2. Navigate to your project directory:
   ```bash
   cd "C:\Users\USER\OneDrive\Documents\Task Tackler"
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Step 2: Run the Streamlit App

1. In the same directory, run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

2. Your default web browser should automatically open to `http://localhost:8501`

3. If it doesn't open automatically, copy and paste the URL from the terminal output

## How to Use

### Navigation
- Use the **sidebar** on the left to navigate between different sections
- The sidebar includes:
  - Navigation dropdown to switch between Dashboard, Calendar, Timer, and Motivation
  - Current streak display
  - User profile information

### Features
- **Dashboard**: View your study progress, upcoming deadlines, and weekly study hours
- **AI Smart Calendar**: Navigate through months and view your daily schedule
- **Focus Timer**: Start, pause, and reset your study timer
- **Motivation Zone**: Get daily motivation and track your achievements

### Original Functionality Preserved
- All CSS styling and animations are preserved
- JavaScript functionality works exactly as in the original HTML
- Mobile responsiveness is maintained
- Interactive elements (timers, calendars, dropdowns) work perfectly

## File Structure

```
Task Tackler/
├── main.py              # Main Streamlit application
├── TaskTackler.html     # Your original HTML file
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Troubleshooting

### If the app doesn't start:
1. Make sure you're in the correct directory
2. Check that Python is installed: `python --version`
3. Verify pip is working: `pip --version`
4. Try installing dependencies again: `pip install -r requirements.txt`

### If the HTML doesn't display properly:
1. Make sure `TaskTackler.html` is in the same directory as `main.py`
2. Check that the HTML file is not corrupted
3. Try refreshing the browser page

### If you get permission errors:
1. Make sure you have write permissions in the directory
2. Try running the terminal as administrator (Windows) or with sudo (Mac/Linux)

## Stopping the App

To stop the Streamlit app:
1. Go back to your terminal/command prompt
2. Press `Ctrl + C` (Windows/Linux) or `Cmd + C` (Mac)
3. Confirm by pressing `Y` when prompted

## Customization

The app loads your original HTML file exactly as it is. To make changes:
1. Edit `TaskTackler.html` directly
2. Save the file
3. Refresh the Streamlit app in your browser
4. The changes will be reflected immediately

## Support

If you encounter any issues:
1. Check that all files are in the correct directory
2. Verify Python and pip are properly installed
3. Make sure you have an active internet connection for package installation
4. Try running `streamlit --version` to verify Streamlit is installed correctly
