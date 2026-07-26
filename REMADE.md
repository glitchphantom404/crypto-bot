# 🚀 Telegram Crypto Alert Bot

A modern Telegram bot built with **Python** and **aiogram 3.x** for monitoring cryptocurrency prices, creating price alerts, managing favorites, and receiving real-time notifications.

---

## ✨ Features

- 📈 Live cryptocurrency prices
- 🔔 Custom price alerts
- ⭐ Favorite coins
- 🔍 Coin search
- 🤖 AI-powered market analysis
- 🌍 Multilanguage support (English / Armenian / Russian)
- 💾 SQLite database
- ⚡ CoinGecko API integration
- 💹 Binance API integration

---

## 📂 Project Structure

```
crypto-bot/
│
├── main.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
├── crypto_bot.db
│
├── bot/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── states.py
│   ├── texts.py
│   │
│   ├── handlers/
│   ├── keyboards/
│   ├── services/
│   ├── middlewares/
│   ├── filters/
│   ├── utils/
│   └── locales/
│
├── logs/
└── assets/
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/crypto-bot.git
cd crypto-bot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
COINGECKO_API_KEY=
BINANCE_API_KEY=
ADMIN_ID=123456789
```

Replace:

- `YOUR_TELEGRAM_BOT_TOKEN` → your Telegram Bot Token.
- `ADMIN_ID` → your Telegram User ID.

---

## ▶️ Run the Bot

```bash
python main.py
```

---

## 🛠 Technologies

- Python 3.13
- aiogram 3.x
- SQLite
- aiohttp
- python-dotenv
- CoinGecko API
- Binance API

---

## 🌍 Supported Languages

- 🇬🇧 English
- 🇦🇲 Armenian
- 🇷🇺 Russian

---

## 📌 Requirements

- Python 3.13+
- Internet connection
- Telegram Bot Token
- CoinGecko API (optional)
- Binance API (optional)

---

## 👨‍💻 Author

Developed by **Suren**.

---

## 📄 License

This project is licensed under the MIT License.