# Virtual Agent - Personal Assistant

A Python-based virtual assistant that translates natural language instructions into executable bash commands using Google's Gemini AI.

## Features

- 🤖 Natural language command interpretation
- 🌐 Web dashboard for easy interaction
- 📊 Execution logging and history
- 🔒 Safe command execution with timeout protection
- 📱 Termux support for Android devices

## Quick Start

### Desktop/Server Installation

1. Clone the repository:
```bash
git clone https://github.com/Joy123123123/my-personal-assistant-.git
cd my-personal-assistant-
```

2. Run the setup script:
```bash
bash setup.sh
```

3. Configure your API key:
   - Copy `.env.example` to `.env`
   - Add your Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

4. Run the agent:
```bash
# Command line mode
python agent.py "list files in the current directory"

# Web dashboard mode
python app.py
```

### Termux Installation (Android/Vivo Y20G)

For detailed Termux setup instructions specific to Vivo Y20G and other Android devices, see:
**[TERMUX_SETUP_VIVO_Y20G.md](TERMUX_SETUP_VIVO_Y20G.md)**

Quick steps:
```bash
# Install dependencies
pkg update && pkg upgrade
pkg install python git

# Clone and setup
git clone https://github.com/Joy123123123/my-personal-assistant-.git
cd my-personal-assistant-
bash setup.sh
```

## Requirements

- Python 3.9+
- Google Gemini API key
- Internet connection

## Usage

### Command Line Interface

```bash
python agent.py "your natural language command here"
```

Example:
```bash
python agent.py "show me the current date and time"
```

### Web Dashboard

1. Start the server:
```bash
python app.py
```

2. Open your browser to `http://localhost:5000`

3. Enter natural language commands in the web interface

## Project Structure

```
my-personal-assistant-/
├── agent.py              # Core agent logic
├── app.py               # Flask web application
├── setup.sh             # Setup script with Termux support
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── templates/
│   └── index.html       # Web dashboard UI
├── README.md            # This file
└── TERMUX_SETUP_VIVO_Y20G.md  # Termux setup guide
```

## Security Notes

- Commands are executed with the same permissions as the running user
- Use caution when executing commands from untrusted sources
- The agent includes timeout protection (30 seconds default)
- Review generated commands before execution when possible

## Troubleshooting

### Common Issues

**"GEMINI_API_KEY is not set"**
- Ensure `.env` file exists and contains your API key

**"Python 3 not found"**
- Install Python 3.9 or higher
- In Termux: `pkg install python`

**Termux-specific issues**
- See [TERMUX_SETUP_VIVO_Y20G.md](TERMUX_SETUP_VIVO_Y20G.md) for detailed troubleshooting

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is open source and available under the MIT License.