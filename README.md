# V.I.B.E. - Visual Instruction Builder Engine

> Transform your project ideas into optimized, platform-specific prompts for AI coding tools.

![V.I.B.E. Screenshot](static/images/screenshot.png)

## Features

- **9 Supported Platforms**: Bolt.new, v0.dev, Replit Agent, Lovable, Cursor, Windsurf, Google Antigravity, Firebase Studio, Alibaba Tongyi
- **Smart Prompt Generation**: Platform-specific optimizations and best practices
- **Beautiful UI**: Modern, responsive design with Tailwind CSS
- **Easy to Use**: Select platform, describe project, get optimized prompt

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the project**
   ```bash
   cd Vibe
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example file
   copy .env.example .env
   
   # Edit .env and add your keys (optional for mock mode)
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://localhost:5000
   ```

## Project Structure

```
Vibe/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
│
├── utils/
│   ├── platform_knowledge.py  # Platform data (9 platforms)
│   ├── openrouter_client.py   # API integration (mock mode enabled)
│   └── prompt_templates.py    # Prompt generation engine
│
└── templates/
    ├── base.html         # Base template with navigation
    ├── index.html        # Landing page
    ├── generate.html     # Main prompt generation page
    ├── 404.html          # Error page
    └── 500.html          # Error page
```

## How It Works

1. **Select Platform**: Choose from 9 supported AI coding platforms
2. **Describe Project**: Enter your project idea with optional details
3. **Generate**: V.I.B.E. creates an optimized prompt tailored to your platform
4. **Copy & Use**: Paste the prompt into your AI tool

## Using with OpenRouter API (Optional)

The app works in **mock mode** by default for testing. To enable real AI-powered generation:

1. Get an API key from [OpenRouter](https://openrouter.ai/)
2. Add it to your `.env` file:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```
3. In `utils/openrouter_client.py`, set:
   ```python
   USE_MOCK_API = False
   ```

## Customization

### Adding New Platforms

Edit `utils/platform_knowledge.py` to add new platforms:

```python
PLATFORMS["new_platform"] = {
    "id": "new_platform",
    "name": "New Platform",
    "description": "Description of the platform",
    "best_for": ["use case 1", "use case 2"],
    "recommended_stack": ["Tech1", "Tech2"],
    "limitations": ["limitation 1"],
    "best_practices": ["tip 1", "tip 2"],
    "icon": "fa-icon-name",
    "color": "#hexcolor"
}
```

### Modifying Prompt Templates

Edit `utils/prompt_templates.py` to customize the generated prompt structure.

## Tech Stack

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, Tailwind CSS (CDN), Vanilla JavaScript
- **API**: OpenRouter (optional, mock mode available)
- **Icons**: Font Awesome 6
- **Fonts**: Inter (Google Fonts)

## License

MIT License - feel free to use and modify for your projects!

---

Built with ❤️ by a first-year CS student learning full-stack development.
