# Personal Dashboard Local

A modern, fully offline personal dashboard built with Python (FastAPI) backend and vanilla HTML/CSS/JS frontend. Features notes, to-do lists, system monitoring, daily quotes, and multiple themes.

## Features

- **Notes Widget**: Create, edit, and delete notes with timestamps
- **To-Do List**: Add tasks, mark as complete, filter by status, delete tasks
- **System Monitor**: Real-time CPU, RAM, and disk usage with visual bars
- **Daily Quotes**: Random inspirational quotes cached daily in localStorage
- **Themes**: Switch between light, dark, and neon purple themes
- **Responsive Design**: Works on desktop and mobile devices
- **Offline First**: No external dependencies, runs completely offline

## Tech Stack

- **Backend**: Python 3.10+, FastAPI, psutil
- **Frontend**: HTML5, CSS3 (with CSS variables), JavaScript (ES6+)
- **Data Storage**: Local JSON files
- **Styling**: Modern card-based layout with smooth animations

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Eternal0404/personal-dashboard-local.git
   cd personal-dashboard-local
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the backend server**:
   ```bash
   python backend/app.py
   ```
   The API will be available at `http://127.0.0.1:8000`

4. **Open the frontend**:
   Open `frontend/index.html` in your web browser. The dashboard will connect to the backend automatically.

## Usage

- **Navigation**: Use the tabs to switch between widgets
- **Notes**: Add new notes with title and content, edit or delete existing ones
- **To-Dos**: Add tasks, click to mark complete/incomplete, filter by status
- **Monitor**: View real-time system stats (updates every 2 seconds)
- **Quotes**: See a new random quote each day
- **Themes**: Click the theme toggle button to cycle through themes

## Offline Mode

This application is designed to run completely offline:
- No internet connection required
- All data stored locally in JSON files
- Quotes are cached in browser localStorage
- System monitoring uses local system calls

## Optional Weather Feature

The weather widget is included but disabled by default for offline operation. To enable:
1. Obtain an OpenWeatherMap API key
2. Set `API_KEY` in `backend/routes/weather.py`
3. Ensure internet connectivity

## Project Structure

```
personal-dashboard-local/
├── backend/
│   ├── app.py                 # FastAPI application
│   ├── routes/
│   │   ├── notes.py           # Notes API endpoints
│   │   ├── todos.py           # To-do list API endpoints
│   │   ├── monitor.py         # System monitor API
│   │   ├── quotes.py          # Quotes API
│   │   └── weather.py         # Weather API (optional)
│   └── utils/
│       ├── file_manager.py    # JSON file operations
│       └── validators.py      # Input validation
├── frontend/
│   ├── index.html             # Main HTML page
│   ├── css/
│   │   └── style.css          # Styles with theme variables
│   └── js/
│       ├── main.js            # Tab navigation and initialization
│       ├── notes.js           # Notes widget logic
│       ├── todos.js           # To-do list widget logic
│       ├── monitor.js         # System monitor updates
│       ├── quotes.js          # Daily quotes handling
│       └── theme.js           # Theme switching
├── data/
│   ├── notes.json             # Notes data
│   ├── todos.json             # To-do list data
│   ├── quotes.json            # Quotes collection
│   └── settings.json          # User settings
├── tests/                     # Test files
├── README.md                  # This file
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore rules
└── LICENSE                    # MIT License
```

## API Endpoints

- `GET /notes` - List all notes
- `POST /notes/add` - Add a new note
- `PUT /notes/edit` - Edit an existing note
- `DELETE /notes/delete/{id}` - Delete a note
- `GET /todos?filter=all|pending|completed` - List todos with filter
- `POST /todos/add` - Add a new todo
- `PATCH /todos/complete/{id}` - Toggle todo completion
- `DELETE /todos/delete/{id}` - Delete a todo
- `GET /system` - Get system stats
- `GET /quotes/random` - Get random quote
- `GET /weather/{city}` - Get weather (requires API key)

## Development

- Backend runs on `localhost:8000`
- Frontend is static HTML/CSS/JS
- Data persists in `/data` folder
- No database required

## License

MIT License - see LICENSE file for details