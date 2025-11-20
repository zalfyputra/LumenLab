"use client"

import { AppSidebar } from "@/components/app-sidebar"
import { SiteHeader } from "@/components/site-header"
import {
  SidebarInset,
  SidebarProvider,
} from "@/components/ui/sidebar"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { IconPlus, IconCloud, IconServer, IconSettings } from "@tabler/icons-react"

const models = [
  {
    id: 1,
    name: "Gemini 1.5 Pro",
    provider: "Google AI",
    type: "cloud",
    description: "Advanced reasoning and long context understanding",
    useCases: ["Summarization", "Q&A", "Complex reasoning"],
    performance: { speed: "Fast", quality: "Excellent" },
    cost: "$0.0035/1K tokens",
    status: "active",
  },
  {
    id: 2,
    name: "Gemini 1.5 Flash",
    provider: "Google AI",
    type: "cloud",
    description: "Fast and efficient for high-volume tasks",
    useCases: ["Tagging", "Quick summaries", "Embeddings"],
    performance: { speed: "Very Fast", quality: "Good" },
    cost: "$0.00035/1K tokens",
    status: "active",
  },
  {
    id: 3,
    name: "Llama 3.1 70B",
    provider: "Ollama (Local)",
    type: "local",
    description: "Open-source model for privacy-sensitive tasks",
    useCases: ["Local processing", "Offline work", "Custom fine-tuning"],
    performance: { speed: "Medium", quality: "Very Good" },
    cost: "Free (local compute)",
    status: "active",
  },
  {
    id: 4,
    name: "Llama 3.1 8B",
    provider: "Ollama (Local)",
    type: "local",
    description: "Lightweight model for quick tasks",
    useCases: ["Fast inference", "Testing", "Development"],
    performance: { speed: "Fast", quality: "Good" },
    cost: "Free (local compute)",
    status: "active",
  },
  {
    id: 5,
    name: "text-embedding-004",
    provider: "Google AI",
    type: "cloud",
    description: "High-quality embeddings for semantic search",
    useCases: ["Semantic search", "Similarity", "Clustering"],
    performance: { speed: "Fast", quality: "Excellent" },
    cost: "$0.00001/1K tokens",
    status: "active",
  },
  {
    id: 6,
    name: "nomic-embed-text",
    provider: "Ollama (Local)",
    type: "local",
    description: "Local embeddings for privacy",
    useCases: ["Local search", "Offline embeddings"],
    performance: { speed: "Medium", quality: "Good" },
    cost: "Free (local compute)",
    status: "inactive",
  },
]

export default function ModelsPage() {
  return (
    <SidebarProvider
      style={
        {
          "--sidebar-width": "calc(var(--spacing) * 72)",
          "--header-height": "calc(var(--spacing) * 12)",
        } as React.CSSProperties
      }
    >
      <AppSidebar variant="inset" />
      <SidebarInset>
        <SiteHeader />
        <div className="flex flex-1 flex-col">
          <div className="@container/main flex flex-1 flex-col gap-2">
            <div className="flex flex-col gap-4 py-4 md:gap-6 md:py-6">
              <div className="px-4 lg:px-6">
                <div className="flex items-center justify-between mb-6">
                  <div>
                    <h1 className="text-3xl font-bold">Models</h1>
                    <p className="text-muted-foreground mt-1">
                      Manage your AI models: Gemini, Ollama, and more
                    </p>
                  </div>
                  <Button>
                    <IconPlus className="mr-2 size-4" />
                    Add Model
                  </Button>
                </div>

                {/* Model Type Sections */}
                <div className="space-y-8">
                  {/* Cloud Models */}
                  <div>
                    <div className="flex items-center gap-2 mb-4">
                      <IconCloud className="size-5 text-primary" />
                      <h2 className="text-xl font-semibold">Cloud Models</h2>
                      <Badge variant="secondary" className="ml-2">
                        {models.filter((m) => m.type === "cloud").length} models
                      </Badge>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {models
                        .filter((m) => m.type === "cloud")
                        .map((model) => (
                          <Card key={model.id} className="hover:shadow-md transition-shadow">
                            <CardHeader>
                              <div className="flex items-start justify-between">
                                <div>
                                  <CardTitle className="text-lg">{model.name}</CardTitle>
                                  <CardDescription className="mt-1">
                                    {model.provider}
                                  </CardDescription>
                                </div>
                                <Badge
                                  variant={model.status === "active" ? "default" : "outline"}
                                >
                                  {model.status}
                                </Badge>
                              </div>
                            </CardHeader>
                            <CardContent>
                              <p className="text-sm text-muted-foreground mb-3">
                                {model.description}
                              </p>
                              <div className="space-y-2 text-sm">
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Speed:</span>
                                  <span className="font-medium">{model.performance.speed}</span>
                                </div>
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Quality:</span>
                                  <span className="font-medium">{model.performance.quality}</span>
                                </div>
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Cost:</span>
                                  <span className="font-medium">{model.cost}</span>
                                </div>
                              </div>
                              <div className="flex gap-1 flex-wrap mt-3">
                                {model.useCases.slice(0, 2).map((useCase) => (
                                  <Badge key={useCase} variant="secondary" className="text-xs">
                                    {useCase}
                                  </Badge>
                                ))}
                              </div>
                              <Button variant="outline" className="w-full mt-4" size="sm">
                                <IconSettings className="mr-2 size-4" />
                                Configure
                              </Button>
                            </CardContent>
                          </Card>
                        ))}
                    </div>
                  </div>

                  {/* Local Models */}
                  <div>
                    <div className="flex items-center gap-2 mb-4">
                      <IconServer className="size-5 text-primary" />
                      <h2 className="text-xl font-semibold">Local Models (Ollama)</h2>
                      <Badge variant="secondary" className="ml-2">
                        {models.filter((m) => m.type === "local").length} models
                      </Badge>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {models
                        .filter((m) => m.type === "local")
                        .map((model) => (
                          <Card key={model.id} className="hover:shadow-md transition-shadow">
                            <CardHeader>
                              <div className="flex items-start justify-between">
                                <div>
                                  <CardTitle className="text-lg">{model.name}</CardTitle>
                                  <CardDescription className="mt-1">
                                    {model.provider}
                                  </CardDescription>
                                </div>
                                <Badge
                                  variant={model.status === "active" ? "default" : "outline"}
                                >
                                  {model.status}
                                </Badge>
                              </div>
                            </CardHeader>
                            <CardContent>
                              <p className="text-sm text-muted-foreground mb-3">
                                {model.description}
                              </p>
                              <div className="space-y-2 text-sm">
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Speed:</span>
                                  <span className="font-medium">{model.performance.speed}</span>
                                </div>
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Quality:</span>
                                  <span className="font-medium">{model.performance.quality}</span>
                                </div>
                                <div className="flex justify-between">
                                  <span className="text-muted-foreground">Cost:</span>
                                  <span className="font-medium">{model.cost}</span>
                                </div>
                              </div>
                              <div className="flex gap-1 flex-wrap mt-3">
                                {model.useCases.slice(0, 2).map((useCase) => (
                                  <Badge key={useCase} variant="secondary" className="text-xs">
                                    {useCase}
                                  </Badge>
                                ))}
                              </div>
                              <Button variant="outline" className="w-full mt-4" size="sm">
                                <IconSettings className="mr-2 size-4" />
                                Configure
                              </Button>
                            </CardContent>
                          </Card>
                        ))}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}

