# Quick Start Guide - Continual RAG Agent

## 🚀 Quick Setup (Windows)

### Backend Setup
1. **Open PowerShell or Command Prompt**
2. **Navigate to Backend:**
   ```bash
   cd d:\agentic_ai\Backend
   ```

3. **Create virtual environment:**
   ```bash
   python -m venv .venv
   ```

4. **Activate virtual environment:**
   ```bash
   .venv\Scripts\activate
   ```

5. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

6. **Update `.env` with Groq API Key:**
   - Open `Backend/.env`
   - Replace `your_groq_api_key_here` with your actual API key from https://console.groq.com/

7. **Start Backend Server:**
   ```bash
   python main.py
   ```
   - Server runs on: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Frontend Setup
1. **Open another PowerShell/Command Prompt**
2. **Navigate to Frontend:**
   ```bash
   cd d:\agentic_ai\Frontend
   ```

3. **Install npm dependencies:**
   ```bash
   npm install
   ```

4. **Start Frontend Dev Server:**
   ```bash
   npm run dev
   ```
   - Frontend runs on: http://localhost:3000

## 📝 Environment Setup Checklist

- [ ] Groq API Key obtained (https://console.groq.com/keys)
- [ ] `.env` file updated with API key
- [ ] Backend venv created and activated
- [ ] Backend dependencies installed
- [ ] Frontend npm dependencies installed
- [ ] Backend server running (port 8000)
- [ ] Frontend server running (port 3000)

## 🧪 Testing the Setup

1. **Test Backend API:**
   - Open browser: http://localhost:8000/docs
   - Try the health check endpoint

2. **Test Frontend:**
   - Open browser: http://localhost:3000
   - Should see the RAG Agent dashboard

3. **Test Integration:**
   - On frontend, try submitting a credit analysis query
   - Should see processing and response

## 🐛 Troubleshooting

### Backend Issues
- **Python not found:** Ensure Python 3.10+ is installed
- **pip install fails:** Update pip: `python -m pip install --upgrade pip`
- **Module not found:** Ensure venv is activated

### Frontend Issues
- **npm not found:** Ensure Node.js 18+ is installed
- **Port 3000 busy:** Use different port in vite.config.js
- **API connection fails:** Ensure Backend is running

### Groq API Issues
- **API key error:** Verify key in .env is correct
- **Rate limited:** Check Groq console for limits

## 📚 API Endpoints

Once running, access these endpoints:

**Health Check:**
```
GET http://localhost:8000/api/health
```

**Credit Analysis:**
```
POST http://localhost:8000/api/analyze-credit
Content-Type: application/json

{
  "query": "Is customer eligible for 5M loan?",
  "customer_id": "CUST123"
}
```

**API Documentation:**
```
http://localhost:8000/docs
```

## 🎯 Next Steps

1. Read the main [README.md](../README.md) for architecture details
2. Explore [Backend README](../Backend/README.md) for API details
3. Check [Frontend README](../Frontend/README.md) for UI components
4. Review PPTX presentation for system architecture

## 💡 Tips

- Backend venv is in `.venv/` - always activate before running
- Frontend runs on Vite dev server - supports hot module replacement
- FAISS indexes are created in `data/` folder
- Logs are printed to console for debugging

## 📞 Support

For issues:
1. Check the troubleshooting section above
2. Review error messages in terminal/console
3. Verify environment variables are set correctly
4. Ensure ports 8000 and 3000 are not in use

Good luck! 🚀
