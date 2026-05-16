# Frontend - React Credit Analysis Dashboard

React + Vite frontend for the Continual RAG Agent. Features:
- Credit analysis query interface
- Drift monitoring dashboard
- Agent memory viewer
- Real-time system health monitoring

## Setup

### 1. Install Dependencies
```bash
npm install
```

### 2. Development Server
```bash
npm run dev
```

Frontend will be at http://localhost:3000

### 3. Build for Production
```bash
npm run build
```

Optimized build will be in `dist/`

## Project Structure

- `src/pages/` - Page components
  - `QueryInterface.jsx` - Credit analysis interface
  - `DriftMonitoring.jsx` - Drift and retention monitoring
  - `MemoryViewer.jsx` - Agent memory explorer
- `src/services/` - API client
- `src/styles/` - CSS stylesheets
- `public/` - Static assets

## Features

### Query Interface
- Submit credit analysis queries
- Optional customer ID for personalized analysis
- View grounded, cited analyses
- Component architecture overview

### Drift Monitoring
- Real-time drift detection
- Retention testing results
- Output quality metrics
- KL divergence visualization
- Alert system for degradation

### Memory Viewer
- Search agent memory
- View stored memories and recalls
- Memory statistics
- Forgetting detection status

## API Configuration

Backend API is configured to run on `http://localhost:8000`
- Can be changed in `src/services/api.js`

## Build Output

After `npm run build`, deploy the `dist/` folder to any static hosting:
- Vercel
- Netlify
- GitHub Pages
- S3 + CloudFront
