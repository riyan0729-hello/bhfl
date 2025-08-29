# BFHL Full Stack Application

A complete full-stack solution for the VIT Full Stack Question Paper assignment implementing the BFHL (Bajaj Finserv Health Limited) API specification.

## 🎯 Project Overview

This project consists of:
- **Backend**: Express.js REST API with BFHL endpoint
- **Frontend**: React.js application for testing the API
- **Deployment**: Ready for Vercel hosting

## 🏗️ Project Structure

```
full-stack-bfhl/
├── backend/
│   ├── package.json          # Backend dependencies and scripts
│   ├── vercel.json          # Vercel deployment configuration
│   └── index.js             # Main Express.js server file
├── frontend/
│   ├── package.json         # Frontend dependencies and scripts
│   ├── public/
│   │   └── index.html       # HTML template
│   └── src/
│       ├── App.js           # Main App component
│       ├── App.css          # App styles
│       ├── index.js         # React entry point
│       └── components/
│           ├── ApiTester.js # API testing component
│           └── ApiTester.css # Component styles
└── README.md                # This file
```

## 🚀 Backend Setup

### Prerequisites
- Node.js (v18 or higher)
- npm or yarn

### Installation & Running

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   # or
   npm start
   ```

4. **Test the API**
   - Server runs on `http://localhost:3000`
   - API endpoint: `POST http://localhost:3000/bfhl`

### Backend Files Explained

#### `package.json`
- Defines project metadata and dependencies
- Key dependencies: `express`, `cors`
- Scripts for running the server

#### `vercel.json`
- Configuration for Vercel deployment
- Sets up serverless function routing
- Ensures proper Express.js hosting

#### `index.js`
- Main server file with Express.js setup
- Implements `/bfhl` POST endpoint with complete logic
- Handles data parsing, categorization, and response formatting
- Includes error handling and input validation

### API Specification

**Endpoint**: `POST /bfhl`

**Request Format**:
```json
{
  "data": ["a", "1", "334", "4", "R", "$"]
}
```

**Response Format**:
```json
{
  "is_success": true,
  "user_id": "john_doe_17091999",
  "email": "john@xyz.com",
  "roll_number": "ABCD123",
  "odd_numbers": ["1"],
  "even_numbers": ["334", "4"],
  "alphabets": ["A", "R"],
  "special_characters": ["$"],
  "sum": "339",
  "concat_string": "Ra"
}
```

## 💻 Frontend Setup

### Prerequisites
- Node.js (v18 or higher)
- npm or yarn

### Installation & Running

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

4. **Open in browser**
   - Application runs on `http://localhost:3000`

### Frontend Files Explained

#### `package.json`
- React application dependencies
- Key dependencies: `react`, `react-dom`, `axios`
- Build and development scripts

#### `public/index.html`
- HTML template for React application
- Meta tags and basic styling
- Root div for React mounting

#### `src/index.js`
- React application entry point
- Renders App component to DOM
- Includes React StrictMode

#### `src/App.js`
- Main application component
- Implements dark/light theme toggle
- Contains header, main content, and footer

#### `src/App.css`
- Global application styles
- Responsive design implementation
- Dark mode support
- Professional gradient backgrounds

#### `src/components/ApiTester.js`
- Core component for API interaction
- Features:
  - API endpoint configuration
  - Sample data loading
  - JSON input validation and formatting
  - Real-time API testing
  - Comprehensive response display
  - Error handling with detailed messages

#### `src/components/ApiTester.css`
- Styles for ApiTester component
- Card-based layout design
- Color-coded response categories
- Mobile-responsive grid system

## 🌐 Deployment Instructions

### Backend Deployment (Vercel)

