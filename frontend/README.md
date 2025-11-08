# PQMPA Frontend

Frontend React application for PQMPA Chat - A modern chat interface powered by AI.

## Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **shadcn/ui** - High-quality UI components
- **Lucide React** - Beautiful icons

## Features

- Real-time chat interface
- AI-powered responses (Claude Haiku)
- Clean and modern UI with shadcn/ui
- Fully typed with TypeScript
- Responsive design
- Loading states and error handling
- Auto-scroll to latest messages

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/              # shadcn/ui components
│   │   │   ├── button.tsx
│   │   │   ├── input.tsx
│   │   │   ├── card.tsx
│   │   │   └── scroll-area.tsx
│   │   ├── chat/            # Chat components
│   │   │   ├── ChatMessage.tsx
│   │   │   ├── ChatInput.tsx
│   │   │   └── ChatContainer.tsx
│   │   └── layout/
│   │       └── MainLayout.tsx
│   ├── lib/
│   │   ├── api.ts           # API client
│   │   └── utils.ts         # Utilities (cn function)
│   ├── hooks/
│   │   └── useChat.ts       # Chat state management
│   ├── types/
│   │   └── chat.ts          # TypeScript types
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css            # Global styles with Tailwind
├── public/
├── components.json          # shadcn/ui config
├── tailwind.config.js       # Tailwind configuration
├── tsconfig.json            # TypeScript configuration
├── vite.config.ts           # Vite configuration + proxy
└── package.json
```

## Prerequisites

- Node.js 18+
- npm or pnpm
- Backend API running on http://localhost:8000

## Installation

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Verify backend is running**
   Make sure the backend API is running on http://localhost:8000
   ```bash
   # In backend directory
   cd ../backend
   python run.py
   ```

## Development

Start the development server:

```bash
npm run dev
```

The app will be available at http://localhost:5173

## Building

Build for production:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

## API Proxy

The Vite dev server is configured to proxy `/api` requests to the backend:

```
/api/* → http://localhost:8000/*
```

Example:
- Frontend calls: `POST /api/chat`
- Proxied to: `POST http://localhost:8000/chat`

This is configured in `vite.config.ts`.

## Components

### Chat Components

**ChatContainer**
- Main chat component
- Manages chat state with `useChat` hook
- Handles messages, loading, and errors

**ChatMessage**
- Displays individual messages
- Different styles for user/assistant
- Shows timestamp

**ChatInput**
- Input field with send button
- Disabled during loading
- Enter key to send

### UI Components (shadcn/ui)

All UI components are in `src/components/ui/`:
- **Button** - Multiple variants (default, destructive, outline, ghost, link)
- **Input** - Text input with proper styling
- **Card** - Card container with Header, Title, Content, Footer
- **ScrollArea** - Custom scrollable area

## Custom Hooks

**useChat**
```typescript
const { messages, loading, error, sendMessage, clearMessages } = useChat();
```

- `messages` - Array of chat messages
- `loading` - Boolean indicating if waiting for response
- `error` - Error message if any
- `sendMessage(content)` - Send a message to the AI
- `clearMessages()` - Clear all messages

## Type Definitions

All types are defined in `src/types/chat.ts`:

```typescript
interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

interface ChatRequest {
  message: string;
}

interface ChatResponse {
  response: string;
  metadata: {
    model: string;
    timestamp: string;
    duration_seconds: number;
    // ... more fields
  };
}
```

## Styling

This project uses Tailwind CSS with shadcn/ui theming:

- **Light/Dark mode support** - CSS variables defined in `index.css`
- **Utility classes** - Use Tailwind utilities
- **Component variants** - Powered by `class-variance-authority`
- **cn() utility** - Merge classes with `clsx` and `tailwind-merge`

## Scripts

```bash
# Development
npm run dev          # Start dev server

# Build
npm run build        # Build for production
npm run preview      # Preview production build

# Lint
npm run lint         # Run ESLint
```

## Configuration Files

**vite.config.ts**
- Path aliases (`@/*` → `./src/*`)
- API proxy configuration
- React plugin

**tsconfig.app.json**
- TypeScript compiler options
- Path mapping for imports
- Strict mode enabled

**tailwind.config.js**
- Tailwind theme configuration
- shadcn/ui integration
- Custom colors and radius

**components.json**
- shadcn/ui configuration
- Component aliases
- Style preferences

## Environment Variables

No environment variables needed for development. The API proxy is configured in `vite.config.ts`.

For production, update the API base URL in `src/lib/api.ts`:

```typescript
const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';
```

## Troubleshooting

### Backend connection issues

Make sure the backend is running:
```bash
cd backend
python run.py
```

Check it's accessible at http://localhost:8000/health

### Import errors

If you see import errors with `@/` aliases:
1. Restart VSCode
2. Check `tsconfig.app.json` has the paths configured
3. Check `vite.config.ts` has the alias configured

### Styling not working

If Tailwind styles aren't applied:
1. Check `tailwind.config.js` content paths include your files
2. Verify `index.css` imports are correct
3. Restart dev server

### shadcn/ui components not found

If shadcn components have errors:
1. Check all dependencies are installed
2. Verify `components.json` is configured
3. Check `lib/utils.ts` exists with `cn()` function

## Adding More Components

To add more shadcn/ui components:

```bash
npx shadcn-ui@latest add [component-name]
```

Example:
```bash
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add dropdown-menu
```

## License

MIT

## Support

For issues, check:
1. Backend is running on port 8000
2. Frontend dev server is running on port 5173
3. Check browser console for errors
4. Check network tab for API calls
