"use client"

import { AppSidebar } from "@/components/app-sidebar"
import { SiteHeader } from "@/components/site-header"
import {
  SidebarInset,
  SidebarProvider,
} from "@/components/ui/sidebar"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { IconEye, IconDownload, IconSparkles } from "@tabler/icons-react"

const papers = [
  {
    id: 1,
    title: "Attention Is All You Need",
    authors: "Vaswani et al.",
    year: 2017,
    tags: ["Transformers", "NLP", "Architecture"],
    status: "deep read",
    summary: "Introduced the Transformer architecture, revolutionizing NLP with self-attention mechanisms.",
    lastTouched: "2 days ago",
  },
  {
    id: 2,
    title: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
    authors: "Lewis et al.",
    year: 2020,
    tags: ["RAG", "Retrieval", "LLMs"],
    status: "unread",
    summary: "Combines retrieval with generation for improved factual accuracy in language models.",
    lastTouched: "1 week ago",
  },
  {
    id: 3,
    title: "LangChain: Building Applications with LLMs",
    authors: "Chase et al.",
    year: 2023,
    tags: ["LLMs", "Framework", "Tools"],
    status: "skimming",
    summary: "Framework for developing applications powered by language models with chains and agents.",
    lastTouched: "3 days ago",
  },
  {
    id: 4,
    title: "CLIP: Learning Transferable Visual Models From Natural Language Supervision",
    authors: "Radford et al.",
    year: 2021,
    tags: ["Vision", "Multimodal", "CLIP"],
    status: "deep read",
    summary: "Vision-language model trained on image-text pairs for zero-shot image classification.",
    lastTouched: "5 days ago",
  },
]

export default function PapersPage() {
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
                    <h1 className="text-3xl font-bold">Papers</h1>
                    <p className="text-muted-foreground mt-1">
                      Your research paper library with AI-powered insights
                    </p>
                  </div>
                  <Button>
                    <IconDownload className="mr-2 size-4" />
                    Import Paper
                  </Button>
                </div>

                <div className="rounded-lg border bg-card">
                  <Table>
                    <TableHeader>
                      <TableRow>
                        <TableHead>Title</TableHead>
                        <TableHead>Authors</TableHead>
                        <TableHead>Year</TableHead>
                        <TableHead>Tags</TableHead>
                        <TableHead>Status</TableHead>
                        <TableHead>Last Touched</TableHead>
                        <TableHead className="text-right">Actions</TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {papers.map((paper) => (
                        <TableRow key={paper.id}>
                          <TableCell className="font-medium max-w-xs">
                            <div className="line-clamp-1">{paper.title}</div>
                            <div className="text-xs text-muted-foreground mt-1 line-clamp-2">
                              {paper.summary}
                            </div>
                          </TableCell>
                          <TableCell>{paper.authors}</TableCell>
                          <TableCell>{paper.year}</TableCell>
                          <TableCell>
                            <div className="flex gap-1 flex-wrap">
                              {paper.tags.slice(0, 2).map((tag) => (
                                <Badge key={tag} variant="secondary" className="text-xs">
                                  {tag}
                                </Badge>
                              ))}
                              {paper.tags.length > 2 && (
                                <Badge variant="outline" className="text-xs">
                                  +{paper.tags.length - 2}
                                </Badge>
                              )}
                            </div>
                          </TableCell>
                          <TableCell>
                            <Badge
                              variant={
                                paper.status === "unread"
                                  ? "outline"
                                  : paper.status === "deep read"
                                  ? "default"
                                  : "secondary"
                              }
                            >
                              {paper.status}
                            </Badge>
                          </TableCell>
                          <TableCell className="text-muted-foreground">
                            {paper.lastTouched}
                          </TableCell>
                          <TableCell className="text-right">
                            <div className="flex gap-2 justify-end">
                              <Button variant="ghost" size="icon">
                                <IconEye className="size-4" />
                              </Button>
                              <Button variant="ghost" size="icon">
                                <IconSparkles className="size-4" />
                              </Button>
                            </div>
                          </TableCell>
                        </TableRow>
                      ))}
                    </TableBody>
                  </Table>
                </div>
              </div>
            </div>
          </div>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}