1. **Push code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy to Vercel**
   - Login to [Vercel](https://vercel.com)
   - Import your GitHub repository
   - Select the backend folder as root
   - Deploy automatically

3. **Update user information**
   - Edit `index.js` line 22-26 with your details:
   ```javascript
   const user_info = {
       user_id: "your_name_ddmmyyyy", // Format: {full_name_ddmmyyyy}
       email: "your_email@example.com",
       roll_number: "YOUR_ROLL_NUMBER"
   };
   ```

### Frontend Deployment (Vercel/Netlify)

1. **Build the application**
   ```bash
   npm run build
   ```

2. **Deploy to Vercel**
   - Import frontend folder to Vercel
   - Set environment variable:
     - `REACT_APP_API_URL`: Your backend API URL

3. **Deploy to Netlify** (Alternative)
   - Drag `build` folder to [Netlify Deploy](https://app.netlify.com/drop)
   - Or connect GitHub repository

## 🔧 Configuration

### Environment Variables

#### Backend
- `PORT`: Server port (default: 3000)

#### Frontend
- `REACT_APP_API_URL`: Backend API URL for production

### User Information Setup

**Important**: Before deploying, update your personal information in `backend/index.js`:

```javascript
const user_info = {
    user_id: "your_full_name_ddmmyyyy", // Must be lowercase
    email: "your_email@domain.com",
    roll_number: "YOUR_ROLL_NUMBER"
};
```

## 🎨 Features

### Backend Features
- ✅ RESTful API with POST `/bfhl` endpoint
- ✅ Comprehensive data categorization (numbers, alphabets, special chars)
- ✅ Even/odd number separation
- ✅ Sum calculation for all numbers
- ✅ Alphabet concatenation with alternating caps
- ✅ Input validation and error handling
- ✅ CORS support for frontend integration
- ✅ Health check endpoints

### Frontend Features
- ✅ Modern React.js interface
- ✅ Real-time API testing
- ✅ Sample data presets for quick testing
- ✅ JSON input validation and formatting
- ✅ Comprehensive response visualization
- ✅ Color-coded data categories
- ✅ Dark/light theme support
- ✅ Responsive mobile design
- ✅ Error handling with detailed messages

## 🧪 Testing Examples

### Example 1: Mixed Data
**Input**: `["a","1","334","4","R", "$"]`
**Expected Output**:
- Even Numbers: ["334","4"]
- Odd Numbers: ["1"]  
- Alphabets: ["A","R"]
- Special Characters: ["$"]
- Sum: "339"
- Concat String: "Ra"

### Example 2: Complex Mix
**Input**: `["2","a", "y", "4", "&", "-", "*", "5","92","b"]`
**Expected Output**:
- Even Numbers: ["2","4","92"]
- Odd Numbers: ["5"]
- Alphabets: ["A", "Y", "B"]  
- Special Characters: ["&", "-", "*"]
- Sum: "103"
- Concat String: "ByA"

### Example 3: Alphabets Only
**Input**: `["A","ABcD","DOE"]`
**Expected Output**:
- Even Numbers: []
- Odd Numbers: []
- Alphabets: ["A","ABCD","DOE"]
- Special Characters: []
- Sum: "0"
- Concat String: "EoDdCbAa"

## 🛠️ Development Tips

### Local Development
1. Start backend server first (`npm start` in backend folder)
2. Start frontend server (`npm start` in frontend folder)
3. Frontend will automatically proxy API requests to backend

### Debugging
- Check browser console for frontend errors
- Check terminal output for backend errors
- Use network tab to inspect API requests/responses

### Code Quality
- Both frontend and backend include error handling
- Input validation on both client and server side
- Responsive design for multiple screen sizes
- Clean, documented code structure

## 📝 Assignment Submission

1. **Deploy backend** to Vercel with your personal information
2. **Test the API** using the frontend or Postman
3. **Submit the API endpoint** in the format: `https://your-app.vercel.app/bfhl`
4. **Push code** to public GitHub repository
5. **Submit GitHub repository link** along with API endpoint

## 🚨 Important Notes

- Numbers must be returned as strings in the API response
- User ID must follow the format: `{full_name_ddmmyyyy}` in lowercase
- All alphabets should be converted to uppercase in response
- Concatenation should be in reverse order with alternating caps
- Fastest valid submissions will be prioritized

## 📚 Technologies Used

### Backend
- **Node.js**: JavaScript runtime
- **Express.js**: Web framework
- **CORS**: Cross-origin resource sharing

### Frontend  
- **React.js**: UI library
- **Axios**: HTTP client
- **CSS3**: Styling with modern features

### Deployment
- **Vercel**: Serverless deployment platform
- **GitHub**: Version control and code hosting

## 🤝 Support

For issues or questions:
1. Check the console for error messages
2. Verify API endpoint URLs
3. Ensure proper JSON format in input data
4. Check network connectivity

---

**Built for VIT Full Stack Assignment** | **Ready for Production Deployment**