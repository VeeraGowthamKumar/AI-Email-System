# 🛠️ Troubleshooting Guide

## 🚨 Common Issues & Solutions

### Backend Server Won't Start

**Problem**: `ModuleNotFoundError: No module named 'app'`

**Solution**:
```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Problem**: `No connection could be made because the target machine actively refused it`

**Solution**:
1. Ensure you're in the `backend` directory
2. Install dependencies: `pip install -r requirements.txt`
3. Start server: `python start_backend.py`

### Frontend Server Issues

**Problem**: `npm error code ENOENT`

**Solution**:
```bash
cd frontend
npm install
npm run dev
```

**Problem**: Website shows "0" for all metrics

**Solution**:
1. Check if backend is running on port 8000
2. Frontend automatically falls back to static data
3. Refresh the page

### API Connection Problems

**Problem**: Frontend can't connect to backend

**Solution**:
1. Verify backend is running: `http://localhost:8000/health`
2. Check CORS settings in backend
3. Frontend will use static data as fallback

### Data Not Loading

**Problem**: Emails or drafts not showing

**Solution**:
1. Check browser console for errors
2. Verify `frontend/public/data.json` exists
3. Refresh the page

### Graph Not Displaying

**Problem**: Charts showing empty or missing data

**Solution**:
1. Check if analytics data is loaded
2. Verify chart data generation
3. Ensure minimum values for visibility

## 🔧 Development Issues

### Python Dependencies

**Problem**: Missing packages

**Solution**:
```bash
cd backend
pip install -r requirements.txt
```

### Node.js Dependencies

**Problem**: npm install fails

**Solution**:
```bash
cd frontend
npm install --force
```

### Database Issues

**Problem**: Database not initialized

**Solution**:
```bash
cd backend
python -c "from app.init_db import init_db; init_db()"
```

## 🚀 Performance Issues

### Slow Loading

**Problem**: Website loads slowly

**Solution**:
1. Check network connection
2. Clear browser cache
3. Restart servers

### Memory Issues

**Problem**: High memory usage

**Solution**:
1. Restart backend server
2. Clear browser cache
3. Check for memory leaks

## 🔍 Debugging Tips

### Backend Debugging
```bash
# Check server logs
python start_backend.py

# Test API endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/emails/
```

### Frontend Debugging
```bash
# Check browser console
F12 -> Console tab

# Check network requests
F12 -> Network tab
```

### Database Debugging
```bash
cd backend
python -c "
from app.db import SessionLocal
from app.models import Email
db = SessionLocal()
emails = db.query(Email).all()
print(f'Total emails: {len(emails)}')
db.close()
"
```

## 📱 Browser Issues

### Chrome/Firefox Issues

**Problem**: CORS errors

**Solution**:
1. Backend has CORS enabled
2. Try different browser
3. Disable browser security for localhost

### Safari Issues

**Problem**: Features not working

**Solution**:
1. Enable JavaScript
2. Clear cache
3. Try Chrome or Firefox

## 🔄 Reset Everything

### Complete Reset
```bash
# Stop all servers (Ctrl+C)

# Backend reset
cd backend
pip install -r requirements.txt
python -c "from app.init_db import init_db; init_db()"
python start_backend.py

# Frontend reset
cd frontend
npm install
npm run dev
```

### Data Reset
```bash
cd backend
python create_static_data.py
```

## 📞 Getting Help

### Check Logs
- Backend: Terminal output
- Frontend: Browser console (F12)
- Network: Browser Network tab

### Common Commands
```bash
# Check if ports are in use
netstat -an | findstr :8000
netstat -an | findstr :5173

# Kill processes on ports
taskkill /f /im python.exe
taskkill /f /im node.exe
```

### System Requirements
- Python 3.8+
- Node.js 16+
- 4GB RAM minimum
- 1GB free disk space

## ✅ Quick Health Check

### Backend Health
```bash
curl http://localhost:8000/health
# Should return: {"status": "ok"}
```

### Frontend Health
```bash
# Open browser to: http://localhost:5173
# Should show landing page with data
```

### Database Health
```bash
cd backend
python -c "
from app.db import SessionLocal
from app.models import Email
db = SessionLocal()
count = db.query(Email).count()
print(f'Emails in database: {count}')
db.close()
"
```

## 🎯 Still Having Issues?

1. **Check the logs** - Look for error messages
2. **Restart everything** - Stop all servers and restart
3. **Clear cache** - Browser cache and npm cache
4. **Check dependencies** - Ensure all packages are installed
5. **Verify ports** - Make sure 8000 and 5173 are available

**Remember**: The frontend works with static data even if backend is down!
