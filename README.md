# Pixela Habit Tracker

## Description
A Python script that integrates with the Pixela API to track daily habits. Similar to a GitHub commit graph, this application posts your daily progress (e.g., hours spent coding) and visualizes it online.

## Features
- API integration using advanced HTTP methods (POST, PUT, DELETE).
- Secure authentication via request headers.
- Dynamically generates the current date for real-time habit tracking.
- Modular code easily adaptable for different habits.

## Technologies
- Python 3.x
- 
equests for RESTful API communication.
- datetime for time management.


## Installation
1. Clone the repository:
   `ash
   git clone https://github.com/yourusername/habit-tracker.git
   cd habit-tracker
   `
2. Install dependencies:
   `ash
   pip install -r requirements.txt
   `
3. Open main.py and replace the placeholder variables (YOUR_PIXELA_TOKEN_HERE, YOUR_PIXELA_USERNAME_HERE, YOUR_GRAPH_ID_HERE) with your actual Pixela credentials.

## Usage
Run the script daily to update your habit graph:
`ash
python main.py
`

## Project Structure
- main.py: The core API interaction script.
- .env: Environment variables configuration.

## Requirements
- Python 3.9+

## Future Improvements
- Create a CLI interface to accept habit intensity values dynamically.
- Add a GUI for easier daily interactions.
- Implement a cron job or scheduled task for automatic reminders.

## License
This project is licensed under the MIT License.