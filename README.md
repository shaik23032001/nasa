# NASA MCP Server

This project is an MCP (Model Context Protocol) server that provides access to NASA APIs, such as Astronomy Picture of the Day (APOD) and Near-Earth Object Web Service (NeoWs), via a unified tool interface.

## Features
- Call NASA APIs using a single tool interface
- Easily extendable to support more NASA endpoints

## Requirements
- Python 3.13 or newer (recommended: latest stable Python 3.x)
- [uv](https://github.com/astral-sh/uv) or [pip](https://pip.pypa.io/en/stable/) for dependency management
- Internet connection (to access NASA APIs)

## Installation

1. **Clone the repository** (if not already):
   ```sh
   git clone <your-repo-url>
   cd nasa
   ```

2. **Install Python 3.13+**
   - Download from [python.org](https://www.python.org/downloads/) or use Homebrew:
     ```sh
     brew install python@3.13
     ```

3. **Create and activate a virtual environment**
   - On macOS / Linux:
     ```sh
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - On Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - On Windows (Command Prompt):
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate.bat
     ```

4. **Install dependencies**
   - Using `uv` (recommended for reproducibility):
     ```sh
     uv pip install -r pyproject.toml
     ```
   - Or using `pip`:
     ```sh
     pip install -r pyproject.toml
     ```

## Configuration

1. **Set your NASA API key** (optional, defaults to DEMO_KEY):
   - Get a free API key from https://api.nasa.gov/
   - Set the environment variable in your shell:
     ```sh
     export NASA_API_KEY=your_actual_api_key
     ```
   - You can add this line to your `~/.zshrc` or `~/.bash_profile` for persistence.

## Running the Server

```sh
python server.py
```

The server will start and expose tools for calling NASA APIs.

## Claude Desktop MCP Configuration

If you want Claude Desktop to launch and use this MCP server automatically on Windows:

1. Open File Explorer and go to `%APPDATA%\Claude\`
2. If the `Claude` folder does not exist, create it
3. Create a file named `claude_desktop_config.json`
4. Add the following JSON content:

```json
{
  "mcpServers": {
    "nasa": {
      "command": "C:\\Users\\perwe\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
      "args": [
        "C:\\Users\\perwe\\OneDrive\\Desktop\\nasa\\server.py"
      ]
    }
  }
}
```

5. Save the file and restart Claude Desktop.

If you want to use a real NASA API key instead of the default `DEMO_KEY`, add an `env` section:

```json
{
  "mcpServers": {
    "nasa": {
      "command": "python",
      "args": ["server.py"],
      "cwd": "c:\\Users\\perwe\\OneDrive\\Desktop\\nasa",
      "env": {
        "NASA_API_KEY": "your_actual_api_key_here"
      }
    }
  }
}
```

## Usage
- Use the `call_nasa_api` tool with the API name (e.g., `apod`, `neo_feed`) and parameters as needed.
- Example (APOD):
  ```python
  await call_nasa_api("apod", {"date": "2025-09-15"})
  ```

## Extending
- Add more NASA endpoints to the `NASA_ENDPOINTS` dictionary in `server.py`.
- Implement new tools as async functions decorated with `@mcp.tool()`.

## Troubleshooting
- Ensure your Python version is >= 3.13 (`python3 --version`)
- If you see missing package errors, re-run the install step.
- For API errors, check your NASA API key and internet connection.

## License
MIT
