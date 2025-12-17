\# Telegram Advertisement Scheduler Bot



This bot is an automatic advertisement sender for Telegram groups. It uses Python and the `python-telegram-bot` library (v20+). The bot sends sequential advertisements to a specified Telegram group every 1 hour, managed exclusively by the admin.



\## Features

\- Send advertisements to a predefined group every 1 hour.

\- Advertisements support both plain text and images with captions.

\- Sequential advertisement rotation with memory even after restart.

\- Admin-only commands for managing advertisements.

\- SQLite-backed database for storing and retrieving data.

\- Easy-to-configure environment variables for secure and flexible deployment.



\## Commands

\- `/start`: Display welcome message and help for admins.

\- `/add`: Start a conversation to add a new advertisement (text or image).

\- `/list`: List all stored advertisements with their IDs.

\- `/delete <id>`: Delete a specific advertisement by its ID.

\- `/pause`: Pause the scheduled sending of advertisements.

\- `/resume`: Resume the scheduled sending of advertisements.



\## Technologies Used

\- `python-telegram-bot` (async/await syntax)

\- `sqlite3`

\- `JobQueue` or `APScheduler` for scheduling periodic tasks



\## Installation

1\. Clone the repository:

&nbsp;   ```bash

&nbsp;   git clone https://github.com/your-username/telegram-ad-scheduler-bot.git

&nbsp;   cd telegram-ad-scheduler-bot

&nbsp;   ```



2\. Create a Python virtual environment and activate it:

&nbsp;   ```bash

&nbsp;   python3 -m venv venv

&nbsp;   source venv/bin/activate

&nbsp;   ```



3\. Install required packages:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



4\. Set up environment variables. Create a `.env` file and add:

&nbsp;   ```

&nbsp;   BOT\_TOKEN=your-telegram-bot-token

&nbsp;   ADMIN\_ID=your-admin-id

&nbsp;   GROUP\_ID=your-group-id

&nbsp;   ```



5\. Initialize the SQLite database:

&nbsp;   ```bash

&nbsp;   python3 -c "from database import init\_db; init\_db()"

&nbsp;   ```



6\. Run the bot:

&nbsp;   ```bash

&nbsp;   python main.py

&nbsp;   ```



\## Deployment

This bot is deployment-ready for platforms like VPS, Render, or Railway. Ensure that you configure your `.env` properly and provide persistence for the database file (`advertisements.db`).



\## Security

\- Only the admin (`ADMIN\_ID`) can issue management commands.

\- Messages are restricted to the predefined group (`GROUP\_ID`).

\- Environment variables ensure safe handling of sensitive data.



\## Database Design

The bot uses two tables in SQLite:

\- `ads`:

&nbsp; - Stores advertisements (text and images with captions).

\- `state`:

&nbsp; - Tracks the last sent advertisement and maintains state between bot restarts.

&nbsp; 

\## File Structure

```

├── main.py                # Entry point of the bot

├── database.py            # SQLite connections and operations

├── scheduler.py           # Job scheduling logic

├── admin\_handlers.py      # Admin command handlers

├── requirements.txt       # Python dependencies

├── README.md              # Project documentation

└── advertisements.db      # SQLite database (auto-created on first run)

```



\## Contributing

Contributions are welcome! Please create a pull request or raise an issue if you find any bugs or have suggestions for improvement.



\## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

