"use client"

import * as React from "react"
import {
  IconCamera,
  IconChartBar,
  IconDashboard,
  IconDatabase,
  IconFileAi,
  IconFileDescription,
  IconFileWord,
  IconFolder,
  IconHelp,
  IconInnerShadowTop,
  IconListDetails,
  IconReport,
  IconSearch,
  IconSettings,
  IconUsers,
} from "@tabler/icons-react"

import { NavDocuments } from "@/components/nav-documents"
import { NavMain } from "@/components/nav-main"
import { NavSecondary } from "@/components/nav-secondary"
import { NavUser } from "@/components/nav-user"
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
} from "@/components/ui/sidebar"

const data = {
  user: {
    name: "Research User",
    email: "researcher@lumenlab.ai",
    avatar: "/avatars/user.jpg",
  },
  navMain: [
    {
      title: "Dashboard",
      url: "/dashboard",
      icon: IconDashboard,
    },
    {
      title: "Papers",
      url: "/papers",
      icon: IconFileDescription,
    },
    {
      title: "Notes",
      url: "/notes",
      icon: IconFileWord,
    },
    {
      title: "Experiments",
      url: "/experiments",
      icon: IconChartBar,
    },
    {
      title: "Models",
      url: "/models",
      icon: IconDatabase,
    },
  ],
  navClouds: [
    {
      title: "Collections",
      icon: IconFolder,
      isActive: true,
      url: "#",
      items: [
        {
          title: "LLMs & Transformers",
          url: "#",
        },
        {
          title: "RAG & Retrieval",
          url: "#",
        },
        {
          title: "Vision Models",
          url: "#",
        },
      ],
    },
    {
      title: "AI Tools",
      icon: IconFileAi,
      url: "#",
      items: [
        {
          title: "Summarize Papers",
          url: "#",
        },
        {
          title: "Generate Notes",
          url: "#",
        },
        {
          title: "Find Related",
          url: "#",
        },
      ],
    },
  ],
  navSecondary: [
    {
      title: "Search",
      url: "/search",
      icon: IconSearch,
    },
    {
      title: "Settings",
      url: "/settings",
      icon: IconSettings,
    },
    {
      title: "Get Help",
      url: "#",
      icon: IconHelp,
    },
  ],
  documents: [
    {
      name: "Recent Papers",
      url: "/papers?filter=recent",
      icon: IconReport,
    },
    {
      name: "Unread Papers",
      url: "/papers?filter=unread",
      icon: IconFileDescription,
    },
    {
      name: "Active Experiments",
      url: "/experiments?filter=active",
      icon: IconListDetails,
    },
  ],
}

export function AppSidebar({ ...props }: React.ComponentProps<typeof Sidebar>) {
  return (
    <Sidebar collapsible="offcanvas" {...props}>
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton
              asChild
              className="data-[slot=sidebar-menu-button]:!p-1.5"
            >
              <a href="/dashboard">
                <IconInnerShadowTop className="!size-5" />
                <span className="text-base font-semibold">LumenLab</span>
              </a>
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <NavMain items={data.navMain} />
        <NavDocuments items={data.documents} />
        <NavSecondary items={data.navSecondary} className="mt-auto" />
      </SidebarContent>
      <SidebarFooter>
        <NavUser user={data.user} />
      </SidebarFooter>
    </Sidebar>
  )
}
