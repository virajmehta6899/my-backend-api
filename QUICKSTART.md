# 🚀 QUICK START GUIDE

## Step-by-Step Instructions to Run Your API

### 1️⃣ Install Dependencies

Open your terminal/command prompt and navigate to this folder:

```bash
cd task-management-api
```

Install required packages:

```bash
pip install -r requirements.txt
```

**Note:** If you get permission errors on Mac/Linux, use:
```bash
pip install -r requirements.txt --user
```

### 2️⃣ Start the Server

Run the Flask application:

```bash
python app.py
```

You should see:
```
✅ Database initialized successfully!
🚀 Starting Task Management API...
📍 Server running at: http://localhost:5000
📚 API Documentation at: http://localhost:5000
 * Running on http://0.0.0.0:5000
```

### 3️⃣ Test the API

**Option 1: Use the test script**

Open a NEW terminal window (keep the server running) and run:

```bash
pip install requests  # Only needed once
python test_api.py
```

This will automatically test all endpoints!

**Option 2: Manual testing with cURL**

Register a user:
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@example.com","password":"pass123"}'
```

Login:
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"john","password":"pass123"}'
```

Copy the `access_token` from the response, then create a task:
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"title":"My first task","priority":"high"}'
```

**Option 3: Use Postman or Thunder Client (VS Code)**

1. Open Postman
2. Create a POST request to `http://localhost:5000/api/auth/register`
3. Set Body to JSON and add:
   ```json
   {
     "username": "john",
     "email": "john@example.com",
     "password": "pass123"
   }
   ```
4. Click Send!

### 4️⃣ View in Browser

Open your browser and go to:
```
http://localhost:5000
```

You'll see the API documentation and available endpoints!

---

## 🎉 Success Indicators

You know it's working when:
- ✅ Server starts without errors
- ✅ You can access http://localhost:5000 in browser
- ✅ Registration returns a 201 status code
- ✅ Login returns an access_token
- ✅ You can create tasks with the token

---

## 🐛 Troubleshooting

### "Port 5000 already in use"

Kill the process using port 5000 or change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### "Module not found" errors

Make sure you installed all requirements:
```bash
pip install Flask Flask-SQLAlchemy Flask-JWT-Extended Flask-CORS python-dotenv bcrypt
```

### Database errors

Delete the `tasks.db` file and restart:
```bash
rm tasks.db
python app.py
```

---

## 📁 What You Have

Your portfolio now includes:

1. ✅ **Working REST API** - Full backend with 9 endpoints
2. ✅ **Authentication System** - JWT-based login/register
3. ✅ **Database** - SQLAlchemy with proper relationships
4. ✅ **Documentation** - Comprehensive README
5. ✅ **Professional Code** - Error handling, validation, security
6. ✅ **Easy to Deploy** - Works on Render, Railway, Heroku

---

## 🎯 Next Steps

### For Your Portfolio:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Task Management API"
   git remote add origin YOUR_GITHUB_URL
   git push -u origin main
   ```

2. **Deploy to Render (Free)**
   - Go to render.com
   - Connect your GitHub repo
   - It will auto-deploy!
   - Get a live URL like: `https://your-api.onrender.com`

3. **Update Your Upwork/Fiverr Profile**
   - Add this project to your portfolio
   - Use the live URL
   - Screenshots of Postman tests
   - Link to GitHub repo

### For Your Upwork Profile:

```
Portfolio Project: Task Management REST API

Built a complete backend API with:
• JWT authentication system
• CRUD operations for task management
• SQLAlchemy database with relationships
• Comprehensive error handling
• Deployed on Render (live demo available)

Tech: Python, Flask, SQLAlchemy, JWT, bcrypt

Live Demo: https://your-api.onrender.com
Code: https://github.com/yourusername/task-api
```

---

## 💡 Tips for Impressing Clients

When showing this to clients:

1. **Show the live version** - Not just code
2. **Demo in Postman** - Record a video
3. **Highlight features**:
   - "Secure authentication with JWT"
   - "Scalable database design"
   - "Production-ready with error handling"
4. **Show you can adapt**: "This is SQLite but I can easily switch to MySQL/PostgreSQL"

---

## 🎓 What This Demonstrates

This portfolio project shows you can:
- ✅ Design RESTful APIs
- ✅ Implement authentication
- ✅ Work with databases (ORM)
- ✅ Write clean, documented code
- ✅ Handle errors properly
- ✅ Deploy applications
- ✅ Write API documentation

**This is exactly what freelance clients need!**

---

Need help? Check the main README.md for detailed documentation.

**Good luck with your freelancing journey! 🚀**
