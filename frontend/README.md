# LumenLab Frontend

Next.js frontend for the LumenLab Personal AI Research Hub, built with shadcn/ui components.

## Features

- **Dashboard**: Overview of papers, reading time, experiments, and models
- **Papers Management**: Browse, search, and manage research papers
- **Notes System**: Create and organize research notes
- **Experiments**: Track AI experiments and their metrics
- **Models**: Configure and manage AI models (Gemini, Ollama)
- **Beautiful UI**: Built with shadcn/ui dashboard-01 block

## Tech Stack

- **Next.js 15**: React framework with App Router
- **TypeScript**: Type-safe development
- **shadcn/ui**: High-quality React components
- **Tailwind CSS**: Utility-first CSS framework
- **Tabler Icons**: Beautiful icon set
- **Recharts**: Chart library for data visualization

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create `.env.local`:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. Run the development server:
```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/
│   ├── dashboard/          # Main dashboard page
│   ├── papers/             # Papers management
│   ├── notes/              # Notes management
│   ├── experiments/        # Experiment tracking
│   ├── models/             # Model configuration
│   ├── layout.tsx          # Root layout
│   └── page.tsx            # Home (redirects to dashboard)
├── components/
│   ├── ui/                 # shadcn/ui components
│   ├── app-sidebar.tsx     # Navigation sidebar
│   ├── section-cards.tsx   # Dashboard metric cards
│   ├── chart-area-interactive.tsx  # Interactive charts
│   ├── data-table.tsx      # Data table component
│   └── ...
├── lib/
│   └── utils.ts            # Utility functions
└── package.json
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run lint` - Run ESLint

## shadcn/ui Components

This project uses the following shadcn/ui components:

- **dashboard-01**: Complete dashboard layout with sidebar
- **sidebar**: Collapsible navigation sidebar
- **card**: Card components for metrics
- **table**: Data table for papers/experiments
- **button**: Button components
- **badge**: Status badges
- **chart**: Interactive charts
- And many more...

## Customization

### Adding New Pages

1. Create a new directory in `app/`:
```bash
mkdir app/my-page
```

2. Add `page.tsx`:
```tsx
export default function MyPage() {
  return <div>My Page</div>
}
```

3. Update the sidebar in `components/app-sidebar.tsx`

### Adding New Components

Use shadcn/ui CLI:
```bash
npx shadcn@latest add [component-name]
```

## API Integration

The frontend communicates with the FastAPI backend at `NEXT_PUBLIC_API_URL`.

Example API call:
```typescript
const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/papers`)
const papers = await response.json()
```

## Deployment

### Vercel (Recommended)

1. Push to GitHub
2. Import project in Vercel
3. Set environment variables
4. Deploy

### Docker

```bash
docker build -t lumenlab-frontend .
docker run -p 3000:3000 lumenlab-frontend
```

## License

MIT
