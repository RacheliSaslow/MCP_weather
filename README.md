# 🌤️ Weather AI MCP Project

<div align="center">

[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-1.27.0+-green.svg)](https://modelcontextprotocol.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)]()

**An advanced AI-powered weather intelligence system built with Model Context Protocol (MCP) and Google Gemini AI**

[📖 Documentation](#-documentation) • [🚀 Quick Start](#-quick-start) • [🏗️ Architecture](#️-architecture) • [🛠️ Development](#-development)

</div>

---

## 📋 Overview

**Weather AI MCP Project** is a sophisticated integration of AI capabilities with real-time weather data collection. It leverages the Model Context Protocol (MCP) to create a seamless communication layer between AI models and specialized weather services for both **Israel** and **USA**.

This project demonstrates:
- 🤖 Multi-tool AI orchestration with Google Gemini
- 🌐 Real-time weather data scraping and API integration
- 🏗️ Scalable MCP server architecture
- 🔐 Secure credential management with Netfree proxy support
- 📡 Async/await patterns for high-performance operations

---

## ✨ Features

### 🇮🇱 Israel Weather Services
- **Live Weather Forecasts** - Fetch real-time weather data from weather2day.co.il
- **City Search** - Interactive city selection and weather lookup
- **Automated Browser Automation** - Playwright-based web scraping with persistent browser state
- **Hebrew Language Support** - Full RTL language support

### 🇺🇸 USA Weather Services  
- **NWS API Integration** - Direct integration with National Weather Service API
- **State-based Alerts** - Get severe weather alerts by USA state code
- **Alert Formatting** - Structured alert information with severity levels and instructions
- **Real-time Updates** - Current conditions and forecasts via official government data

### 🤖 AI Capabilities
- **Gemini AI Integration** - Powered by Google Generative AI
- **Natural Language Processing** - Understand weather queries in natural language
- **Multi-tool Orchestration** - Seamlessly chain weather tools with AI reasoning
- **Async Processing** - Non-blocking operations for optimal performance

### 🔒 Security & Reliability
- **SSL Certificate Management** - Netfree compatibility layer
- **Error Handling** - Comprehensive exception handling and logging
- **Environment Configuration** - Secure API key management via `.env` files

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12 or higher
- pip or similar package manager
- Google Generative AI API key
- Internet connection

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd project-template
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # Or using the pyproject.toml:
   pip install -e .
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your Google API key
   GOOGLE_API_KEY=your_api_key_here
   ```

5. **Run the application**
   ```bash
   python host.py
   ```

---

## 🏗️ Architecture

### System Design

```
┌─────────────────────────────────────────────────────────┐
│                    Chat Host (host.py)                  │
│              Google Generative AI (Gemini)              │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
   ┌────▼──────────┐      ┌──────▼──────────┐
   │  MCP Client   │      │  MCP Client     │
   │  (weather_USA)│      │ (weather_Israel)│
   └────┬──────────┘      └──────┬──────────┘
        │                        │
   ┌────▼──────────┐      ┌──────▼──────────┐
   │   NWS API     │      │  Browser Engine │
   │ (USA Weather) │      │  (Web Scraping) │
   └───────────────┘      └─────────────────┘
```

### Component Overview

| Component | Purpose | Language |
|-----------|---------|----------|
| **host.py** | Main application orchestrator & AI chat interface | Python |
| **client.py** | MCP client for server communication | Python |
| **weather_USA.py** | MCP server for USA weather (NWS API) | Python |
| **weather_Israel.py** | MCP server for Israel weather (Web scraping) | Python |

---

## 💻 Usage

### Basic Example

```python
# The application will start an interactive session with Gemini AI
# You can ask natural language queries about weather

# Examples:
# - "What's the weather in Tel Aviv?"
# - "Get me weather alerts for California"
# - "Show me the forecast for New York"
```

### Running Individual Servers

```bash
# Run USA weather server standalone
python weather_USA.py

# Run Israel weather server standalone  
python weather_Israel.py
```

### MCP Tools Available

#### 🇺🇸 USA Weather Tools
- `get_alerts_in_USA(state: str)` - Fetch severe weather alerts for a US state
  - **Parameters:** state code (e.g., "CA", "NY", "TX")
  - **Returns:** Formatted alert information

#### 🇮🇱 Israel Weather Tools
- `open_weather_forecast_israel()` - Initialize browser and navigate to weather site
  - **Returns:** Status message confirming browser is ready
  
- `enter_weather_forecast_city_israel(city_name: str)` - Search for a city and get weather
  - **Parameters:** Hebrew city name (e.g., "תל אביב", "ירושלים")
  - **Returns:** Weather forecast data

---

## 📁 Project Structure

```
project-template/
├── README.md                      # This file
├── pyproject.toml                 # Project metadata and dependencies
├── .env.example                   # Environment variables template
├── host.py                        # Main orchestrator & AI chat host
├── client.py                      # MCP client implementation
├── weather_USA.py                 # USA weather MCP server
├── weather_Israel.py              # Israel weather MCP server
├── netfree-ca.crt                 # SSL certificate for Netfree proxy
└── requirements.txt               # Python dependencies (optional)
```

---

## 📦 Dependencies

### Core Dependencies
- **mcp** (≥1.27.0) - Model Context Protocol framework
- **google-generativeai** (≥0.8.0) - Google Gemini AI SDK
- **playwright** (≥1.44.0) - Browser automation for web scraping
- **python-dotenv** (≥1.2.2) - Environment variable management

### Optional Dependencies
- **httpx** - Async HTTP client (included in Playwright)

### Development
- Python 3.12+
- Virtual environment (venv/virtualenv)

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Google Generative AI Configuration
GOOGLE_API_KEY=your-api-key-here

# Optional: Proxy Configuration for Netfree
# HTTPS_PROXY=netfree-proxy:8080
# HTTP_PROXY=netfree-proxy:8080
```

### SSL Certificate

The project includes support for Netfree proxy with SSL certificate handling:
- `netfree-ca.crt` - Certificate file for Netfree authentication
- Automatic SSL context configuration in `host.py`

---

## 🔐 Security Considerations

1. **API Keys** - Never commit `.env` files with real API keys
2. **SSL Verification** - In production, consider enabling SSL verification
3. **Rate Limiting** - Implement rate limiting for external API calls
4. **Browser Automation** - Headful browser mode for testing, headless for production

---

## 🐛 Troubleshooting

### Issue: "GOOGLE_API_KEY not set"
**Solution:** Make sure `.env` file exists in the project root and contains your API key

### Issue: Netfree SSL Certificate Error
**Solution:** Ensure `netfree-ca.crt` exists in the project directory

### Issue: Browser won't open
**Solution:** Install Playwright browsers: `playwright install chromium`

### Issue: Timeout errors on weather requests
**Solution:** Check internet connection and Netfree proxy configuration

---

## 📚 Documentation

### Useful Resources
- [MCP Documentation](https://modelcontextprotocol.io/)
- [Google Generative AI API](https://ai.google.dev/)
- [Playwright Documentation](https://playwright.dev/python/)
- [NWS API Reference](https://www.weather.gov/documentation/services-web-api)

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup
```bash
# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black .
```

---

## 📝 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

---

## 👥 Authors

- Created as part of an advanced AI/MCP integration project
- Built with ❤️ for weather intelligence and AI orchestration

---

## 🙏 Acknowledgments

- Google Generative AI team for Gemini API
- Model Context Protocol community
- National Weather Service (USA)
- weather2day.co.il (Israel weather data)
- Playwright team for browser automation

---

<div align="center">

### 🌟 If you find this project helpful, please consider giving it a star!

Made with ☀️ and 🌧️ by the Weather AI team

</div>
