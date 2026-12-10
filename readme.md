# 🤖 Instagram AI Chat Automation

An AI-powered Instagram DM automation system built with **FastAPI, Groq AI, and the Meta Instagram Messaging API**.

The project aims to automatically receive Instagram direct messages, understand user queries using an AI model, and generate natural, conversational replies without manual intervention.

## 🚀 Project Overview

Instagram AI Chat Automation connects an Instagram Professional account with an AI-powered backend.

Whenever someone sends a direct message to the connected Instagram account:

1. Instagram sends a webhook event to the backend.
2. FastAPI receives and processes the incoming message.
3. The message is passed to Groq AI.
4. Groq generates a context-aware response.
5. The backend sends the AI-generated reply through the Instagram Messaging API.

## ✨ Features

- **Instagram DM Integration:** Receive messages through Meta Webhooks.
- **AI-Powered Replies:** Generate conversational responses using Groq.
- **FastAPI Backend:** Asynchronous API architecture.
- **Webhook Integration:** Handle incoming Instagram messaging events.
- **Automated Responses:** Send AI-generated replies through the Instagram Graph API.
- **Environment-Based Configuration:** Securely manage API keys and tokens.
- **Public Webhook Deployment:** Expose the local backend using ngrok during development.
- **Error Handling:** Handle webhook and Instagram API errors.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend API framework |
| Groq API | AI response generation |
| OpenAI-compatible Groq SDK | LLM integration |
| Meta Instagram Messaging API | Instagram DM integration |
| Meta Webhooks | Incoming message events |
| HTTPX | Asynchronous HTTP requests |
| Render | Public webhook URL |
| Python-dotenv | Environment configuration |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Instagram User] -->|Sends DM| B[Instagram Messaging API]
    B -->|Webhook Event| C[Meta Webhooks]
    C -->|HTTPS POST| D[FastAPI Backend]
    D --> E[Message Processing]
    E --> F[Groq AI]
    F -->|Generated Reply| G[Instagram Service]
    G -->|Send Message API| B
    B --> H[Instagram User Receives Reply]
```

## 📂 Project Structure

```text
chat-automation/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   │
│   │   ├── routes/
│   │   │   └── webhook.py
│   │   │
│   │   └── services/
│   │       ├── ai_service.py
│   │       └── instagram_service.py
│   │
│   ├── .env
│   ├── .env.example
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

*Note: Adjust the structure if your actual project contains additional files or folders.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/instagram-chat-automation.git

cd instagram-chat-automation/backend
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

INSTAGRAM_USER_ID=your_instagram_user_id
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token

GRAPH_API_VERSION=v27.0

WEBHOOK_VERIFY_TOKEN=your_custom_verify_token
```

**Important:** Never commit your `.env` file or expose your API keys and access tokens.

### 5. Run the FastAPI Server

```bash
uvicorn app.main:app --reload --port 8000
```

Backend runs locally at:

```text
http://127.0.0.1:8000
```

### 6. Expose the Backend Using ngrok

```bash
ngrok http 8000
```

Copy the HTTPS forwarding URL and configure it in your Meta Developer Dashboard.

Example:

```text
https://your-ngrok-url.ngrok-free.app/webhook
```

## 🔗 Meta Developer Configuration

To integrate Instagram messaging:

1. Create an application in the [Meta Developer Dashboard](https://developers.facebook.com/).
2. Configure the Instagram Messaging API.
3. Connect your Instagram Professional account.
4. Configure the webhook callback URL.
5. Set your webhook verification token.
6. Subscribe to the `messages` webhook field.
7. Configure the required permissions and account-level webhook subscription.
8. Generate an appropriate access token.

Required permissions depend on the Instagram API login configuration. For the Facebook Login setup used in this project, relevant permissions include:

- `instagram_basic`
- `instagram_manage_messages`
- `pages_manage_metadata`

## 🧪 Testing

### Test the Webhook Locally

```powershell
$body = @{
    object = "instagram"
    entry = @(
        @{
            messaging = @(
                @{
                    sender = @{ id = "TEST_USER_123" }
                    message = @{ text = "Hello from test" }
                }
            )
        }
    )
} | ConvertTo-Json -Depth 10

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/webhook" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

Expected response:

```json
{
    "status": "EVENT_RECEIVED"
}
```

**Note:** This is a simulated webhook test. `TEST_USER_123` is not a real Instagram recipient ID, so the test should not be used to verify actual Instagram message sending.

## 🔒 Security Considerations

- Store sensitive credentials in environment variables.
- Never expose access tokens or API keys in GitHub.
- Validate incoming webhook signatures.
- Implement duplicate-event detection.
- Add rate limiting and request validation.
- Handle API failures and retries safely.
- Protect webhook and backend endpoints.

## 🚧 Current Development Status

| Component | Status |
|---|---|
| FastAPI backend | Implemented |
| Groq AI integration | Tested |
| Instagram API connection | Tested |
| Webhook verification | Configured |
| Local webhook endpoint | Tested |
| Public ngrok endpoint | Tested |
| Meta messages field subscription | Configured |
| Instagram tester invitation | Accepted |
| Real Instagram DM delivery | Under investigation |
| End-to-end automated reply | In progress |

## 🔮 Future Improvements

- MongoDB integration for conversation history.
- Context-aware AI responses.
- Custom AI personality and response instructions.
- User-specific conversation memory.
- Admin dashboard for monitoring conversations.
- Message analytics and reporting.
- Background processing with Celery and Redis.
- Production deployment with scalable infrastructure.

## 👨‍💻 Author

**Subhadip Bar**

- GitHub: [@ytsubhadip](https://github.com/ytsubhadip)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, FastAPI, Groq AI, and Meta Instagram API.**