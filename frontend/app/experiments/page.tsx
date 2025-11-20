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
import { IconPlus, IconChartBar, IconSettings } from "@tabler/icons-react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

const experiments = [
  {
    id: 1,
    name: "RAG Chunk Size Optimization",
    description: "Testing different chunk sizes (256, 512, 1024 tokens) for retrieval quality",
    model: "Gemini 1.5 Pro",
    status: "running",
    metrics: { accuracy: 0.87, latency: "245ms" },
    createdAt: "2 days ago",
  },
  {
    id: 2,
    name: "Local vs Cloud LLM Comparison",
    description: "Comparing Llama 3.1 (local) vs Gemini for summarization tasks",
    model: "Llama 3.1 70B",
    status: "completed",
    metrics: { accuracy: 0.82, latency: "890ms" },
    createdAt: "1 week ago",
  },
  {
    id: 3,
    name: "Multi-Query Retrieval",
    description: "Generating multiple queries for improved retrieval coverage",
    model: "Gemini 1.5 Flash",
    status: "running",
    metrics: { accuracy: 0.91, latency: "180ms" },
    createdAt: "3 days ago",
  },
  {
    id: 4,
    name: "Hybrid Search Evaluation",
    description: "Dense + BM25 sparse retrieval fusion strategies",
    model: "Custom Pipeline",
    status: "pending",
    metrics: { accuracy: null, latency: null },
    createdAt: "5 days ago",
  },
]

export default function ExperimentsPage() {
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
                    <h1 className="text-3xl font-bold">Experiments</h1>
                    <p className="text-muted-foreground mt-1">
                      Track and analyze your AI experiments with LangGraph
                    </p>
                  </div>
                  <Button>
                    <IconPlus className="mr-2 size-4" />
                    New Experiment
                  </Button>
                </div>

                {/* Summary Cards */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                  <Card>
                    <CardHeader className="pb-3">
                      <CardDescription>Active Experiments</CardDescription>
                      <CardTitle className="text-3xl">2</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <p className="text-xs text-muted-foreground">
                        Currently running experiments
                      </p>
                    </CardContent>
                  </Card>
                  <Card>
                    <CardHeader className="pb-3">
                      <CardDescription>Avg Accuracy</CardDescription>
                      <CardTitle className="text-3xl">87%</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <p className="text-xs text-muted-foreground">
                        Across completed experiments
                      </p>
                    </CardContent>
                  </Card>
                  <Card>
                    <CardHeader className="pb-3">
                      <CardDescription>Best Model</CardDescription>
                      <CardTitle className="text-xl">Gemini 1.5 Flash</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <p className="text-xs text-muted-foreground">
                        91% accuracy, 180ms latency
                      </p>
                    </CardContent>
                  </Card>
                </div>

                {/* Experiments Table */}
                <div className="rounded-lg border bg-card">
                  <Table>
                    <TableHeader>
                      <TableRow>
                        <TableHead>Name</TableHead>
                        <TableHead>Model</TableHead>
                        <TableHead>Status</TableHead>
                        <TableHead>Accuracy</TableHead>
                        <TableHead>Latency</TableHead>
                        <TableHead>Created</TableHead>
                        <TableHead className="text-right">Actions</TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {experiments.map((exp) => (
                        <TableRow key={exp.id}>
                          <TableCell className="font-medium max-w-xs">
                            <div className="line-clamp-1">{exp.name}</div>
                            <div className="text-xs text-muted-foreground mt-1 line-clamp-2">
                              {exp.description}
                            </div>
                          </TableCell>
                          <TableCell>{exp.model}</TableCell>
                          <TableCell>
                            <Badge
                              variant={
                                exp.status === "running"
                                  ? "default"
                                  : exp.status === "completed"
                                  ? "secondary"
                                  : "outline"
                              }
                            >
                              {exp.status}
                            </Badge>
                          </TableCell>
                          <TableCell>
                            {exp.metrics.accuracy
                              ? `${(exp.metrics.accuracy * 100).toFixed(0)}%`
                              : "—"}
                          </TableCell>
                          <TableCell>
                            {exp.metrics.latency || "—"}
                          </TableCell>
                          <TableCell className="text-muted-foreground">
                            {exp.createdAt}
                          </TableCell>
                          <TableCell className="text-right">
                            <div className="flex gap-2 justify-end">
                              <Button variant="ghost" size="icon">
                                <IconChartBar className="size-4" />
                              </Button>
                              <Button variant="ghost" size="icon">
                                <IconSettings className="size-4" />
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

