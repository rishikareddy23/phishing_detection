# PhishGuard AI – Frontend

AI-powered phishing detection system built with React, TypeScript, Vite, and TailwindCSS.

## Tech Stack

- **React 18** + TypeScript
- **Vite** – Build tool & dev server
- **TailwindCSS** + shadcn/ui – Styling & components
- **Flask** – Python backend API (URLBERT model)

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.8+

### Install dependencies

```bash
npm install
```

### Run dev server

```bash
npm run dev
```

The frontend runs at `http://localhost:8080` and proxies `/api` requests to the Flask backend at `http://localhost:5000`.

### Build for production

```bash
npm run build
```

## Project Structure

```
src/
├── components/     # UI components (Navbar, shadcn/ui)
├── hooks/          # Custom React hooks
├── lib/            # Utilities
├── pages/          # Route pages (Landing, Detection, NotFound)
└── test/           # Tests
```
