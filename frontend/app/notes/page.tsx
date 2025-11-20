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
import { IconPlus, IconSparkles, IconFileText } from "@tabler/icons-react"

const notes = [
  {
    id: 1,
    title: "RAG Implementation Notes",
    content: "Key insights from implementing RAG: chunk size matters significantly, embedding model choice impacts retrieval quality, hybrid search (dense + sparse) often outperforms...",
    tags: ["RAG", "Implementation", "Best Practices"],
    paperLinked: "Retrieval-Augmented Generation",
    aiGenerated: false,
    createdAt: "2 days ago",
  },
  {
    id: 2,
    title: "Transformer Architecture Summary",
    content: "AI-generated summary: The Transformer uses self-attention mechanisms to process sequences in parallel. Key components: Multi-head attention, positional encoding, feed-forward networks...",
    tags: ["Transformers", "Architecture", "AI Summary"],
    paperLinked: "Attention Is All You Need",
    aiGenerated: true,
    createdAt: "3 days ago",
  },
  {
    id: 3,
    title: "Experiment Ideas for Multi-Modal RAG",
    content: "Ideas to explore: 1) Combining CLIP embeddings with text embeddings, 2) Cross-modal retrieval strategies, 3) Fusion techniques for image-text pairs...",
    tags: ["Ideas", "Multimodal", "RAG"],
    paperLinked: null,
    aiGenerated: false,
    createdAt: "1 week ago",
  },
  {
    id: 4,
    title: "LangGraph Agent Patterns",
    content: "Common patterns observed: State machines for complex workflows, conditional edges for branching logic, human-in-the-loop for validation steps...",
    tags: ["LangGraph", "Agents", "Patterns"],
    paperLinked: null,
    aiGenerated: false,
    createdAt: "4 days ago",
  },
]

export default function NotesPage() {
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
                    <h1 className="text-3xl font-bold">Notes</h1>
                    <p className="text-muted-foreground mt-1">
                      Your research notes enhanced with AI assistance
                    </p>
                  </div>
                  <div className="flex gap-2">
                    <Button variant="outline">
                      <IconSparkles className="mr-2 size-4" />
                      AI Clean Up
                    </Button>
                    <Button>
                      <IconPlus className="mr-2 size-4" />
                      New Note
                    </Button>
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {notes.map((note) => (
                    <Card key={note.id} className="hover:shadow-md transition-shadow cursor-pointer">
                      <CardHeader>
                        <div className="flex items-start justify-between">
                          <div className="flex-1">
                            <CardTitle className="text-lg flex items-center gap-2">
                              {note.aiGenerated && (
                                <IconSparkles className="size-4 text-primary" />
                              )}
                              {note.title}
                            </CardTitle>
                            <CardDescription className="mt-1">
                              {note.createdAt}
                              {note.paperLinked && (
                                <span className="ml-2">
                                  · Linked to: {note.paperLinked}
                                </span>
                              )}
                            </CardDescription>
                          </div>
                          <Button variant="ghost" size="icon">
                            <IconFileText className="size-4" />
                          </Button>
                        </div>
                      </CardHeader>
                      <CardContent>
                        <p className="text-sm text-muted-foreground line-clamp-3 mb-3">
                          {note.content}
                        </p>
                        <div className="flex gap-1 flex-wrap">
                          {note.tags.map((tag) => (
                            <Badge key={tag} variant="secondary" className="text-xs">
                              {tag}
                            </Badge>
                          ))}
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}

