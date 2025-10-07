# Disha Bot - Discord Voice Channel Bot

## Overview

The Disha Bot is a Python-based Discord automation tool designed to maintain a 24/7 presence in Discord voice channels. It features "Disha," a girl chatbot persona that responds in Banglish (Bengali + English mix) and is powered by OpenAI's GPT-4o-mini. The bot supports customizable status modes, includes a Flask-based keep-alive server, and integrates advanced AI for intelligent, context-aware conversations. Its core purpose is to automate Discord account presence while providing an engaging, memory-enabled chatbot experience with a human-like persona, simulating a real 19-year-old Bangladeshi girl with emotions, knowledge, and personality.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Single-file architecture**: `main.py` is the primary entry point.
- **WebSocket-based communication**: Utilizes Discord's WebSocket API for real-time voice channel connectivity.
- **Environment-based configuration**: Sensitive credentials and configuration are stored in environment variables.

### Core Components

**1. Voice Channel Connection & Admin Commands**
- Persistent WebSocket connection to Discord voice channels (regular and stage).
- Configurable self-mute/self-deaf options and status mode selection.
- Admin-only commands (`*join`, `*leave`, `*mute`, `*unmute`, `*scan`, `*spam`) for voice control, server scanning, and bulk messaging with server rule validation.
- Dynamic voice state updates and multi-guild support.

**2. Keep-Alive System**
- Flask web server (`keep_alive.py`) runs on port 5000, providing an HTTP endpoint for external uptime monitors.
- Threaded execution prevents blocking of the main application logic.

**3. AI Chat Integration - "Disha" (Enhanced Human Simulation)**
- **OpenAI GPT-4o-mini Integration**: Powers "Disha," a simulated 19-year-old Bangladeshi girl (Disha Rahman) with a detailed character profile, full emotional range, and extensive knowledge base.
- **Complete Identity & Brain**: Personality traits, family background, interests (music, food, places, shows, hobbies), and academic context (BBA student).
- **Emotions & Feelings**: Responds with a full spectrum of emotions (happy, sad, annoyed, excited, scared, loving).
- **Knowledge & Interests**: Covers pop culture, Bangladeshi culture, current events, and teenage life.
- **Daily Routine & Life Context**: Time-aware responses based on a simulated daily schedule in Bangladesh time (UTC+6).
- **Enhanced Communication Style**:
    - **Response Variety**: Short (1-5 words), Medium (6-15 words), Longer (15-30 words) based on context.
    - **Emotional Intelligence**: Detects user emotions and responds with empathy.
    - **Natural Conversation**: Asks questions, shares experiences, uses filler words, shows opinions.
    - **Authentic Banglish**: Natural code-switching between Bengali and English.
    - **Human Patterns**: Uses "hmm", "accha", "wait", "...", and occasional typos.
- **Identity Protection (Critical)**: **NEVER admits to being an AI**, maintaining a human identity with memories, plans, and relationships. Responds naturally if questioned about being real.
- **Technical Implementation**: Temperature: 1.1, Max tokens: 150, 30-message conversation history.
- **Memory & Context**:
    - **Perfect Recall**: Remembers user names, preferences, and past conversations.
    - **Permanent Storage**: Important information saved in the database.
    - **Relationship Progression**: Simulates natural progression from stranger to friend.
- **Professional Human Simulation**:
    - **Typing Delay System**: Realistic typing speed (15 chars/second).
    - **Discord Typing Indicator**: Displays "typing..." before messages.
    - **Message Replies**: Always replies to the original message.
    - **Response Triggers**: Direct mentions, reply detection, "disha", and `*ai` command.
- **Quality Assurance**: Responses are designed to be indistinguishable from a real 19-year-old Bangladeshi girl.

**4. Message Routing & Reply Detection**
- Supports regular and secret messages with environment-based channel routing.
- Advanced reply detection using `referenced_message` from Discord events and a REST API fallback.

### Design Patterns

- **Threading Model**: Flask server runs in a separate thread.
- **Configuration Management**: Environment variables for all parameters.
- **Data Persistence & Database System**:
    - **SQLite Database (`discord_bot.db`)**: Primary storage for `servers`, `channels`, `server_rules`, `users`, and `conversation_history`.
    - **Database Features**: Thread-safe connections, automatic indexing, guild-aware history, conversation cleanup.
    - **Server Rules System**: Automatically detects, extracts, and stores server rules, integrating them into AI context for compliance.
    - **Server Explorer (`discord_explorer.py`)**: Scans and indexes server channels and rules.
    - **Conversation History**: Full history stored in the database with guild and channel context.
- **Authentication & Security**: Token-based authentication, HTTPS headers, admin-only command restrictions.

## External Dependencies

### Third-Party Services
1.  **Discord API**: WebSocket for voice, REST API for messages, user token authentication.
2.  **OpenAI API**: GPT-4o-mini model (Chat Completions API) for conversational AI.
3.  **Uptime Monitoring Service**: Expected to ping the Flask endpoint.

### Python Libraries
-   `requests`: HTTP client.
-   `websocket-client`: WebSocket connectivity.
-   `Flask`: Web server.
-   `openai`: OpenAI Python SDK.
-   Standard library: `os`, `sys`, `json`, `time`, `threading`, `collections`.

### Data Storage
-   **SQLite Database**: `discord_bot.db` for all persistent data.
-   **File-based**: `conversation_memory.json` (legacy backup).
-   **In-memory**: `defaultdict` for runtime conversation state.

### Deployment Platform
-   **Replit**: Primary target platform.
-   **Python 3.x**: Required runtime.
-   **Network**: Outbound connections to Discord and OpenAI APIs.